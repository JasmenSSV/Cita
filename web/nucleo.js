(function (raiz) {
  function sinAcentos(t) {
    return t.normalize("NFD").replace(/[̀-ͯ]/g, "");
  }

  function palabras(texto) {
    return sinAcentos(texto.toLowerCase()).match(/[a-z0-9]+/g) || [];
  }

  function crear(datos) {
    var P = datos.parametros;
    var paradas = {};
    datos.paradas.forEach(function (p) { paradas[p] = true; });

    function tokens(texto) {
      return palabras(texto).filter(function (p) { return p.length >= 3 && !paradas[p]; }).map(function (p) { return p.slice(0, P.prefijo); });
    }

    function tokensConsulta(texto) {
      var ps = palabras(texto);
      var salida = ps.filter(function (p) { return p.length >= 3 && !paradas[p]; }).map(function (p) { return p.slice(0, P.prefijo); });
      ps.forEach(function (p) {
        if (Object.prototype.hasOwnProperty.call(datos.lexico, p)) {
          datos.lexico[p].split(" ").forEach(function (t) { salida.push(t.slice(0, P.prefijo)); });
        }
      });
      return salida;
    }

    var frags = datos.fragmentos;
    var toks = frags.map(function (f) { return tokens(f.titulo + " " + f.texto); });
    var n = frags.length;
    var prom = toks.reduce(function (s, t) { return s + t.length; }, 0) / n;
    var df = {};
    toks.forEach(function (t) {
      var vistos = {};
      t.forEach(function (w) { if (!vistos[w]) { vistos[w] = true; df[w] = (df[w] || 0) + 1; } });
    });
    var idf = {};
    Object.keys(df).forEach(function (w) { idf[w] = Math.log(1 + (n - df[w] + 0.5) / (df[w] + 0.5)); });

    function conteo(t, w) {
      var c = 0;
      for (var i = 0; i < t.length; i++) if (t[i] === w) c++;
      return c;
    }

    function puntaje(consulta, i) {
      var t = toks[i], largo = t.length, total = 0;
      var unicos = consulta.filter(function (w, k) { return consulta.indexOf(w) === k; });
      unicos.forEach(function (w) {
        var f = conteo(t, w);
        if (!f) return;
        total += idf[w] * f * (P.k1 + 1) / (f + P.k1 * (1 - P.b + P.b * largo / prom));
      });
      return total;
    }

    function redondear(x) { return Math.round(x * 1000) / 1000; }

    function buscar(pregunta) {
      var q = tokensConsulta(pregunta);
      var filas = frags.map(function (f, i) { return { id: f.id, puntaje: redondear(puntaje(q, i)) }; });
      filas.sort(function (a, b) { return b.puntaje - a.puntaje || (a.id < b.id ? -1 : 1); });
      return { q: q, filas: filas };
    }

    function oraciones(texto) {
      return texto.trim().split(/(?<=[.])\s+/).filter(Boolean);
    }

    function mejorOracion(texto, q) {
      var mejor = null, mejorN = -1;
      oraciones(texto).forEach(function (o) {
        var set = {};
        tokens(o).forEach(function (w) { set[w] = true; });
        var c = 0;
        Object.keys(set).forEach(function (w) { if (q.indexOf(w) >= 0 && idf[w]) c += idf[w]; });
        if (c > mejorN + 1e-9) { mejor = o; mejorN = c; }
      });
      return mejor;
    }

    function responder(pregunta) {
      var b = buscar(pregunta), q = b.q, filas = b.filas;
      var porId = {};
      frags.forEach(function (f) { porId[f.id] = f; });
      var unicos = q.filter(function (w, k) { return q.indexOf(w) === k; });
      var desconocidas = unicos.filter(function (w) { return !Object.prototype.hasOwnProperty.call(df, w); }).sort();
      var ratio = q.length ? desconocidas.length / unicos.length : 1;
      var top = filas.length ? filas[0].puntaje : 0;
      var estado = "ok", motivo = "";
      if (!q.length) { estado = "rechazo"; motivo = "La pregunta no tiene palabras con contenido."; }
      else if (ratio > P.oovMax) { estado = "rechazo"; motivo = "Varias palabras de la pregunta no aparecen en los documentos."; }
      else if (top < P.umbral) { estado = "rechazo"; motivo = "Ningún fragmento alcanza el puntaje mínimo."; }
      var corte = Math.max(P.umbral, top * P.relativo);
      var usados = [], arts = {};
      if (estado === "ok") {
        for (var i = 0; i < filas.length; i++) {
          var fila = filas[i];
          if (fila.puntaje < corte || usados.length >= P.maxNotas) break;
          var f = porId[fila.id];
          var clave = f.doc + "|" + f.art;
          if (arts[clave]) continue;
          arts[clave] = true;
          usados.push(fila.id);
        }
      }
      var traza = filas.slice(0, 8).map(function (fila) {
        var f = porId[fila.id];
        var razon;
        if (usados.indexOf(fila.id) >= 0) razon = "Usado en la respuesta";
        else if (estado === "rechazo") razon = "Descartado: la consulta se rechazó";
        else if (arts[f.doc + "|" + f.art]) razon = "Descartado: ya se usa otro fragmento del mismo artículo";
        else if (fila.puntaje < corte) razon = "Descartado: puntaje bajo frente al mejor";
        else razon = "Descartado: ya hay tres notas";
        return { id: fila.id, puntaje: fila.puntaje, usado: usados.indexOf(fila.id) >= 0, razon: razon };
      });
      var respuesta = usados.map(function (id, k) { return { texto: mejorOracion(porId[id].texto, q), nota: k + 1, id: id }; });
      return { pregunta: pregunta, tokens: q, estado: estado, motivo: motivo, respuesta: respuesta, notas: usados.map(function (id, k) { return { n: k + 1, id: id }; }), traza: traza, desconocidas: desconocidas };
    }

    return { tokens: tokens, tokensConsulta: tokensConsulta, buscar: buscar, responder: responder, idf: idf, df: df, porId: function (id) { return frags.filter(function (f) { return f.id === id; })[0]; } };
  }

  raiz.Cita = { crear: crear, sinAcentos: sinAcentos };
  if (typeof module !== "undefined" && module.exports) module.exports = raiz.Cita;
})(typeof globalThis !== "undefined" ? globalThis : this);
