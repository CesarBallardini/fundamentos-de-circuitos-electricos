# Guía para escribir los apuntes de un capítulo

Los apuntes son la versión de estudio de cada capítulo de Alexander y Sadiku, *Fundamentos de circuitos eléctricos*,
3.ª ed.: una página MkDocs por capítulo, `docs/apuntes/capNN-<tema>.md` (o `apX-<tema>.md` para un apéndice), que
se lee junto al libro antes del curso *Power Grid Topology Optimization*. Las diapositivas del capítulo
(`slides/capNN-<tema>.qmd`, ver `tools/DIAPOSITIVAS.md`) se escriben **después**, a partir de estos apuntes: los
apuntes son la fuente de los conceptos, la notación y los ejemplos. Todo en español.

## Regla principal: contenido original

Las mismas reglas de originalidad de `tools/DIAPOSITIVAS.md`, sin excepciones:

- Se resume y explica con palabras propias, con otra estructura que la del libro. Ninguna oración del libro se
  copia, ni se copia cambiando unas pocas palabras. No se reproducen párrafos, recuadros, notas al margen, preguntas
  de repaso, enunciados de problemas ni las secciones «Perfiles históricos» o «Desarrollo de su carrera».
- Ecuaciones, leyes, definiciones técnicas y valores numéricos son hechos: se escriben completos, con la notación y
  la numeración de ecuaciones del libro como referencia (`\tag{2.13}` sólo si es la ecuación del libro).
- Citas textuales: como en las notas del presentador, sólo frases cortas (una o dos oraciones), entre « », con la
  página, y como máximo una o dos por sección del libro.
- Los ejemplos tomados del libro se citan («Ejemplo 2.5 del libro»), con el enunciado resumido en una línea con otras
  palabras, y se resuelven de nuevo con razonamiento propio. Todos se desarrollan (ítem 4 de «Estructura de la
  página»); los ejemplos originales se mantienen junto a ellos y ninguno se quita.
- `docs/libro/` contiene transcripciones del libro: **no** se usan como fuente de texto. La fuente son las páginas
  escaneadas (`book/work/capNN/pages/pNNNN.png`) y su texto (`pNNNN.txt`), para entender y verificar.

## Estructura de la página

1. `# Capítulo N: <tema>` y un párrafo de presentación: de qué trata el capítulo y para qué sirve más adelante (en
   particular, en el análisis de redes eléctricas de potencia, cuando corresponda).
2. `## Objetivos`: lista de lo que se puede hacer al terminar.
3. Una sección `## N.M <título>` por cada sección del libro, en su orden, con subsecciones `###` por idea. Cada sección
   explica el concepto, da las fórmulas, la intuición física, los casos particulares y los errores típicos.
4. Ejemplos resueltos junto a la sección que aplican, como
   `### Ejemplo propio 2.3: <tema>` (original) o `### Ejemplo 2.5 del libro: <tema>`, con enunciado, planteo,
   solución paso a paso y verificación (por ejemplo, el balance de potencia). Cada número se verifica con un cálculo
   en Python. El número de un ejemplo propio es el de su mazo («Ejemplo resuelto 3 (original)» del capítulo 2 da
   «Ejemplo propio 2.3»; si el mazo no los numera, como en los capítulos 13 y 14, que dicen sólo «Ejemplo
   propio: <tema>», k = 1, 2, … sigue el orden de los apuntes); cada ejemplo propio de un mazo está en los apuntes
   con su figura, sus pasos rotulados y su caja «Código del ejemplo propio 2.3» (`propio_2_3.{py,m,cir}`). Los
   títulos de antes, `### Ejemplo: <tema>`, se renombran al completar el capítulo, sin duplicar el desarrollo.
   Después de cada ejemplo del libro va su problema de práctica, `#### Problema de práctica 2.5: <tema>`: el pedido
   con palabras propias y la página, la respuesta del libro (con su errata, si la tiene), los mismos pasos rotulados,
   la figura si tiene circuito y la caja «Código del problema de práctica 2.5» (`problema_de_practica_2_5.{py,m,cir}`,
   con sus pruebas junto a las de los ejemplos; el nombre no es `practica_2_5`, que ya usan los programas de los
   ejercicios resueltos en `src/course/exercises/` y que repetido rompería los módulos de las pruebas).
   **Todos los ejemplos del libro** están en los apuntes, cada uno desarrollado bajo su propio encabezado
   `### Ejemplo 2.5 del libro: <tema>`: enunciado en una línea con la página, la figura si tiene circuito, y los
   pasos rotulados *Planteo.*, *Ecuaciones.*, *Solución.* y *Verificación.*, con los valores intermedios (con las
   cifras que hagan falta para que el resultado se reproduzca) y su caja de código. No quedan listas de ejemplos
   «resueltos en una línea». El modelo es el ejemplo 10.3 de los apuntes del capítulo 10.
   Cada resultado que el libro deduce o justifica se explica con su deducción, sus condiciones de validez y los
   errores típicos, bajo un encabezado «Origen de …» cuando ocupa más de un párrafo.
   Al resolver de nuevo un ejemplo del libro conviene verificarlo de otra forma que el libro (un balance de
   potencia, otro método), lo que además deja claro que la solución es propia.
   Si las diapositivas del capítulo ya existen, se reutilizan sus ejemplos originales con los mismos valores.
5. `## Resumen`: lo esencial en una lista o una tabla de fórmulas.
6. `## Para practicar`: los números de los problemas del libro recomendados por sección y, si existe, el enlace a la
   página de ejercicios resueltos (`../exercises/sadiku-capNN.md`).
   Los números de la columna «Para empezar» de su tabla enlazan con el bloque de cada problema en la página de
   respuestas (`[4.10](../respuestas/cap04-teoremas-de-circuitos.md#p4-10)`); los escribe `python -m coursetools.practicar capNN`
   (ver el ítem 6 de `tools/DIAPOSITIVAS.md`), que deja como están los números ya enlazados.

Cada sección termina con una línea de referencia en cursiva: *Libro: sección 2.4, ecuaciones (2.13)–(2.17), figuras
2.16–2.20.*

## Formato

- Markdown de Material for MkDocs. Fórmulas KaTeX: `$…$` en línea y `$$…$$` en bloque, en líneas propias; nada de
  `\(...\)` ni entornos que KaTeX no soporte. Fasores en negrita (`\mathbf{V}`), unidades en texto.
- Una oración por línea en el archivo fuente, para que `git diff` muestre qué oración cambió.
- Admoniciones de Material para destacar: `!!! note`, `!!! tip` (atajos), `!!! warning` (errores típicos).
- Tablas para comparar (serie frente a paralelo, tipos de fuentes).
- Diagramas de bloques, de flujo o de pasos de un método: bloque ` ```mermaid `, dibujados de nuevo. Mermaid no
  sirve para dibujar circuitos.

## Figuras

- Los circuitos se muestran con la figura del libro recortada del PDF, como apoyo de una explicación propia.
  Se guardan en `docs/apuntes/img/capNN/fig-N-MM.png` (número de figura del libro) y se insertan con texto
  alternativo descriptivo: `![Circuito con fuente de 10 V y resistores de 2 Ω y 3 Ω en serie.](img/cap02/fig-2-12.png)`.
  Las diapositivas copian de ahí las que necesiten.
- Sólo las figuras necesarias (circuitos de ejemplos, esquemas clave); nunca fotografías del libro.
- Si a la figura le falta un rótulo en el propio PDF (pasa: «2» en lugar de «p₂»), el texto alternativo y la
  explicación dicen cuál es el rótulo correcto.
- Recortes: `python -m coursetools.crop_figure book/work/sadiku-unicode.pdf <página> x0 y0 x1 y1 <salida.png>` recorta un
  rectángulo exacto a 200 ppp (puntos PDF = píxeles × 72 / 150 en las páginas de `book/work/capNN/pages/`). Los
  recortes automáticos de `docs/libro/img/capNN/pNNNN-K.png` pueden servir de punto de partida, pero suelen incluir el
  pie «Figura x.y» o cortar rótulos: comprobar cada recorte mirándolo.
- Los circuitos de los ejemplos originales llevan un esquema propio dibujado con schemdraw (ver «Gráficas y esquemas
  propios»), además de la descripción con texto, fórmulas o una tabla de elementos y nodos.
- **No se quita ninguna figura:** un esquema nuevo se agrega junto a la figura que ya estaba (en el mazo, en otra
  diapositiva si no entran juntos); nunca la reemplaza.

## Código de los ejemplos del libro

Cada ejemplo del libro tiene sus programas sueltos en `src/course/apuntes/capNN/`: `ejemplo_N_M.py` y
`ejemplo_N_M.m` siempre, y `ejemplo_N_M.cir` si tiene un circuito cuya simulación da al menos una de las magnitudes
del ejemplo. Siguen la misma forma que los de los problemas (sección «Código de cada problema» de
`tools/RESPUESTAS.md`: `resolver()` y `main()` que imprime «nombre = valor unidad», función de Octave sin
argumentos, líneas `* respuesta:` en la netlist), con dos diferencias: el docstring cita la página del libro y
termina con «Respuesta del libro: …», y las claves las elige el ejemplo, porque no hay una función de soluciones.
Corren también en el navegador, con las mismas condiciones (viñeta «En el navegador» de esa sección), y valen
igual las viñetas de fasores, ngspice, unidades e `integral` de Octave.
Un ejemplo que el libro resuelve sólo con símbolos se evalúa con valores marcados «datos supuestos» en el
docstring.

- En los apuntes, debajo del texto del ejemplo (y de su figura) y antes de sus admoniciones de errata, va la caja
  plegada:

  ````markdown
  ??? example "Código del ejemplo 2.5"

      === "SPICE (Interactivo)"

          ```spice
          --8<-- "src/course/apuntes/cap02/ejemplo_2_5.cir"
          ```

      === "Python"

          ```python title="ejemplo_2_5.py"
          --8<-- "src/course/apuntes/cap02/ejemplo_2_5.py"
          ```

      === "Octave"

          ```matlab title="ejemplo_2_5.m"
          --8<-- "src/course/apuntes/cap02/ejemplo_2_5.m"
          ```
  ````

  Sin `.cir`, la caja tiene sólo las pestañas Python y Octave. La pestaña SPICE no lleva `title`: el simulador del
  navegador reemplaza el bloque.
  Si un ejemplo queda como viñeta de una lista, la caja va dentro de la
  viñeta, con cuatro espacios más (las pestañas con ocho, los bloques con doce), para no partir la lista. Lo que la
  viñeta tenga después de una línea en blanco (otro párrafo, la figura) también lleva cuatro espacios: con dos,
  Markdown cierra la lista ahí y la caja indentada se vuelve un bloque de código.
  En el sitio, el contenido de la caja se carga recién al abrirla: `src/coursetools/hooks/cajas_diferidas.py` lo saca a
  `cajas/<ejemplo-N-M>.html` junto a la página y `docs/assets/js/cajas-diferidas.js` lo trae. Para eso la caja es
  `??? example` (plegada) y su título empieza con «Código del»; otra caja queda entera en la página.
- `tests/course/apuntes/capNN/test_ejemplos_capNN.py` compara las tres versiones con el resultado del libro (dict
  `LIBRO`: valores y tolerancia relativa según el redondeo impreso; si el libro tiene una errata, el valor corregido
  y un comentario), y comprueba que cada ejemplo tenga su `.py`, su `.m` y su caja en los apuntes, y que cada
  snippet apunte a un archivo que existe. Usa los fixtures `cajas`, `spice` y `octave_tests` que
  `tests/course/conftest.py` toma de los ejercicios resueltos.
- Si la página de ejercicios resueltos (`docs/exercises/sadiku-capNN.md`) ya tenía archivos de un ejemplo, se
  **mueven** a `src/course/apuntes/capNN/` (no se duplican), sus pruebas pasan a
  `tests/course/apuntes/capNN/test_ejemplos_capNN.py` y los snippets de la página de ejercicios se apuntan a la
  nueva ruta. Los problemas de práctica quedan en `src/course/exercises/capNN/`, con sus pruebas en
  `tests/course/exercises/capNN/`.

## Verificación

```sh
tools/check_markdown.sh docs/apuntes/capNN-<tema>.md   # fórmulas KaTeX e imágenes: debe dar OK
uv run --frozen pytest -q tests/course/apuntes/capNN tests/course/exercises/capNN
```

- Releer la página buscando frases que se parezcan al libro y reescribirlas.
- Comprobar cada resultado numérico de los ejemplos con Python.
- Ningún archivo nombra una IA, un modelo, su fabricante ni un asistente.

## Inventario

Cada ejemplo y ejercicio tiene su figura (si describe un circuito con valores para calcular), su desarrollo paso a
paso y su caja de código (Python y Octave, y SPICE si hay un circuito que ngspice pueda calcular). El inventario de
cada capítulo da el veredicto de cada ítem, y `coursetools.auditar_ejemplos` comprueba lo que exige:

- `src/course/apuntes/capNN/inventario.json`: «ejemplo N.M», «práctica N.M» y «propio N.k»;
  `src/course/respuestas/capNN/inventario.json`: «N.M», cada problema de fin de capítulo.
- Cada entrada es `{"circuito": true, "spice": true, "motivo": ""}`. Un circuito: dos o más elementos conectados, o
  una fuente con una carga, con valores para calcular (un capacitor solo con su tensión dada no lo es). `spice`:
  ngspice calcula lo pedido (cd, ca o transitorio); un circuito sin SPICE lleva el motivo («pide un diseño», «es
  simbólico»). null en los dos mientras el ítem no se revisó: así entran los problemas de práctica antes de estar
  en la página.
- Con veredicto, el ítem tiene que estar en su página con tres o más pasos rotulados (uno de verificación), la caja
  con sus pestañas y, si es un circuito, una imagen `fig-…` o `esquema-…` en su sección (en las respuestas,
  `figuras.json` o `esquemas.json`). Todo ítem de las páginas tiene que estar en el inventario.

```sh
uv run --frozen python -I -X utf8 -m coursetools.auditar_ejemplos capNN   # cuenta por clase y lista lo que falta
uv run --frozen pytest -q tests/coursetools/test_auditar_ejemplos.py
```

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
  La admonición tiene sólo la frase de la errata, igual a la línea de las notas; toda explicación extra va fuera de
  la admonición. Con matemática en línea simple, un script puede comparar las dos copias.
- **Última cifra:** un valor del libro que difiere del recalculado sólo en la última cifra, por redondeo, no es una
  errata: se escribe el valor recalculado y una nota entre paréntesis, «≈ 53.47 W (el libro redondea la última cifra y
  escribe 53.48 W)», igual en los apuntes y en las notas.
- **Ángulos negativos con llaves:** `\angle{-2.84^\circ}`, `\angle{-\theta}`, en apuntes, mazos y ejercicios; KaTeX
  toma `\angle -2.84^\circ` como una resta y separa el signo («∠ − 2.84°»).
- **Cifras de los datos intermedios:** un ejemplo que imprime una matriz (o un ángulo) y después resultados calculados
  con ella la imprime con cifras suficientes para que esos resultados se reproduzcan; para una matriz de admitancia
  de una red, cuatro decimales como mínimo.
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
- **Incisos a), b), c):** cada uno en su propio renglón de lista (`- a) …`); sin el guion, MkDocs los junta en un
  solo párrafo.
- **Gráficas y esquemas propios:** `src/coursetools/figures/capNN.py`, guardados en las dos carpetas de imágenes: las gráficas
  (matplotlib) como `grafica-<tema>.png` y los esquemas de circuitos como `esquema-<tema>.png`. Los esquemas usan
  los símbolos normalizados de schemdraw con el estilo común de `src/coursetools/figures/esquemas.py` (`dibujo`, `corriente`,
  `guardar`; ejemplo en `src/coursetools/figures/cap02.py`), nunca líneas dibujadas a mano. Cada ejemplo con un circuito lleva
  su esquema: la figura del libro si la hay, o uno propio.
  Los ayudantes que sirven a más de un capítulo viven en `esquemas.py` y se importan, no se copian: `secundario`
  (texto gris), `nodo`, `nodo_suelto`, `tierra`, `lazo`, `ohm`, `linea` y `NOTA`; una variante se pide con sus
  parámetros (`nodo(p, '$a$', loc='bot', fontsize=22)`, `functools.partial(secundario, fontsize=20)`). Al mover un
  ayudante se corren todos los scripts antes y después y los PNG tienen que salir idénticos (sha256).
  Todo texto de una gráfica o un esquema propio mide al menos 16 px en el portátil (1366×768) donde un mazo lo
  muestra: una imagen ancha, que la diapositiva achica, pide letra más grande, menos margen en blanco
  (`d.config(margin=…)`, rótulos sin LaTeX de más) o una diapositiva propia. Lo comprueba
  `tests/coursetools/test_letra.py` (detalles en `tools/DIAPOSITIVAS.md`). El script se corre con
  `uv run --frozen --group graficas python -X utf8 -I -m coursetools.figures.capNN slides/img/capNN docs/apuntes/img/capNN`
  (`-X utf8` para que Windows imprima Ω y °; `-I` ignora `PYTHONIOENCODING`).
  Ruff sólo sobre el script propio (`uv run --frozen ruff format src/coursetools/figures/capNN.py` y `ruff check` igual): otros
  agentes pueden estar editando los demás scripts de la carpeta.
- **Normas y datos externos:** un valor que no sale del libro (una norma, un dato típico de la red) se presenta como
  valor de referencia, con su origen, y sin detalles de cláusulas citados de memoria.
- **Datos supuestos:** en un ejemplo propio, los valores inventados (tensión de la barra, impedancia de la línea,
  límites) se rotulan «datos supuestos», en el cuerpo y en las notas del presentador.
- **Terminología del libro:** se usan los términos de la edición en español («análisis de lazo», «superlazo»,
  «PSpice») y, si hay un sinónimo más común, se lo menciona una vez («también llamado análisis de mallas»).
  Corriente continua: «cd» y «ca», como el libro («cd», también llamada corriente continua, una vez).
  Otros términos del libro: «retroalimentación» (no «realimentación», que se menciona una vez como sinónimo).
