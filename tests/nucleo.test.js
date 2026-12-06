const test = require("node:test");
const assert = require("node:assert");
const fs = require("node:fs");
const path = require("node:path");
const C = require("../web/nucleo.js");

const web = path.join(__dirname, "..", "web");
const datos = JSON.parse(fs.readFileSync(path.join(web, "data.json"), "utf8"));
const esperado = JSON.parse(fs.readFileSync(path.join(web, "esperado.json"), "utf8"));
const motor = C.crear(datos);

test("el navegador recupera los mismos fragmentos que Python en todas las preguntas", () => {
  Object.entries(esperado.respuestas).forEach(([pregunta, e]) => {
    const r = motor.responder(pregunta);
    assert.strictEqual(r.estado, e.estado, pregunta);
    assert.deepStrictEqual(r.notas.map((n) => n.id), e.notas, pregunta);
    assert.deepStrictEqual(r.traza.map((t) => t.id), e.traza.map((t) => t[0]), pregunta);
    r.traza.forEach((t, i) => {
      assert.ok(Math.abs(t.puntaje - e.traza[i][1]) < 0.002, `${pregunta} ${t.id}`);
      assert.strictEqual(t.usado, e.traza[i][2]);
    });
    assert.deepStrictEqual(r.tokens, e.tokens, pregunta);
    assert.deepStrictEqual(r.respuesta.map((x) => x.texto), e.textos, pregunta);
    assert.deepStrictEqual(r.desconocidas, e.desconocidas, pregunta);
  });
});

test("la evaluación guardada coincide con el resumen de Python", () => {
  const ev = datos.evaluacion;
  assert.strictEqual(ev.length, esperado.evaluacion.total);
  assert.strictEqual(ev.filter((f) => f.ok).length, esperado.evaluacion.ok);
});

test("la evaluación se vuelve a calcular en el navegador con el mismo resultado", () => {
  const porId = Object.fromEntries(datos.fragmentos.map((f) => [f.id, f]));
  let ok = 0;
  datos.evaluacion.forEach((f) => {
    const r = motor.responder(f.pregunta);
    const citados = r.notas.map((n) => porId[n.id].doc + "|" + porId[n.id].art);
    const esp = f.esperados.map((e) => e.doc + "|" + e.art);
    let bien;
    if (f.tipo === "rechazo") bien = r.estado === "rechazo";
    else bien = r.estado === "ok" && citados.filter((c) => esp.indexOf(c) >= 0).length >= (f.pregunta.indexOf("derechos tiene") >= 0 ? 2 : 1);
    assert.strictEqual(bien, f.ok, f.pregunta);
    if (bien) ok++;
  });
  assert.strictEqual(ok, esperado.evaluacion.ok);
});

test("la pregunta fuera de alcance se responde mal: es un fallo conocido", () => {
  const r = motor.responder("¿Cuánto cuesta una multa por incumplir la ley de protección al consumidor?");
  assert.strictEqual(r.estado, "ok");
  assert.ok(r.desconocidas.indexOf("consum") >= 0);
});

test("una pregunta sin palabras de contenido se rechaza", () => {
  const r = motor.responder("¿Y eso?");
  assert.strictEqual(r.estado, "rechazo");
  assert.strictEqual(r.notas.length, 0);
});

test("la respuesta sobre plazos cita el artículo de plazos", () => {
  const r = motor.responder("¿En cuántos días deben responder una solicitud de acceso?");
  const f = motor.porId(r.notas[0].id);
  assert.strictEqual(f.art, "Art. 55 (ejemplo)");
  assert.match(r.respuesta[0].texto, /veinte días hábiles/);
});

test("los acentos y las mayúsculas no cambian la búsqueda", () => {
  const a = motor.buscar("¿Qué es un DATO personal?").filas.slice(0, 3).map((x) => x.id);
  const b = motor.buscar("que es un dato personal").filas.slice(0, 3).map((x) => x.id);
  assert.deepStrictEqual(a, b);
});

test("el corpus tiene fragmentos de la ley y del reglamento", () => {
  assert.strictEqual(datos.fragmentos.length, esperado.fragmentos);
  assert.deepStrictEqual(Object.keys(esperado.por_doc).sort(), ["ley", "reglamento"]);
  assert.strictEqual(esperado.por_doc.ley + esperado.por_doc.reglamento, esperado.fragmentos);
});
