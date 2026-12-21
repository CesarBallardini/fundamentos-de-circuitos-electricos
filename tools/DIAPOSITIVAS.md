# Guía para escribir las diapositivas de un capítulo

Cada capítulo de Alexander y Sadiku, *Fundamentos de circuitos eléctricos*, 3.ª ed., se convierte en un mazo de
diapositivas Quarto (`slides/capNN-<tema>.qmd`, o `slides/apX-<tema>.qmd` para un apéndice) que se muestra con
reveal.js en portátil, tableta y teléfono, y se exporta a `.pptx` para LibreOffice Impress. Es material de estudio
previo al curso *Power Grid Topology Optimization*. Todo en español.

Las diapositivas se escriben **a partir de los apuntes del capítulo** (`docs/apuntes/capNN-<tema>.md`, guía
`tools/APUNTES.md`): misma notación, mismos ejemplos con los mismos valores, mismas referencias al libro. Las
diapositivas condensan los apuntes; las notas del presentador retoman su explicación. Si los apuntes tienen un error,
se corrige en los dos archivos; quien arma el mazo y no puede editar los apuntes usa el valor correcto en el mazo e
informa el error, que corrige la revisión.

## Regla principal: contenido original

El mazo **resume y explica** el capítulo con palabras propias. No es una copia del libro.

- Ninguna oración del libro se copia, ni se copia cambiando unas pocas palabras. Se lee una sección, se entiende y se
  escribe de nuevo desde cero, con otra estructura (viñetas, pasos, tablas).
- No se reproducen párrafos, recuadros, notas al margen, preguntas de repaso ni enunciados de problemas del libro.
  De los problemas de fin de capítulo sólo se citan los números («ver problemas 2.5 a 2.12»).
- Las ecuaciones, leyes, definiciones técnicas y valores numéricos son hechos: se escriben completos, con la
  notación del libro para que el estudiante pueda seguirlo.
- Citas textuales: en las **notas del presentador** se puede citar el libro para leerlo en voz alta, sólo en frases
  cortas (una o dos oraciones: el enunciado de una ley, una definición clave), entre comillas « » y con la página
  («…» — p. 34). Como máximo una o dos citas por sección del libro; el resto de las notas es explicación propia.
  Nunca se citan párrafos enteros ni pasajes largos. En el cuerpo de las diapositivas no van citas.
- Los ejemplos resueltos explican la solución con razonamiento propio. Si se toma un ejemplo del libro, se cita
  («Ejemplo 2.5 del libro»), el enunciado se resume en una línea con otras palabras y los datos, y la solución se
  desarrolla de nuevo. Los ejemplos originales (circuitos y valores propios) se mantienen junto a los del libro y
  ninguno se quita.
- Cada diapositiva lleva la referencia a la sección, ecuación o figura del libro, para estudiar con el libro al lado.

## Estructura del mazo

1. Encabezado YAML con `title: "Capítulo N: <tema>"` y `subtitle: "Fundamentos de circuitos eléctricos"`.
2. **Objetivos** del capítulo (qué se va a poder hacer al terminar), en una diapositiva.
3. Las secciones del capítulo, en el orden del libro. Una sección de nivel 1 (`# 2.3 Nodos, ramas y lazos`) abre cada
   sección del libro; dentro, una diapositiva (`## Título`) por idea.
4. **Ejemplos resueltos**: todos los ejemplos de los apuntes, cada uno con su dibujo (esquema propio o recorte del
   libro), junto a la sección que aplican. Un ejemplo largo ocupa varias diapositivas (enunciado y figura, planteo,
   solución, verificación); un ejemplo del libro ocupa hasta tres diapositivas con el mismo título y un sufijo
   corto: figura y planteo; ecuaciones; solución y verificación, con el resultado en la última. El mazo busca
   completitud: se agregan las diapositivas que hagan falta, sin tope.
   **Todos los ejemplos del libro** tienen diapositiva, titulada «Ejemplo N.M del libro: <tema>» (o, si la
   diapositiva trata otra cosa y el ejemplo es su aplicación, «<tema> (ejemplo N.M del libro)»), con la figura si
   tiene circuito, el resultado, la referencia con página y notas de 60–200 palabras.
   **No se quita ninguna figura:** un esquema nuevo se agrega junto a la figura que ya estaba, en otra diapositiva si
   no entran juntos; nunca la reemplaza. Un esquema que sólo se lee achicado pasa a su propia diapositiva (figura y
   una viñeta) y el cálculo a la siguiente.
5. **Aplicaciones** (las del libro, resumidas) y **Resumen** del capítulo: una o dos diapositivas con lo esencial.
6. Una diapositiva **Para practicar**: los números de problemas del libro recomendados por sección y, si
   existe, el enlace a la página de ejercicios resueltos (`../exercises/sadiku-capNN/`).
   La siguen las diapositivas **Para practicar: las figuras (k de n)**, que escribe `src/coursetools/practicar.py`
   (`uv run --frozen python -I -X utf8 -m coursetools.practicar capNN`; sin capítulo, todos los que tienen página de
   respuestas): cada problema de la columna «Para empezar» (o de la tabla de los apuntes, si el mazo no la tiene)
   con su número y su figura, todo enlazado a su bloque de las respuestas (`../respuestas/capNN-<tema>/#pN-M`); los que
   no tienen figura, en una línea «Sin figura»; una diapositiva en la que ninguno tiene figura se titula «Para
   practicar: sin figura (k de n)». Las figuras salen de `src/course/respuestas/capNN/figuras.json`; si
   `slides/img/capNN/fig-N-MM.png` falta, se copia de `docs/respuestas/img/capNN/` (esas figuras tienen su otro lado
   en las respuestas, no en los apuntes). Se dibujan a 0.65 de su tamaño (letra de 14 px en el portátil) y en cada
   diapositiva entran las que caben: ocho problemas con figura y doce en total como máximo. La referencia y las notas salen de
   `src/course/respuestas/capNN/practicar.json` (`{"4.10": {"pagina": 163, "tema": "…"}}`): la página impresa donde
   empieza el enunciado y una frase propia sobre lo que practica el problema; `python -m coursetools.practicar --paginas capNN`
   agrega los problemas que faltan, con la página leída de `book/work/capNN/pages/` y el tema vacío, para
   completarlo a mano. El bloque va entre `<!-- practicar:inicio -->` y `<!-- practicar:fin -->`: no se edita a
   mano; se cambia el JSON o la tabla y se corre de nuevo, que reemplaza el bloque. El mismo script enlaza los
   números de «Para empezar» de los apuntes con sus respuestas.

No hay tope de diapositivas: la cantidad la fija el contenido (decisión del dueño, diciembre de 2026). Cada
diapositiva sigue respetando los límites de cuerpo y de figura de abajo; si algo no entra, va a una diapositiva más. Las de título de sección llevan notas breves (20 a 60 palabras): qué viene y por qué.

## Cada diapositiva

```markdown
## Ley de corrientes de Kirchhoff

- La suma algebraica de las corrientes que entran a un nodo es cero.
- Es la conservación de la carga: un nodo no acumula carga.

$$
\sum_{n=1}^{N} i_n = 0
$$

::: {.ref}
Sección 2.4, ecuación (2.13), figura 2.16.
:::

::: {.notes}
Explicación para el presentador, en prosa y con palabras propias: por qué vale la ley, cómo se aplica, el error
típico (los signos de las corrientes que salen) y cómo conecta con lo que sigue.
:::
```

- **Cuerpo:** como máximo 5 viñetas de hasta unas 15 palabras, o una fórmula con 2 o 3 viñetas, o una figura con 1 o
  2 viñetas. Si no entra, se divide en dos diapositivas. Nada de párrafos en el cuerpo.
- **Notas** (`::: {.notes}`): obligatorias en cada diapositiva salvo la portada. Son la explicación que el presentador
  da en voz alta: entre 60 y 200 palabras, en prosa, completas y correctas, con la intuición física, los pasos que el
  cuerpo omite y los errores típicos. Se exportan como notas del presentador del `.pptx`.
- **Referencia** (`::: {.ref}`): sección, ecuación, figura o ejemplo del libro, con la página donde empieza lo que la
  diapositiva trata (el ejemplo, no su figura, si están en páginas distintas).
- **Fuente de texto:** una oración por línea, para que `git diff` muestre exactamente qué oración cambió.
- Para mostrar los pasos de una solución de a uno se puede usar la pausa de reveal.js (`. . .` en una línea sola).
- No usar `{.smaller}`: a 1280×720 deja el texto y las referencias ilegibles. Si no entra, se divide la diapositiva.
  Tampoco `\small` ni otros tamaños dentro de una fórmula: el .pptx no puede convertirla. Una matriz ancha lleva su
  nombre y su unidad en una viñeta arriba («$\mathbf{Y}_{\text{bus}}$, en mS:») y la fórmula sólo la matriz.
- Un renglón que empieza con «a)» o «b)» se vuelve una lista con letras («a.»): escribir `a\)`.
- Tablas de 8 filas como máximo, sin contar el encabezado; con más, la tabla y la referencia llegan al pie de página.
  Si la tabla de «Para practicar» de los apuntes tiene más filas, se juntan secciones vecinas en una fila.
  Con tres columnas: nombres de sección cortos y `tbl-colwidths="[42,34,24]"`; una fila separadora larga de guiones
  angosta la columna «Todos» y empuja la tabla al pie.
- Una imagen de otro capítulo se usa en su lugar (`img/cap10/…`), sin copiarla: queda una sola copia y una corrección
  llega a todos los mazos.
  Una tabla larga con fórmulas altas (fracciones apiladas) también llega al pie: en ella, fracciones en línea (`a/b`).
- Un bloque `cases` con exponenciales y una columna de unidades no entra en una columna de 68 % o menos: una viñeta
  por intervalo.
- Una fórmula en display con tres términos, o con valores polares con ángulo, suele pasar los 1280 px: dos términos
  por línea como máximo.
- La primera línea de una netlist de SPICE es su título y cuenta entre las 15; sin `.print` ni `.end`, como en la
  página de ejercicios, se muestra y corre igual.
- Un diagrama mermaid LR con rótulos en las flechas queda con letra muy chica: tres o cuatro cajas, sin rótulos en
  las flechas.
- Bloques de código (una netlist): hasta unas 15 líneas, en una columna de 55 % o más.
- Gráficas y esquemas propios (formas de onda, barridos, un circuito que el libro no dibuja): los dibuja
  `src/coursetools/figures/capNN.py` (grupo `graficas` de `pyproject.toml`) y se guardan en `slides/img/capNN/` y
  `docs/apuntes/img/capNN/`: las gráficas de matplotlib como `grafica-<tema>.png`; los esquemas, con los símbolos
  de schemdraw y el estilo de `src/coursetools/figures/esquemas.py`, como `esquema-<tema>.png`;
  `fig-N-MM` queda para las figuras del libro.
  Los ayudantes comunes (`secundario`, `nodo`, `nodo_suelto`, `tierra`, `lazo`, `ohm`, `linea`, `NOTA`) se importan
  de `esquemas.py`, no se copian al script (ver `tools/APUNTES.md`).
  Todo texto de una gráfica o un esquema propio mide al menos 16 px en el portátil (1366×768) donde un mazo lo
  muestra: si la diapositiva achica una imagen ancha, se agranda la letra (`secundario(…, fontsize=20)`), se achica
  la figura en pulgadas con la misma letra en puntos, se recorta el margen en blanco o la imagen pasa a su propia
  diapositiva. Lo comprueba `tests/coursetools/test_letra.py`, con las cajas de cada imagen en los mazos guardadas
  en `tests/coursetools/data/cajas_mazos.json`; un capítulo solo se revisa con
  `uv run --frozen --group graficas python -I -X utf8 -m coursetools.medir_letra capNN`. `make pr-check` vuelve a
  medir las cajas de los mazos que revisa (y de todo mazo que muestre una imagen propia cambiada): si alguna se
  movió más de medio px, el JSON cambia, entra en el commit y la prueba se repite con él. Fuera de pr-check, después
  de `make slides`: `make letra-cajas` (todos los mazos, unos 3 min) o `make letra-cajas MAZOS="capNN-….html"`.
  Los picos y cruces que el script imprime o rotula se calculan exactos (raíz de la derivada, bisección), no se leen de
  la grilla de muestreo, para que coincidan con el texto.
  Ruff sólo sobre el script propio (`uv run --frozen ruff format src/coursetools/figures/capNN.py` y `ruff check` igual): otros
  agentes pueden estar editando los demás scripts de la carpeta.
  Cada función lleva anotaciones de tipos (ruff ANN en `src/coursetools/`), y pyright las revisa:
  `uv run --frozen --group graficas pyright src/coursetools/figures/capNN.py`. Los tipos de puntos, elementos y rótulos son los
  de `esquemas.py` (`XY`, `elm.Element`, `Nota`). Un cambio en un script que no debe cambiar las figuras se comprueba
  generándolas antes y después en una carpeta de borrador y comparando los PNG byte a byte.
- Una figura alta y angosta queda chica con el límite de 55vh: se le da más alto con
  `{style="max-height: 64vh"}`, que es lo máximo que entra en el portátil antes del pie si nada sigue a la figura;
  con una viñeta y la referencia debajo, 60vh.
- Una gráfica ancha de dos paneles (unos 2.4:1, y también desde 1.85:1) se lee mal en una columna del 62 %: va a todo
  el ancho, a unos 48–50vh, con una viñeta debajo; con dos viñetas, 44vh como máximo (con 46vh llega al pie).
- Un código en línea largo dentro de una viñeta no se corta y puede pasar el borde derecho: se acorta.
- Una gráfica de un solo panel en una columna del 64 % queda limitada por el alto máximo, no por el ancho: conviene
  una figura más cuadrada (unos 1.35:1) que una de 16:9.
- Ángulos negativos con llaves: `\angle{-2.84^\circ}`, `\angle{-\theta}`, en apuntes, mazos y ejercicios. KaTeX
  toma `\angle -2.84^\circ` como una resta y separa el signo («∠ − 2.84°»). En los rótulos de las gráficas
  (mathtext de matplotlib) pasa lo mismo.
- Una gráfica de dos paneles para todo el ancho (una caja de unos 1200 × 424 px en el portátil) se dibuja de unos
  11–13 × 4.6–5.8 pulgadas. En esa caja manda el alto: la letra queda de pt / 72 × 424 / alto en pulgadas px, y 16 pt
  en 5.8 pulgadas de alto dan 16.2 px.
- Si no hay página de ejercicios del capítulo, «Para practicar» cita los problemas del libro y la página de
  respuestas, si existe.
- Los apéndices: el mazo se titula «Apéndice X: …» y cita las páginas como las imprime el libro («A-1», «A-8»), no
  con la regla de la página del PDF menos 28.
- Una tabla de 4 o 5 columnas con expresiones como $V_m$ en las celdas se parte mal: un valor por columna y
  `tbl-colwidths`.
- Una tabla de muchas columnas (7) o de filas con fórmulas llega al pie en el portátil aun con pocas filas: rótulos
  de fila cortos, y valores breves («≈ 0») en las celdas angostas.
- Una figura del libro con paneles apilados (alta y angosta) se muestra dos veces lado a lado, cada copia con alto y
  ancho fijos en px, `max-width: none`, `object-fit: cover` y `object-position: top` o `bottom`; con alturas en %
  o vh el ancho de la columna limita la imagen y el recorte sale mal. El archivo no se toca.
- Dos figuras y una tabla de tres filas en la misma diapositiva: figuras de unos 23vh para que la referencia no llegue
  al pie.
- Las notas de una diapositiva con varias erratas quedan cerca de las 200 palabras: dejar lugar para ellas.
- Una figura ancha con una fórmula debajo puede empujar la referencia al pie: poner la figura y la fórmula en
  columnas (`:::: {.columns}`, de 68 % y 32 %).
- Tablas de tres o más columnas: el ancho relativo de cada columna se fija con el número de guiones de la fila
  separadora (`|:----|:------------|:----|`); pandoc respeta esos anchos sólo si alguna fila de la tabla supera
  los 72 caracteres. En una tabla corta, los anchos se fijan con el atributo de Quarto en la línea de leyenda:
  `: {tbl-colwidths="[30,70]"}` debajo de la tabla.
- Montos de dinero: «USD 66.60» y no con el signo `$`, que KaTeX toma como fórmula.
- Separador decimal: el punto, como en el libro (14.4 Ω).

## Fórmulas

- KaTeX: `$…$` en línea y `$$…$$` en bloque, en líneas propias. Nada de `\(...\)` ni entornos que KaTeX no soporte.
- Fasores y vectores en negrita (`\mathbf{V}`), unidades en texto (`10\,\text{V}`), ángulos con `\angle`.
- Usar la misma notación que el libro (por ejemplo, $v$ e $i$ minúsculas para valores instantáneos).
- Fórmulas anchas: no más de dos fracciones grandes por renglón; las filas largas van una debajo de otra
  (`aligned`) o en bloques `$$` separados, para que no se salgan de la diapositiva.
- El proyecto ya fija `auto-stretch: false`: una figura sola no necesita `.nostretch` ni alto fijo; su tamaño máximo
  lo da `estilo.scss`.

## Figuras y diagramas

- Los circuitos se muestran con la figura del libro, recortada del PDF, como apoyo visual de una diapositiva propia.
  Se copia de `docs/apuntes/img/capNN/` (donde la dejaron los apuntes; si falta, se recorta y se guarda en los dos
  lugares) a `slides/img/capNN/fig-N-MM.png` (con el número de figura del libro) y se inserta con un texto alternativo
  descriptivo en `fig-alt` (el texto entre corchetes se mostraría como epígrafe visible, y se deja vacío):
  `![](img/cap02/fig-2-12.png){fig-alt="Circuito con fuente de 10 V y resistores de 2 Ω y 3 Ω en serie."}`.
- Se usan sólo las figuras que la diapositiva necesita (circuitos de ejemplos, esquemas clave), no todas las del
  capítulo, y nunca fotografías del libro.
- Recortes: los automáticos están en `docs/libro/img/capNN/pNNNN-K.png` (pueden incluir el pie «Figura x.y» o cortar
  rótulos); `src/coursetools/crop_figure.py` recorta un rectángulo exacto del PDF a 200 ppp. Las páginas a 150 ppp están en
  `book/work/capNN/pages/pNNNN.png`, con su texto en `pNNNN.txt` (coordenadas: puntos = píxeles × 72 / 150).
  El PDF con fuentes corregidas es `book/work/sadiku-unicode.pdf`.
- Diagramas de bloques, de flujo o de pasos de un método: Mermaid (bloque ` ```{mermaid} `), dibujados de nuevo.
  Mermaid no sirve para dibujar circuitos.
  La letra por omisión es chica para una diapositiva: empezar el diagrama con
  `%%{init: {"themeVariables": {"fontSize": "24px"}}}%%`, usar rótulos cortos (los largos se cortan dentro de
  las cajas) y preferir `flowchart TB` para cadenas largas.
- Los circuitos de los ejemplos originales llevan su esquema propio (schemdraw) y se describen además con texto y
  fórmulas, o con una tabla de elementos y nodos.

## Verificación

Cada agente trabaja en su carpeta de borrador (la que indica su consigna) para no chocar con otros agentes que
renderizan al mismo tiempo:

```sh
# Copiar la configuración y el mazo a la carpeta de borrador y renderizar ahí
cp slides/_quarto.yml slides/estilo.scss <borrador>/ && cp slides/capNN-*.qmd <borrador>/ && cp -r slides/img <borrador>/
MSYS_NO_PATHCONV=1 docker run --rm -v "$(cygpath -m <borrador>):/slides" -w /slides fundamentos/quarto \
  quarto render capNN-<tema>.qmd
# Comprobar el mazo en teléfono, tableta y portátil (capturas en <borrador>/capturas)
MSYS_NO_PATHCONV=1 docker run --rm --init --ipc=host -v "$(cygpath -m <borrador>/_site):/site:ro" \
  -v "$(cygpath -m "$PWD/tools/check_slides.mjs"):/opt/check/check_slides.mjs:ro" -v "$(cygpath -m <borrador>/capturas):/out" \
  -w /opt/check fundamentos/playwright node check_slides.mjs /site /out capNN-<tema>.html
# Fórmulas e imágenes
tools/check_markdown.sh slides/capNN-<tema>.qmd
```

- El render no muestra advertencias, `check_slides.mjs` da `ok` en los tres tamaños y `check_markdown.sh` da `OK`.
  En cada push a `main` (un merge), el job `diapositivas` del workflow `build` corre `make slides-check` sobre todos
  los mazos; un mazo que falla no se publica. En un pull request ese job se salta: antes de cada commit,
  `make pr-check` genera todos los mazos y revisa los que cambiaron (todos, si cambió algo común como
  `_quarto.yml` o `estilo.scss`; `TODO=1` los revisa siempre todos). `make slides-check MAZOS="capNN-<tema>.html"`
  revisa sólo esos. Si una verificación falla porque no se descargó algo externo (KaTeX del CDN),
  `check_slides.mjs` la repite hasta tres veces antes de darla por fallida.
- Mirar las capturas: ninguna diapositiva se desborda en el portátil o la tableta, las figuras se leen y en el
  teléfono nada queda cortado.
- `check_slides.mjs` también verifica la extensión de las notas (20–60 palabras en títulos de sección, 60–200 en
  las demás). Con `--cada-diapositiva` (antes de los nombres de mazo) guarda una captura de cada diapositiva en la
  tableta y el portátil (`<mazo>-portatil-NN.png`) y una por pantalla en el teléfono (`<mazo>-telefono-NNN.png`).
  Las palabras de las notas se cuentan sólo en la pasada del portátil: la tableta puede dar ok y el portátil fallar.
- `check_slides.mjs` también señala, en tableta y portátil, el contenido que se mete en el pie de página o se sale
  por el borde derecho. Igual hay
  que mirar las capturas: no ve una tabla apretada ni una figura demasiado chica. Para mirarlas de a muchas:
  `.venv/Scripts/python -I -m coursetools.hoja_de_contacto <borrador>/capturas 'capNN-*-tableta-*.png' 4 3 400 <borrador>/hojas/tableta`
  (para el teléfono: `'capNN-*-telefono-*.png' 6 3 300`).
  Las hojas se arman aunque el control falle: son las que muestran qué corregir.
- Al agregar una errata u otra línea a las notas de una diapositiva, volver a contar: si pasa de 200 palabras, se
  recorta en la misma edición.
- Releer el mazo buscando frases que se parezcan al libro y reescribirlas.
- Ningún archivo nombra una IA, un modelo, su fabricante ni un asistente.

## Convenciones comunes (apuntes, diapositivas, respuestas)

- **Registro:** prosa profesional, descriptiva y sin carga emotiva, como la del libro. Voz impersonal («se
  obtiene», «se presentan»), sin primera ni segunda persona. Un resultado «resulta» o «se obtiene», no «sale». Sin
  personificaciones ni vocabulario moral («castiga», «engaña», «el culpable»), sin sustantivos figurados («truco»,
  «trampa», «atajo», «receta», «la cuenta»), sin regionalismos («chico», «acá», «recién», «de golpe», «o sea»), sin
  muletillas ni énfasis vacío («justo», «simplemente», «muy», «enorme»), sin adjetivos de valoración («interesante»,
  «fácil», «cómodo»), sin exclamaciones y sin preguntas retóricas en el texto ni en las viñetas. Las notas del
  presentador siguen el mismo registro.
- **Páginas:** se citan las páginas impresas del libro, que son la página del PDF menos 28 (la página 109 del PDF es
  la 81 impresa). Los archivos `book/work/capNN/pages/pNNNN.*` usan la numeración del PDF.
- **Erratas del libro:** se escribe el valor correcto y se señala con una admonición
  `!!! warning "Errata del libro"` en los apuntes y los ejercicios (en las diapositivas, una línea en las notas):
  qué dice el libro, qué debería decir y por qué. En las notas, con la forma fija «Errata del libro: (2.17), p. 38,
  dice …; debe decir …, porque …».
  La matemática va en KaTeX en los apuntes y en Unicode en las notas; una errata por línea, nunca dos juntas.
- **Última cifra:** un valor del libro que difiere del recalculado sólo en la última cifra, por redondeo, no es una
  errata: se escribe el valor recalculado y una nota entre paréntesis, «53.47 W (el libro redondea la última cifra y
  escribe 53.48 W)», igual en los apuntes y en las notas.
- **Retoque de recortes:** si la barra gris del margen o un ícono del libro se superpone a la figura y un rectángulo
  no la evita, se puede pintar de blanco con PIL; nunca se modifica el contenido del circuito.
- **Rótulos que faltan en el PDF** (pasa: «2» en lugar de «p₂»): se pueden restituir redibujándolos en la misma
  posición, con el valor tomado del texto del libro, y se dice en una línea junto a la figura (o en las notas).
- **Figuras en los dos lados:** toda figura que usan las diapositivas está también en `docs/apuntes/img/capNN/`, con el
  mismo nombre y el mismo contenido (byte a byte). Si el mazo necesita otra composición (paneles lado a lado, a y b
  juntos), la suya lleva otro nombre (`fig-1-04-lado.png`, `fig-2-60-ab.png`), también en las dos carpetas.
- **Bordes de los recortes:** mirar el borde inferior de cada recorte; no deben quedar restos del pie «Figura x.y».
- **Enlaces a otras páginas MkDocs** desde los apuntes: al archivo `.md` (`../exercises/sadiku-cap02.md`). Desde las
  diapositivas, a la URL publicada del sitio (`../exercises/sadiku-cap02/`).
- **Fórmulas y el shell:** los archivos se escriben con las herramientas de edición de archivos, no con `echo`,
  `sed -i` ni heredocs del shell, que pueden comerse una barra invertida (`\\` queda `\`, y las filas de una matriz se juntan).
  `tools/check_markdown.sh` señala las filas terminadas en una sola barra.
- **Normas y datos externos:** un valor que no sale del libro (una norma, un dato típico de la red) se presenta como
  valor de referencia, con su origen, y sin detalles de cláusulas citados de memoria.
- **Datos supuestos:** en un ejemplo propio, los valores inventados (tensión de la barra, impedancia de la línea,
  límites) se rotulan «datos supuestos», en el cuerpo y en las notas del presentador.
- **Terminología del libro:** se usan los términos de la edición en español («análisis de lazo», «superlazo»,
  «PSpice») y, si hay un sinónimo más común, se lo menciona una vez («también llamado análisis de mallas»).
  Corriente continua: «cd» y «ca», como el libro («cd», también llamada corriente continua, una vez).
  Otros términos del libro: «retroalimentación» (no «realimentación», que se menciona una vez como sinónimo).
