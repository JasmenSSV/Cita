import math
import re
import unicodedata

from .corpus import ARTICULOS

K1 = 1.5
B = 0.75
PREFIJO = 6
UMBRAL = 3.0
OOV_MAX = 0.5
RELATIVO = 0.6
MAX_NOTAS = 3
POR_PAGINA = 4

PARADAS = set("""
a al algo ante con contra cual cuales cuando cuanto cuantos cuanta cuantas de del desde donde dos e el ella ellos en entre era
es esa ese eso esta este esto estos fue ha han hay la las le les lo los mas me mi mis muy no nos o para pero por que se si sin
sobre son su sus te tiene tienen todo tu un una uno unas unos y ya yo puedo pueden puede debo deben debe hacer hace como cual
quien quienes cuanto dia dias solo tambien ser sea sean esta estan hacerlo mio mia
""".split())


def sin_acentos(t):
    return "".join(c for c in unicodedata.normalize("NFD", t) if unicodedata.category(c) != "Mn")


LEXICO = {
    "cuesta": "gratuito costos", "costo": "gratuito costos", "precio": "gratuito costos", "cobran": "gratuito costos", "pagar": "gratuito costos",
    "niegan": "deniega denegatoria reclamacion", "negar": "deniega denegatoria reclamacion", "rechazan": "deniega denegatoria reclamacion",
    "enviar": "transferencia transfronterizo suministrar", "mandar": "transferencia transfronterizo suministrar", "pais": "transfronterizo destinatario",
    "extranjero": "transfronterizo destinatario", "indemnizar": "indemnizacion", "indemnizan": "indemnizacion",
    "automatico": "automatizado tratamiento evaluar", "corrijan": "rectificacion inexactos", "corregir": "rectificacion inexactos",
    "mal": "inexactos", "borrar": "supresion cancelacion", "eliminar": "supresion cancelacion", "usan": "tratamiento", "usar": "tratamiento",
    "saber": "acceso informacion", "obtuvo": "recopilados", "obtuvieron": "recopilados", "publicidad": "prospeccion comercial",
    "camaras": "videovigilancia imagenes", "multas": "multa sanciones", "autoridad": "autoridad nacional", "necesita": "requiere",
    "necesitan": "requiere", "piden": "solicitud", "solicitud": "solicitud respuesta plazo", "dias": "plazo dias habiles", "tiempo": "plazo",
    "inscribir": "inscripcion registro", "menores": "menores edad padres tutores", "revocar": "revocacion", "decidir": "decision",
    "decision": "decision efectos juridicos",
    "derechos": "informacion acceso rectificacion supresion oposicion",
}


def tokens(texto):
    limpio = sin_acentos(texto.lower())
    palabras = re.findall(r"[a-z0-9]+", limpio)
    return [p[:PREFIJO] for p in palabras if len(p) >= 3 and p not in PARADAS]


def tokens_consulta(texto):
    limpio = sin_acentos(texto.lower())
    palabras = re.findall(r"[a-z0-9]+", limpio)
    salida = [p[:PREFIJO] for p in palabras if len(p) >= 3 and p not in PARADAS]
    for p in palabras:
        if p in LEXICO:
            salida.extend(t[:PREFIJO] for t in LEXICO[p].split())
    return salida


def oraciones(texto):
    partes = re.split(r"(?<=[.])\s+", texto.strip())
    return [p for p in partes if p]


def fragmentos():
    salida = []
    por_doc = {}
    n = 0
    for doc, art, titulo, textos in ARTICULOS:
        for t in textos:
            n += 1
            idx = por_doc.get(doc, 0)
            por_doc[doc] = idx + 1
            salida.append({"id": f"F-{n:03d}", "doc": doc, "art": art, "titulo": titulo, "pagina": 1 + idx // POR_PAGINA, "texto": t})
    return salida


class Indice:
    def __init__(self, frags):
        self.frags = frags
        self.toks = [tokens(f["titulo"] + " " + f["texto"]) for f in frags]
        self.n = len(frags)
        self.prom = sum(len(t) for t in self.toks) / self.n
        self.df = {}
        for t in self.toks:
            for w in set(t):
                self.df[w] = self.df.get(w, 0) + 1
        self.idf = {w: math.log(1 + (self.n - d + 0.5) / (d + 0.5)) for w, d in self.df.items()}

    def puntaje(self, consulta, i):
        t = self.toks[i]
        largo = len(t)
        total = 0.0
        for w in set(consulta):
            f = t.count(w)
            if not f:
                continue
            total += self.idf[w] * f * (K1 + 1) / (f + K1 * (1 - B + B * largo / self.prom))
        return total

    def buscar(self, pregunta):
        q = tokens_consulta(pregunta)
        filas = []
        for i, f in enumerate(self.frags):
            filas.append({"id": f["id"], "puntaje": round(self.puntaje(q, i), 3)})
        filas.sort(key=lambda r: (-r["puntaje"], r["id"]))
        return q, filas


def mejor_oracion(texto, consulta, idf):
    mejor, mejor_n = None, -1.0
    for o in oraciones(texto):
        n = sum(idf.get(w, 0.0) for w in set(tokens(o)) & set(consulta))
        if n > mejor_n + 1e-9:
            mejor, mejor_n = o, n
    return mejor


def responder(indice, pregunta):
    q, filas = indice.buscar(pregunta)
    por_id = {f["id"]: f for f in indice.frags}
    desconocidas = [w for w in set(q) if w not in indice.df]
    ratio = len(desconocidas) / len(set(q)) if q else 1.0
    top = filas[0]["puntaje"] if filas else 0.0
    estado, motivo = "ok", ""
    if not q:
        estado, motivo = "rechazo", "La pregunta no tiene palabras con contenido."
    elif ratio > OOV_MAX:
        estado, motivo = "rechazo", "Varias palabras de la pregunta no aparecen en los documentos."
    elif top < UMBRAL:
        estado, motivo = "rechazo", "Ningún fragmento alcanza el puntaje mínimo."
    usados, arts = [], set()
    if estado == "ok":
        for fila in filas:
            if fila["puntaje"] < max(UMBRAL, top * RELATIVO) or len(usados) >= MAX_NOTAS:
                break
            f = por_id[fila["id"]]
            clave = (f["doc"], f["art"])
            if clave in arts:
                continue
            arts.add(clave)
            usados.append(f["id"])
    traza = []
    for fila in filas[:8]:
        f = por_id[fila["id"]]
        if fila["id"] in usados:
            razon = "Usado en la respuesta"
        elif estado == "rechazo":
            razon = "Descartado: la consulta se rechazó"
        elif f["doc"] and (f["doc"], f["art"]) in arts:
            razon = "Descartado: ya se usa otro fragmento del mismo artículo"
        elif fila["puntaje"] < max(UMBRAL, top * RELATIVO):
            razon = "Descartado: puntaje bajo frente al mejor"
        else:
            razon = "Descartado: ya hay tres notas"
        traza.append({"id": fila["id"], "puntaje": fila["puntaje"], "usado": fila["id"] in usados, "razon": razon})
    respuesta = []
    notas = []
    for n, i in enumerate(usados, 1):
        f = por_id[i]
        respuesta.append({"texto": mejor_oracion(f["texto"], q, indice.idf), "nota": n})
        notas.append({"n": n, "id": i})
    return {"pregunta": pregunta, "tokens": q, "estado": estado, "motivo": motivo, "respuesta": respuesta, "notas": notas,
            "traza": traza, "desconocidas": sorted(desconocidas)}
