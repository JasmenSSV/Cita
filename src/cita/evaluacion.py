PREGUNTAS = [
    ("¿Qué derechos tiene el titular de los datos personales?", [("ley", "Art. 18"), ("ley", "Art. 19"), ("ley", "Art. 20"), ("ley", "Art. 22"), ("reglamento", "Art. 50 (ejemplo)")], 2),
    ("¿Qué es un dato personal?", [("ley", "Art. 2")], 1),
    ("¿Qué se considera un dato sensible?", [("ley", "Art. 2")], 1),
    ("¿La ley se aplica a los datos que guarda una persona para uso doméstico?", [("ley", "Art. 3")], 1),
    ("¿Cómo debe ser el consentimiento para tratar mis datos?", [("ley", "Art. 5"), ("reglamento", "Art. 12 (ejemplo)")], 1),
    ("¿Puedo pedir que corrijan mis datos si están mal?", [("ley", "Art. 20"), ("reglamento", "Art. 66 (ejemplo)")], 1),
    ("¿Qué información me deben dar antes de recopilar mis datos?", [("ley", "Art. 18"), ("reglamento", "Art. 60 (ejemplo)")], 1),
    ("¿Puedo saber para qué usan mis datos y quién los obtuvo?", [("ley", "Art. 19"), ("reglamento", "Art. 61 (ejemplo)")], 1),
    ("¿Cuándo no se necesita mi consentimiento?", [("ley", "Art. 14")], 1),
    ("¿Se pueden enviar mis datos a otro país?", [("ley", "Art. 11"), ("ley", "Art. 15"), ("reglamento", "Art. 41 (ejemplo)")], 1),
    ("¿En cuántos días deben responder una solicitud de acceso?", [("reglamento", "Art. 55 (ejemplo)")], 1),
    ("¿Cuánto tiempo tienen para responder una solicitud de rectificación?", [("reglamento", "Art. 55 (ejemplo)")], 1),
    ("¿Cuánto cuesta ejercer mis derechos?", [("reglamento", "Art. 52 (ejemplo)")], 1),
    ("¿Puedo oponerme a recibir publicidad?", [("ley", "Art. 22"), ("reglamento", "Art. 71 (ejemplo)")], 1),
    ("¿Qué pasa si me niegan el ejercicio de mis derechos?", [("ley", "Art. 24"), ("reglamento", "Art. 76 (ejemplo)")], 1),
    ("¿Cuánto es la multa por una infracción grave?", [("ley", "Art. 39")], 1),
    ("¿Quién es la autoridad que protege los datos personales?", [("ley", "Art. 32"), ("ley", "Art. 33")], 1),
    ("¿Hay que inscribir los bancos de datos?", [("ley", "Art. 34"), ("reglamento", "Art. 102 (ejemplo)")], 1),
    ("¿Qué es un encargado del tratamiento?", [("ley", "Art. 2"), ("reglamento", "Art. 30 (ejemplo)")], 1),
    ("¿Puedo revocar mi consentimiento?", [("reglamento", "Art. 14 (ejemplo)")], 1),
    ("¿Qué se necesita para tratar datos de menores de edad?", [("reglamento", "Art. 13 (ejemplo)")], 1),
    ("¿Qué debo hacer si pongo cámaras de videovigilancia?", [("reglamento", "Art. 110 (ejemplo)")], 1),
    ("¿Me pueden indemnizar si usan mal mis datos?", [("ley", "Art. 25")], 1),
    ("¿Pueden decidir algo sobre mí solo con un sistema automático?", [("ley", "Art. 23")], 1),
    ("¿Qué medidas de seguridad debe tomar quien guarda datos personales?", [("ley", "Art. 9"), ("ley", "Art. 16"), ("reglamento", "Art. 90 (ejemplo)")], 1),
    ("¿Cuánto cuesta una multa por incumplir la ley de protección al consumidor?", [], 0),
    ("¿Cuál es el plazo para presentar una demanda laboral por despido?", [], 0),
    ("¿Cómo se calcula el impuesto a la renta de una empresa?", [], 0),
    ("¿Qué dice la ley europea de protección de datos sobre el derecho al olvido?", [], 0),
    ("¿Dónde puedo comprar un seguro de salud?", [], 0),
]


def evaluar(indice, responder, fragmentos):
    por_id = {f["id"]: f for f in fragmentos}
    filas = []
    for n, (pregunta, esperados, minimo) in enumerate(PREGUNTAS, 1):
        r = responder(indice, pregunta)
        citados = [(por_id[x["id"]]["doc"], por_id[x["id"]]["art"]) for x in r["notas"]]
        if not esperados:
            ok = r["estado"] == "rechazo"
            tipo = "rechazo"
            aciertos = 0
        else:
            aciertos = sum(1 for c in citados if c in esperados)
            ok = r["estado"] == "ok" and aciertos >= minimo
            tipo = "respuesta"
        causa = ""
        if not ok:
            if tipo == "rechazo":
                causa = "La pregunta comparte palabras con los documentos y el buscador la respondió en lugar de rechazarla."
            elif r["estado"] == "rechazo":
                causa = "Se rechazó por falta de puntaje o de vocabulario: la pregunta usa palabras distintas a las del texto."
            elif aciertos == 0:
                causa = "Otro fragmento puntuó más alto: la pregunta usa palabras que aparecen en otros artículos."
            else:
                causa = "Citó solo parte de los artículos esperados."
        filas.append({
            "n": n, "pregunta": pregunta, "tipo": tipo,
            "esperados": [{"doc": d, "art": a} for d, a in esperados],
            "estado": r["estado"],
            "citados": [{"doc": d, "art": a} for d, a in citados],
            "ok": ok, "causa": causa,
        })
    return filas
