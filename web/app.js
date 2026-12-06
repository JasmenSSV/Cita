(function () {
  var Ci = window.Cita;
  var main = document.getElementById("contenido");
  var aviso = document.getElementById("aviso");
  var RUTAS = { consulta: "Consulta", fuentes: "Fuentes", traza: "Cómo respondió", evaluacion: "Evaluación", metodo: "Método y límites" };
  var LIMITE = 10;
  var D = null, M = null;
  var est = { pregunta: "", res: null, ultima: null, estado: "normal", cargando: false, nota: 0, panel: 0, usadas: 0, trazaSel: "", cmp: null, filtroEv: "todas" };

  function esc(s) {
    return String(s).replace(/[&<>"']/g, function (c) { return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]; });
  }
  function dec(n) { return String(n).replace(".", ","); }
  function anunciar(t) { aviso.textContent = ""; setTimeout(function () { aviso.textContent = t; }, 30); }
  function foco(sel) { var e = main.querySelector(sel); if (e) e.focus(); }
  function doc(id) { return D.documentos.filter(function (d) { return d.id === id; })[0]; }
  function etiqueta(f) { return doc(f.doc).corto + ", " + f.art; }
  function frag(id) { return M.porId(id); }

  function pintarConsulta() {
    var h = '<h1>Pregunta sobre la ley y recibe una respuesta con su cita</h1><p class="lead">Cada afirmación lleva una nota al margen con el artículo y la página de donde sale. Si los documentos no alcanzan, la respuesta es «no lo encuentro».</p>';
    h += '<form id="form" novalidate aria-label="Hacer una pregunta"><label class="k" for="q" style="display:block;margin-top:22px">Tu pregunta</label><div class="fila"><input id="q" class="inp" name="q" value="' + esc(est.pregunta) + '" autocomplete="off" placeholder="Por ejemplo: ¿En cuántos días deben responder una solicitud de acceso?"><button type="submit" class="btn"' + (est.cargando ? " disabled" : "") + '>Preguntar</button></div></form>';
    h += '<div class="ejemplos"><span class="k">Prueba con</span>' + D.ejemplos.map(function (e, i) { return '<button type="button" class="ej" data-ej="' + i + '">' + esc(e) + "</button>"; }).join("") + "</div>";
    h += '<div class="filtros" style="margin-top:16px;display:flex;flex-wrap:wrap;gap:8px 16px;align-items:center"><span class="k">Ver estado</span><div class="grupo" role="group" aria-label="Estado de demostración">' + [["normal", "Normal"], ["limite", "Límite de uso"], ["error", "Error del servicio"]].map(function (s) {
      return '<button type="button" class="chip" data-est="' + s[0] + '" aria-pressed="' + (est.estado === s[0]) + '">' + s[1] + "</button>";
    }).join("") + '</div><span class="k">Consultas usadas: ' + est.usadas + " de " + LIMITE + "</span></div>";
    if (est.estado === "limite" || est.usadas >= LIMITE) {
      h += '<div class="aviso-est" role="alert"><strong>Alcanzaste el límite de ' + LIMITE + ' consultas de esta sesión.</strong><p style="margin:6px 0 0">El límite protege el servicio de abusos. Puedes seguir leyendo la <a href="#fuentes">fuente</a> o empezar una sesión nueva.</p><div class="acc"><button type="button" class="btn s" data-accion="reiniciar">Empezar una sesión nueva</button></div></div>';
    } else if (est.estado === "error") {
      h += '<div class="aviso-est" role="alert"><strong>El servicio de lenguaje no respondió.</strong><p style="margin:6px 0 0">Tu pregunta no se perdió. Esta versión no usa un modelo de lenguaje: esta pantalla simula cómo se vería ese fallo en una versión que sí lo use.</p><div class="acc"><button type="button" class="btn" data-accion="reintentar">Reintentar</button></div></div>';
    } else if (est.cargando) {
      h += '<div class="esq" role="status" aria-label="Recuperando fragmentos"><span class="k">Recuperando fragmentos…</span><i style="width:92%"></i><i style="width:78%"></i><i style="width:60%"></i></div>';
    } else if (est.res) {
      h += respuestaHtml(est.res);
    }
    main.innerHTML = h;
  }

  function respuestaHtml(r) {
    if (r.estado === "rechazo") {
      return '<div class="aviso-est" role="status"><strong class="serif" style="font-size:24px">No lo encuentro en estos documentos.</strong><p style="margin:8px 0 0">' + esc(r.motivo) + ' Prueba con otras palabras o revisa qué hay en <a href="#fuentes">Fuentes</a>.</p><p class="k" style="margin-top:8px"><a href="#traza">Ver cómo se decidió</a></p></div>';
    }
    var h = '<div class="resp"><div><div class="texto" id="texto">' + r.respuesta.map(function (x) {
      return '<span class="frase" data-f="' + x.nota + '">' + esc(x.texto) + '<sup><button type="button" data-nota="' + x.nota + '" aria-label="Nota ' + x.nota + ': abrir el fragmento">[' + x.nota + "]</button></sup></span> ";
    }).join("") + '</div><p class="k" style="margin-top:14px">Respuesta armada con las frases de los fragmentos citados. No hay modelo de lenguaje.</p></div>';
    h += '<aside class="margen" aria-label="Notas al margen">' + r.respuesta.map(function (x) {
      var f = frag(x.id);
      var resto = f.texto.replace(x.texto, "").trim();
      return '<div class="nota' + (est.nota === x.nota ? " on" : "") + '" data-n="' + x.nota + '"><button type="button" class="n" data-nota="' + x.nota + '" aria-expanded="' + (est.panel === x.nota) + '"><span class="t">[' + x.nota + "] " + esc(etiqueta(f)) + ", p. " + f.pagina + '</span><div class="x"><mark>' + esc(x.texto.slice(0, 90)) + (x.texto.length > 90 ? "…" : "") + "</mark></div></button></div>";
    }).join("") + "</aside></div>";
    if (est.panel) {
      var x = r.respuesta[est.panel - 1], f = frag(x.id);
      var partes = f.texto.split(x.texto);
      h += '<section class="panel" aria-label="Fragmento ' + f.id + '"><div class="k">' + esc(doc(f.doc).nombre) + " · " + esc(f.art) + " · página " + f.pagina + " de la edición de ejemplo · " + f.id + '</div><h2 style="margin-top:6px">' + esc(f.titulo) + '</h2><p class="x">' + esc(partes[0]) + "<mark>" + esc(x.texto) + "</mark>" + esc(partes.slice(1).join(x.texto)) + '</p><p class="k">' + esc(doc(f.doc).nota) + '</p><div class="acc"><button type="button" class="btn s" data-accion="cerrar-panel">Cerrar</button><a class="btn s" href="#traza">Ver cómo respondió</a></div></section>';
    }
    return h;
  }

  function preguntar(texto) {
    est.pregunta = texto;
    if (est.usadas >= LIMITE) { pintarConsulta(); return; }
    est.estado = "normal";
    if (!texto.trim()) { est.res = null; est.cargando = false; pintarConsulta(); anunciar("Escribe una pregunta."); foco("#q"); return; }
    est.cargando = true; est.panel = 0; est.nota = 0;
    pintarConsulta();
    anunciar("Recuperando fragmentos.");
    setTimeout(function () {
      est.cargando = false;
      est.res = M.responder(texto);
      est.ultima = texto;
      est.usadas++;
      pintarConsulta();
      anunciar(est.res.estado === "ok" ? "Respuesta lista con " + est.res.notas.length + " notas." : "No lo encuentro en estos documentos.");
      foco(est.res.estado === "ok" ? ".texto" : ".aviso-est");
    }, 450);
  }

  function pintarFuentes() {
    var h = '<h1>' + D.documentos.length + " documentos y " + D.fragmentos.length + " fragmentos</h1><p class=\"lead\">Cada artículo se divide en fragmentos de uno a tres párrafos. La recuperación busca entre estos fragmentos y la respuesta solo usa lo que dicen.</p><div class=\"cols\">";
    D.documentos.forEach(function (d) {
      var fs = D.fragmentos.filter(function (f) { return f.doc === d.id; });
      var arts = {};
      fs.forEach(function (f) { arts[f.art] = (arts[f.art] || { titulo: f.titulo, n: 0 }); arts[f.art].n++; });
      h += '<div class="c"><div class="sec"><h2>' + esc(d.nombre) + '</h2><p class="k">' + fs.length + " fragmentos · " + Object.keys(arts).length + " artículos · " + Math.max.apply(null, fs.map(function (f) { return f.pagina; })) + " páginas</p><p>" + esc(d.nota) + '</p><div class="tw"><table class="tb"><thead><tr><th>Artículo</th><th>Título</th><th class="n">Frag.</th></tr></thead><tbody>' + Object.keys(arts).map(function (a) {
        return "<tr><td class=\"mo\">" + esc(a) + "</td><td>" + esc(arts[a].titulo) + '</td><td class="n mo">' + arts[a].n + "</td></tr>";
      }).join("") + "</tbody></table></div></div></div>";
    });
    main.innerHTML = h + "</div>";
  }

  function pintarTraza() {
    var opciones = D.ejemplos.concat(D.evaluacion.map(function (e) { return e.pregunta; })).filter(function (p, i, a) { return a.indexOf(p) === i; });
    var q = est.trazaSel || est.ultima || D.ejemplos[0];
    var r = M.responder(q);
    var h = '<h1>Así llegó a esta respuesta</h1><p class="lead">Los fragmentos que recuperó, con su puntaje, el que se usó y los que se descartaron.</p>';
    h += '<div class="fila"><div style="flex:1 1 360px"><label class="k" for="tq">Consulta</label><select id="tq" class="inp" style="font:400 17px Instrument Sans,sans-serif">' + opciones.map(function (p) { return "<option" + (p === q ? " selected" : "") + ">" + esc(p) + "</option>"; }).join("") + "</select></div></div>";
    h += '<div class="cols"><div class="c"><div class="sec"><h2>1. La pregunta</h2><p class="serif" style="font-size:20px;margin:0">' + esc(q) + '</p><p class="k" style="margin-top:8px">Palabras buscadas: ' + (r.tokens.map(esc).join(", ") || "ninguna") + "</p>" + (r.desconocidas.length ? '<p class="k">Sin coincidencia en los documentos: ' + r.desconocidas.map(esc).join(", ") + "</p>" : "") + '</div></div><div class="c"><div class="sec"><h2>3. La decisión</h2><p><strong>' + (r.estado === "ok" ? "Respondió con " + r.notas.length + " nota" + (r.notas.length === 1 ? "" : "s") : "Respondió: no lo encuentro") + "</strong>" + (r.motivo ? ". " + esc(r.motivo) : "") + '</p><p class="k">Puntaje mínimo ' + dec(D.parametros.umbral) + " · se usan fragmentos con al menos el " + Math.round(D.parametros.relativo * 100) + " % del mejor puntaje, uno por artículo, hasta " + D.parametros.maxNotas + ".</p></div></div></div>";
    var max = r.traza.length ? r.traza[0].puntaje || 1 : 1;
    h += '<div class="sec"><h2>2. Los 8 fragmentos con mejor puntaje</h2><div class="tw"><table class="tb" style="min-width:720px"><thead><tr><th>#</th><th>Fragmento</th><th>Puntaje</th><th>Qué pasó</th></tr></thead><tbody>' + r.traza.map(function (t, i) {
      var f = frag(t.id);
      return '<tr><td class="mo">' + (i + 1) + "</td><td><strong>" + esc(etiqueta(f)) + '</strong><div class="k">' + esc(f.titulo) + " · " + f.id + '</div></td><td class="mo"><span class="barra" aria-hidden="true"><i style="width:' + Math.round(t.puntaje / max * 100) + '%"></i></span>' + dec(t.puntaje.toFixed(2)) + '</td><td><span class="est ' + (t.usado ? "ok" : "no") + '">' + (t.usado ? "● Usado" : "○ Descartado") + "</span><div>" + esc(t.razon) + "</div></td></tr>";
    }).join("") + "</tbody></table></div></div>";
    main.innerHTML = h;
  }

  function recalcular() {
    var porId = {};
    D.fragmentos.forEach(function (f) { porId[f.id] = f; });
    var coincide = 0;
    D.evaluacion.forEach(function (e) {
      var r = M.responder(e.pregunta);
      var citados = r.notas.map(function (n) { return porId[n.id].doc + "|" + porId[n.id].art; });
      var esp = e.esperados.map(function (x) { return x.doc + "|" + x.art; });
      var min = e.pregunta.indexOf("derechos tiene") >= 0 ? 2 : 1;
      var ok = e.tipo === "rechazo" ? r.estado === "rechazo" : r.estado === "ok" && citados.filter(function (c) { return esp.indexOf(c) >= 0; }).length >= min;
      if (ok === e.ok) coincide++;
    });
    est.cmp = coincide;
  }

  function pintarEvaluacion() {
    var ev = D.evaluacion;
    var ok = ev.filter(function (e) { return e.ok; }).length;
    var resp = ev.filter(function (e) { return e.tipo === "respuesta"; }), rech = ev.filter(function (e) { return e.tipo === "rechazo"; });
    var h = '<h1>' + ok + " de " + ev.length + " preguntas totalmente correctas</h1><p class=\"lead\">" + resp.filter(function (e) { return e.ok; }).length + " de " + resp.length + " respuestas con la cita correcta y " + rech.filter(function (e) { return e.ok; }).length + " de " + rech.length + " rechazos correctos. Resultado real, calculado con el mismo buscador de esta página.</p>";
    h += '<div class="acc"><button type="button" class="btn s" data-accion="recalcular">Volver a calcular en este navegador</button><span class="k" role="status">' + (est.cmp === null ? "" : est.cmp + " de " + ev.length + " resultados coinciden con los de Python") + '</span></div>';
    h += '<div class="filtros" style="margin-top:14px"><div class="grupo" role="group" aria-label="Mostrar">' + [["todas", "Todas"], ["fallos", "Solo fallos"]].map(function (x) {
      return '<button type="button" class="chip" data-fev="' + x[0] + '" aria-pressed="' + (est.filtroEv === x[0]) + '">' + x[1] + "</button>";
    }).join("") + "</div></div>";
    var lista = ev.filter(function (e) { return est.filtroEv === "todas" || !e.ok; });
    h += '<div class="tw" style="margin-top:12px"><table class="tb" style="min-width:820px"><thead><tr><th>N.º</th><th>Pregunta</th><th>Esperado</th><th>Respondió</th><th>Resultado</th></tr></thead><tbody>' + lista.map(function (e) {
      var esp = e.tipo === "rechazo" ? "Rechazo: no lo encuentro" : e.esperados.map(function (x) { return doc(x.doc).corto + " " + x.art; }).join("; ");
      var cit = e.estado === "rechazo" ? "No lo encuentro" : e.citados.map(function (x) { return doc(x.doc).corto + " " + x.art; }).join("; ");
      return "<tr><td class=\"mo\">" + e.n + "</td><td>" + esc(e.pregunta) + '<div class="k">' + (e.tipo === "rechazo" ? "fuera de alcance" : "dentro de alcance") + "</div></td><td>" + esc(esp) + "</td><td>" + esc(cit) + '</td><td><span class="est ' + (e.ok ? "ok" : "no") + '">' + (e.ok ? "● Correcta" : "▲ Falla") + "</span></td></tr>";
    }).join("") + "</tbody></table></div>";
    var fallos = ev.filter(function (e) { return !e.ok; });
    h += '<div class="sec"><h2>Fallos y su causa probable</h2><ul class="lista">' + fallos.map(function (e) { return "<li><strong>" + e.n + ".</strong> " + esc(e.pregunta) + " " + esc(e.causa) + "</li>"; }).join("") + "</ul></div>";
    main.innerHTML = h;
  }

  function pintarMetodo() {
    var P = D.parametros;
    main.innerHTML = '<h1>Método y límites</h1><p class="lead">Qué hace Cita paso a paso y dónde se equivoca.</p><div class="cols"><div class="c"><div class="sec"><h2>Cómo responde</h2><ol class="lista"><li><strong>Divide</strong> la ley y el reglamento en ' + D.fragmentos.length + ' fragmentos por artículo.</li><li><strong>Busca</strong> con BM25 (k1 ' + dec(P.k1) + ", b " + dec(P.b) + ") sobre palabras sin acentos ni mayúsculas, recortadas a " + P.prefijo + " letras, con un léxico corto que traduce palabras de uso común («cuesta», «niegan») a las del texto.</li><li><strong>Decide</strong>: si el mejor puntaje no llega a " + dec(P.umbral) + " o la mitad de las palabras no existe en los documentos, responde «no lo encuentro».</li><li><strong>Cita</strong>: toma la frase más relevante de hasta " + P.maxNotas + " fragmentos de artículos distintos y la muestra con su nota al margen.</li></ol></div><div class=\"sec\"><h2>Qué no usa</h2><p>No usa un modelo de lenguaje ni una base vectorial: es búsqueda por palabras. Por eso nunca inventa una frase, pero tampoco reformula ni combina ideas.</p></div></div><div class=\"c\"><div class=\"sec\"><h2>Lo que no hace</h2><ul class=\"lista\"><li>No es asesoría legal.</li><li>Los textos son paráfrasis resumidas de ejemplo, no el texto oficial; la numeración del reglamento es de ejemplo.</li><li>No cubre otras leyes ni versiones posteriores a los textos cargados.</li><li>Puede equivocarse: por eso cada afirmación trae su cita para comprobarla.</li></ul></div><div class=\"sec\"><h2>Cómo leer la evaluación</h2><ul class=\"lista\"><li>Las 30 preguntas (25 dentro de alcance y 5 fuera) se escribieron antes de medir.</li><li>El umbral, el porcentaje relativo y el léxico se ajustaron mirando estas mismas preguntas, así que el resultado es optimista.</li><li>Se amplió el criterio de la pregunta 1 después de la primera corrida: también vale citar el Art. 50 del reglamento.</li><li>Los dos rechazos que fallan muestran el límite de buscar por palabras: comparten «multa», «ley», «protección» o «datos» con los documentos.</li></ul></div></div></div>";
  }

  function ruta() {
    var p = (location.hash || "#consulta").slice(1).split("/");
    return { r: RUTAS[p[0]] ? p[0] : "consulta" };
  }

  function pintar() {
    var r = ruta();
    document.querySelectorAll(".tabs a").forEach(function (a) {
      if (a.getAttribute("data-ruta") === r.r) a.setAttribute("aria-current", "page"); else a.removeAttribute("aria-current");
    });
    document.title = RUTAS[r.r] + " · Cita";
    if (!D) return;
    if (r.r === "consulta") pintarConsulta();
    else if (r.r === "fuentes") pintarFuentes();
    else if (r.r === "traza") pintarTraza();
    else if (r.r === "evaluacion") pintarEvaluacion();
    else pintarMetodo();
  }

  function irA() { pintar(); window.scrollTo(0, 0); main.focus({ preventScroll: true }); }

  function clic(ev) {
    var t = ev.target.closest("[data-ej],[data-est],[data-nota],[data-accion],[data-fev]");
    if (!t) return;
    if (t.hasAttribute("data-ej")) preguntar(D.ejemplos[+t.getAttribute("data-ej")]);
    else if (t.hasAttribute("data-est")) { est.estado = t.getAttribute("data-est"); pintar(); foco('[data-est][aria-pressed="true"]'); }
    else if (t.hasAttribute("data-fev")) { est.filtroEv = t.getAttribute("data-fev"); pintar(); foco('[data-fev][aria-pressed="true"]'); }
    else if (t.hasAttribute("data-nota")) {
      var n = +t.getAttribute("data-nota");
      est.panel = est.panel === n ? 0 : n; est.nota = n; pintar();
      foco(est.panel ? ".panel .btn" : '.nota[data-n="' + n + '"] button');
    } else {
      var a = t.getAttribute("data-accion");
      if (a === "cerrar-panel") { est.panel = 0; pintar(); foco(".nota button"); }
      else if (a === "reiniciar") { est.usadas = 0; est.estado = "normal"; pintar(); foco("#q"); anunciar("Sesión nueva."); }
      else if (a === "reintentar") { est.estado = "normal"; preguntar(est.pregunta || D.ejemplos[0]); }
      else if (a === "recalcular") { recalcular(); pintar(); }
    }
  }

  function sobre(ev) {
    var el = ev.target.closest && ev.target.closest("[data-n],[data-f]");
    var antes = document.querySelectorAll(".on");
    antes.forEach(function (x) { if (!el || x !== el) x.classList.remove("on"); });
    if (!el) return;
    var n = el.getAttribute("data-n") || el.getAttribute("data-f");
    document.querySelectorAll('[data-n="' + n + '"],[data-f="' + n + '"]').forEach(function (x) { x.classList.add("on"); });
  }

  function enviar(ev) {
    ev.preventDefault();
    preguntar(document.getElementById("q").value);
  }

  function cambio(ev) {
    if (ev.target.id === "tq") { est.trazaSel = ev.target.value; pintarTraza(); foco("#tq"); }
  }

  function tema() {
    var boton = document.getElementById("tema");
    var guardado = null;
    try { guardado = localStorage.getItem("tema"); } catch (e) { guardado = null; }
    var oscuro = guardado ? guardado === "oscuro" : window.matchMedia("(prefers-color-scheme: dark)").matches;
    function aplicar() {
      document.documentElement.setAttribute("data-tema", oscuro ? "oscuro" : "claro");
      boton.setAttribute("aria-pressed", String(oscuro));
      boton.textContent = oscuro ? "Tema claro" : "Tema oscuro";
    }
    boton.addEventListener("click", function () {
      oscuro = !oscuro;
      try { localStorage.setItem("tema", oscuro ? "oscuro" : "claro"); } catch (e) { aplicar(); return; }
      aplicar();
    });
    aplicar();
  }

  tema();
  main.addEventListener("click", clic);
  main.addEventListener("submit", enviar);
  main.addEventListener("change", cambio);
  main.addEventListener("mouseover", sobre);
  main.addEventListener("focusin", sobre);
  main.addEventListener("keydown", function (ev) { if (ev.key === "Escape" && est.panel) { est.panel = 0; pintar(); foco(".nota button"); } });
  window.addEventListener("hashchange", irA);

  fetch("data.json").then(function (r) {
    if (!r.ok) throw new Error("data.json respondió " + r.status + ".");
    return r.json();
  }).then(function (d) {
    D = d;
    M = Ci.crear(D);
    pintar();
  }).catch(function (e) {
    main.innerHTML = '<h1>No se pudo cargar</h1><p class="lead">' + esc(e.message || e) + ' Abre la página desde un servidor, por ejemplo con <code>python -m http.server 8000 --directory web</code>.</p>';
  });
})();
