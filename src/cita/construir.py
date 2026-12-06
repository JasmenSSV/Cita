import json
from pathlib import Path

from . import buscador as bs
from .corpus import DOCUMENTOS
from .evaluacion import PREGUNTAS, evaluar

RAIZ = Path(__file__).resolve().parents[2]

EJEMPLOS = [
    "¿Qué derechos tiene el titular de los datos personales?",
    "¿Cuánto cuesta una multa por incumplir la ley de protección al consumidor?",
    "¿En cuántos días deben responder una solicitud de acceso?",
    "¿Puedo oponerme a recibir publicidad?",
]


def construir():
    frags = bs.fragmentos()
    indice = bs.Indice(frags)
    filas = evaluar(indice, bs.responder, frags)
    por_doc = {d["id"]: sum(1 for f in frags if f["doc"] == d["id"]) for d in DOCUMENTOS}
    paginas = {d["id"]: max(f["pagina"] for f in frags if f["doc"] == d["id"]) for d in DOCUMENTOS}
    articulos = {d["id"]: len({f["art"] for f in frags if f["doc"] == d["id"]}) for d in DOCUMENTOS}
    respuestas = {}
    for p in [q for q, _, _ in PREGUNTAS] + EJEMPLOS:
        r = bs.responder(indice, p)
        respuestas[p] = {"estado": r["estado"], "notas": [n["id"] for n in r["notas"]], "traza": [[t["id"], t["puntaje"], t["usado"]] for t in r["traza"]],
                         "desconocidas": r["desconocidas"], "tokens": r["tokens"], "textos": [x["texto"] for x in r["respuesta"]]}
    ok = sum(1 for f in filas if f["ok"])
    responder_ok = [f for f in filas if f["tipo"] == "respuesta"]
    rechazos = [f for f in filas if f["tipo"] == "rechazo"]
    datos = {
        "documentos": DOCUMENTOS,
        "fragmentos": frags,
        "ejemplos": EJEMPLOS,
        "parametros": {"k1": bs.K1, "b": bs.B, "prefijo": bs.PREFIJO, "umbral": bs.UMBRAL, "oovMax": bs.OOV_MAX, "relativo": bs.RELATIVO, "maxNotas": bs.MAX_NOTAS},
        "paradas": sorted(bs.PARADAS),
        "lexico": bs.LEXICO,
        "evaluacion": filas,
    }
    esperado = {
        "fragmentos": len(frags),
        "por_doc": por_doc,
        "articulos": articulos,
        "paginas": paginas,
        "evaluacion": {
            "total": len(filas), "ok": ok,
            "respuestas": {"total": len(responder_ok), "ok": sum(1 for f in responder_ok if f["ok"])},
            "rechazos": {"total": len(rechazos), "ok": sum(1 for f in rechazos if f["ok"])},
        },
        "respuestas": respuestas,
    }
    return datos, esperado


def escribir(destino=None):
    destino = Path(destino) if destino else RAIZ / "web"
    datos, esperado = construir()
    (destino / "data.json").write_text(json.dumps(datos, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
    (destino / "esperado.json").write_text(json.dumps(esperado, ensure_ascii=False, indent=1), encoding="utf-8")
    return datos, esperado


def main(argv=None):
    datos, esperado = escribir()
    print(esperado["fragmentos"], "fragmentos", esperado["por_doc"], esperado["evaluacion"])
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
