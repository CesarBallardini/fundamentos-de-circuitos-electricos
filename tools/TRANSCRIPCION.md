# Guía de transcripción: del PDF a un capítulo en Markdown

Esta guía fija cómo se pasa cada capítulo (o apéndice) de *Fundamentos de circuitos eléctricos*, 3.ª ed.
(Alexander y Sadiku), a un archivo Markdown fiel al libro, que sirva de fuente para el sitio MkDocs (`docs/`)
y, después, para armar diapositivas de LibreOffice Impress. Todo el material es en español.

## Material de entrada (etapa 1, ya generado)

Para la clave `<clave>` (`cap01` … `cap19`, `apA` … `apG`):

- `book/work/<clave>/pages/pNNNN.png`: cada página renderizada a 150 ppp. **Es la fuente de verdad** para
  ecuaciones, diagramas, tablas y el orden de lectura.
- `book/work/<clave>/pages/pNNNN.txt`: el texto extraído de esa página, con los símbolos matemáticos ya
  corregidos. Úselo para copiar palabras y números sin errores de tipeo, no para el orden ni la estructura de
  las fórmulas (fracciones, integrales y subíndices salen aplanados).
- `book/work/<clave>/manifest.json`: páginas del capítulo (número de PDF y número impreso) y las figuras
  detectadas en cada una, con su rectángulo en puntos PDF.
- `docs/libro/img/<clave>/pNNNN-K.png`: recortes automáticos de las figuras (fotos y dibujos con sus rótulos).

NNNN es el número de página del PDF; el número impreso en el libro es otro (está en el manifiesto).

## Salida

Un único archivo `docs/libro/<clave>-<slug>.md` (por ejemplo `docs/libro/cap03-metodos-de-analisis.md`;
slug en minúsculas, sin tildes, con guiones). Las imágenes que usa quedan en `docs/libro/img/<clave>/`.

## Reglas

### Fidelidad

- Transcriba **todo** el capítulo, en el orden del libro: epígrafe, "Desarrollo de su carrera", secciones,
  ejemplos, problemas de práctica, "Perfiles históricos", resumen, preguntas de repaso con sus respuestas,
  problemas y problemas de mayor extensión. No resuma, no agregue explicaciones propias, no corrija el libro.
  Si encuentra una errata evidente, transcríbala tal cual y agregue una nota HTML `<!-- errata?: ... -->`.
- Omita lo que no es contenido: encabezados y pies de página, números de página, la marca de agua
  "www.FreeLibros.me", marcas de corte.
- Una las palabras cortadas por guion al final de línea ("tensio-" + "nes" → "tensiones") y los párrafos
  partidos entre páginas.
- Al comienzo de cada página del libro, inserte un comentario `<!-- p. 90 (PDF 118) -->` (número impreso y
  de PDF). Si cae en medio de un párrafo, póngalo antes de ese párrafo.

### Estructura

- `# Capítulo 3. Métodos de análisis` (en apéndices: `# Apéndice A. ...`).
- El epígrafe como cita: `> Nunca alguna gran obra ...` y una línea `> — W. J. Wilmont Buxton`.
- Secciones numeradas: `## 3.1 Introducción`; subsecciones `### 3.2.1 ...` o `### Título` si no tienen número.
- Recuadros especiales: `### Desarrollo de su carrera`, `### Perfiles históricos`, `## Resumen`,
  `## Preguntas de repaso`, `## Problemas`, `## Problemas de mayor extensión` (con los mismos títulos que el libro).
- Ejemplos y problemas de práctica: un encabezado `#### Ejemplo 3.3` o `#### Problema de práctica 3.3`, el
  enunciado, `**Solución:**` y la solución; la respuesta de un problema de práctica como `**Respuesta:** ...`.
- Notas al margen: `> **Nota:** texto de la nota.` en el punto donde aparecen.
- Las definiciones y enunciados destacados del libro (texto en recuadro o en negrita aparte) como
  `> **texto**`.
- Problemas de fin de capítulo: un párrafo por problema que empieza con el número en negrita,
  `**3.12** Halle ...`; los incisos `a)`, `b)` como lista. Los subtítulos de grupo (`Sección 3.2 Análisis nodal`)
  como `### Sección 3.2 Análisis nodal`. Los íconos al margen se escriben como etiquetas al final del
  enunciado: `[ML]` (MATLAB), `[PS]` (PSpice), `[e2d]` (diseño); un asterisco del libro (problema difícil)
  se conserva: `**\*3.55**`.
- Tablas como tablas Markdown (con su título `**Tabla 3.1** ...` encima). Netlists, listados de PSpice o de
  MATLAB como bloques de código (```` ```text ```` o ```` ```matlab ````).

### Fórmulas (KaTeX)

- Toda expresión matemática, incluso una variable suelta en el texto ($v_1$, $i_o$, $10\,\Omega$), va en LaTeX
  compatible con **KaTeX**: en línea `$...$`; en bloque `$$` en su propia línea, la fórmula, y `$$` en su
  propia línea, con una línea en blanco antes y después.
- Ecuación numerada del libro: `\tag{3.1}` dentro del bloque (o `\tag{3.3.1}` en los ejemplos).
- Varias ecuaciones alineadas: `\begin{aligned} ... \end{aligned}` dentro de `$$`; sistemas: `\begin{cases}`;
  matrices: `\begin{bmatrix}`; determinantes: `\begin{vmatrix}`. No use `align`, `equation` ni `eqnarray`.
- Respete la notación del libro: decimales con punto (`0.5`), miles con espacio fino (`4\,500`),
  `\text{sen}` y `\cos` (el libro escribe "sen"), unidades en redonda separadas por espacio fino
  (`5\,\text{V}`, `2\,\text{k}\Omega`, `10\,\mu\text{F}`), fasores en negrita como en el libro
  (`\mathbf{V}`), ángulos `\angle 30^\circ`, $j$ para la unidad imaginaria.
- Un signo `$` literal del texto se escribe `\$`.

### Figuras

- Cada figura del libro va donde aparece, como imagen seguida de su leyenda:

  ```markdown
  ![Circuito del ejemplo 3.3: supernodo con fuente de 2 V.](img/cap03/fig-3-09.png)

  *Figura 3.9* Para el ejemplo 3.3.
  ```

  El texto alternativo describe el contenido en pocas palabras; la leyenda copia la del libro.
- Renombre el recorte que usa a `fig-<cap>-<NN>.png` (`fig-3-09.png`; con partes separadas `fig-3-10a.png`,
  `fig-3-10b.png`; en apéndices `fig-A-01.png`). Si una figura no tiene número, use `img-pNNNN-K.png`.
- Revise cada recorte contra la página: si le falta un rótulo, incluye texto que no es de la figura, o la
  figura no fue detectada, recórtela de nuevo con
  `.venv/Scripts/python -I -m coursetools.crop_figure book/work/sadiku-unicode.pdf <página PDF> x0 y0 x1 y1 docs/libro/img/<clave>/<nombre>.png`
  (coordenadas en puntos PDF; en las imágenes de 150 ppp, puntos = píxeles × 72 / 150).
- Al terminar, borre de `docs/libro/img/<clave>/` los recortes `pNNNN-K.png` que no usó (decoraciones, texto
  recortado por error). No toque carpetas de otros capítulos.
- **Mermaid** sólo para diagramas de bloques, diagramas de flujo, jerarquías y esquemas conceptuales (por
  ejemplo, los pasos del método de resolución de problemas o un sistema de bloques con flechas). Esos van como
  bloque ```` ```mermaid ```` (flowchart `LR` o `TD`, rótulos entre comillas, sin fórmulas LaTeX dentro), con la
  misma leyenda debajo, y sin imagen. **Circuitos, gráficas, formas de onda, diagramas fasoriales, fotos y
  capturas de pantalla son siempre imágenes**: Mermaid no puede dibujarlos con fidelidad.

## Forma de trabajo y verificación

- Trabaje por tandas de 5 a 8 páginas: mire cada página (`pNNNN.png`), lea su `.txt`, escriba la tanda al
  final del archivo de salida y anote el avance en su archivo de progreso antes de seguir.
- Al terminar el capítulo, verifique:
  1. `tools/check_markdown.sh docs/libro/<archivo>.md` termina en `OK` (todas las fórmulas compilan en KaTeX y
     todas las imágenes existen). Corrija hasta que pase.
  2. Que estén todas las figuras: compare los números de figura del archivo con los de las leyendas del libro
     (`grep -o "Figura <cap>\.[0-9]*" book/work/<clave>/pages/*.txt | sort -u`) y explique cualquier faltante.
  3. Que estén todos los ejemplos, problemas de práctica y problemas de fin de capítulo, contándolos contra el
     texto extraído.
  4. Relea contra la imagen de la página al menos cinco ecuaciones largas elegidas al azar.
