# Cita

Preguntas y respuestas sobre la Ley 29733 (Protección de Datos Personales) y su reglamento, con recuperación de fragmentos y una cita verificable en cada respuesta: documento, artículo y página. Si los fragmentos no alcanzan, responde «no lo encuentro en estos documentos».

- **En el navegador** (`web/`): consulta con notas al margen, fuentes, la traza de cada respuesta, la evaluación y el método. Todo corre en el navegador.
- **En Python** (`src/cita/`): el mismo buscador, el corpus, las 30 preguntas de evaluación y el generador de datos.

## Qué es y qué no es

- **No usa un modelo de lenguaje.** Busca con BM25 sobre palabras (sin acentos, recortadas a 6 letras, con un léxico corto de términos de uso común) y arma la respuesta con las frases más relevantes de hasta tres fragmentos de artículos distintos. Por eso nunca inventa una frase, pero tampoco reformula.
- **Los textos son paráfrasis resumidas de ejemplo**, no el texto oficial. La numeración de la Ley 29733 sigue la real (Art. 18 información, 19 acceso, 20 rectificación y supresión, 22 oposición); la del reglamento es de ejemplo y se marca así. No es asesoría legal.
- El corpus tiene **59 fragmentos** (35 de la ley y 24 del reglamento), no el texto completo.

## Resultado de la evaluación

30 preguntas escritas a mano (25 dentro de alcance y 5 fuera): **27 totalmente correctas**. 24 de 25 respuestas con la cita correcta y 3 de 5 rechazos correctos. Los dos rechazos que fallan comparten palabras con los documentos («multa», «ley», «protección», «datos») y el buscador los responde en lugar de rechazarlos: es el límite de buscar por palabras. El umbral, el porcentaje relativo y el léxico se ajustaron mirando estas mismas preguntas, así que el resultado es optimista; también se amplió el criterio de la pregunta 1 tras la primera corrida. Python y navegador dan los mismos fragmentos y puntajes en todas las preguntas, comprobado en las pruebas.

## Cómo usarlo

```
pip install -e ".[dev]"
python -m cita
python -m pytest
node --test tests/
python -m http.server 8000 --directory web
```

## Lo que no hace

- No es asesoría legal ni reemplaza el texto oficial.
- No cubre otras leyes ni versiones posteriores a los textos cargados.
- No usa un modelo de lenguaje ni una base vectorial; los estados de «límite de uso» y «error del servicio» son simulados para mostrar el diseño.

## Estructura

```
src/cita/   corpus, buscador, evaluación y generador de datos
web/        aplicación estática (HTML, CSS y JavaScript) y datos generados
tests/      pruebas en Python y en Node
```
