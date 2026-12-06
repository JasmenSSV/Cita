import json
from pathlib import Path

import pytest

from cita import buscador as bs
from cita.construir import construir
from cita.corpus import ARTICULOS
from cita.evaluacion import PREGUNTAS, evaluar

RAIZ = Path(__file__).resolve().parents[1]


@pytest.fixture(scope="module")
def motor():
    frags = bs.fragmentos()
    return frags, bs.Indice(frags)


def test_el_corpus_tiene_ley_y_reglamento(motor):
    frags, _ = motor
    por_doc = {}
    for f in frags:
        por_doc[f["doc"]] = por_doc.get(f["doc"], 0) + 1
    assert set(por_doc) == {"ley", "reglamento"}
    assert sum(por_doc.values()) == len(frags) == sum(len(a[3]) for a in ARTICULOS)


def test_numeracion_real_de_los_derechos_de_la_ley(motor):
    frags, _ = motor
    titulos = {f["art"]: f["titulo"] for f in frags if f["doc"] == "ley"}
    assert titulos["Art. 18"] == "Derecho de información del titular"
    assert titulos["Art. 19"] == "Derecho de acceso del titular"
    assert titulos["Art. 20"].startswith("Derecho de actualización, inclusión, rectificación y supresión")
    assert titulos["Art. 22"] == "Derecho de oposición"


def test_el_reglamento_marca_su_numeracion_como_de_ejemplo(motor):
    frags, _ = motor
    assert all("(ejemplo)" in f["art"] for f in frags if f["doc"] == "reglamento")


def test_tokens_sin_acentos_ni_mayusculas():
    assert bs.tokens("¿Qué DERECHOS tiene el Titular?") == bs.tokens("que derechos tiene el titular")
    assert bs.tokens("Información") == ["inform"]


def test_el_lexico_amplia_la_consulta():
    assert "gratui" in bs.tokens_consulta("¿Cuánto cuesta ejercer mis derechos?")
    assert "gratui" not in bs.tokens("¿Cuánto cuesta ejercer mis derechos?")


def test_la_respuesta_cita_el_articulo_correcto(motor):
    frags, indice = motor
    r = bs.responder(indice, "¿En cuántos días deben responder una solicitud de acceso?")
    por_id = {f["id"]: f for f in frags}
    assert r["estado"] == "ok"
    assert por_id[r["notas"][0]["id"]]["art"] == "Art. 55 (ejemplo)"
    assert "veinte días hábiles" in r["respuesta"][0]["texto"]


def test_la_respuesta_solo_usa_frases_de_los_fragmentos(motor):
    frags, indice = motor
    por_id = {f["id"]: f for f in frags}
    for p, _, _ in PREGUNTAS:
        r = bs.responder(indice, p)
        for item, nota in zip(r["respuesta"], r["notas"]):
            assert item["texto"] in por_id[nota["id"]]["texto"]


def test_a_lo_sumo_tres_notas_y_una_por_articulo(motor):
    frags, indice = motor
    por_id = {f["id"]: f for f in frags}
    for p, _, _ in PREGUNTAS:
        r = bs.responder(indice, p)
        assert len(r["notas"]) <= 3
        arts = [(por_id[n["id"]]["doc"], por_id[n["id"]]["art"]) for n in r["notas"]]
        assert len(arts) == len(set(arts))


def test_una_pregunta_vacia_se_rechaza(motor):
    _, indice = motor
    r = bs.responder(indice, "¿Y eso?")
    assert r["estado"] == "rechazo" and not r["notas"]


def test_la_traza_ordena_por_puntaje_y_marca_lo_usado(motor):
    _, indice = motor
    r = bs.responder(indice, "¿Puedo oponerme a recibir publicidad?")
    puntajes = [t["puntaje"] for t in r["traza"]]
    assert puntajes == sorted(puntajes, reverse=True)
    assert [t["id"] for t in r["traza"] if t["usado"]] == [n["id"] for n in r["notas"]]


def test_la_evaluacion_real(motor):
    frags, indice = motor
    filas = evaluar(indice, bs.responder, frags)
    assert len(filas) == 30
    assert sum(1 for f in filas if f["tipo"] == "respuesta") == 25
    assert sum(1 for f in filas if f["tipo"] == "rechazo") == 5
    assert sum(1 for f in filas if f["ok"]) == 27
    fallos = [f["n"] for f in filas if not f["ok"]]
    assert fallos == [7, 26, 29]
    assert all(f["causa"] for f in filas if not f["ok"])


def test_los_dos_rechazos_fallidos_son_los_que_comparten_palabras(motor):
    frags, indice = motor
    r = bs.responder(indice, "¿Cuánto cuesta una multa por incumplir la ley de protección al consumidor?")
    assert r["estado"] == "ok"
    assert "consum" in r["desconocidas"]


def test_las_preguntas_de_la_evaluacion_son_30_con_5_fuera_de_alcance():
    assert len(PREGUNTAS) == 30
    assert sum(1 for _, esperados, _ in PREGUNTAS if not esperados) == 5


def test_los_datos_publicados_son_reproducibles():
    datos, esperado = construir()
    assert json.loads((RAIZ / "web/data.json").read_text(encoding="utf-8")) == json.loads(json.dumps(datos, ensure_ascii=False))
    assert json.loads((RAIZ / "web/esperado.json").read_text(encoding="utf-8")) == esperado
