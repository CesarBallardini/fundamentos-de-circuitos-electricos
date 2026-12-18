# Guía para revisar un capítulo: apuntes, diapositivas y notas del presentador

La revisión es el último paso de cada capítulo, después de los apuntes (`docs/apuntes/capNN-<tema>.md`, guía
`tools/APUNTES.md`) y las diapositivas (`slides/capNN-<tema>.qmd`, guía `tools/DIAPOSITIVAS.md`). Quien revisa no
escribió ninguno de los dos: lee todo con ojos nuevos, contra el libro, y corrige.

## Qué se busca

1. **Errores**: fórmulas, signos, unidades, valores numéricos, ángulos de fasores, sentidos de corriente y
   polaridades que no coinciden con el libro o con la física. Se verifica contra las páginas escaneadas
   (`book/work/capNN/pages/pNNNN.png`) y el PDF (`book/work/sadiku-unicode.pdf`), y se recalcula cada ejemplo en
   Python. Un error del libro (fe de erratas) se corrige en el material y se señala con una nota.
2. **Huecos**: secciones del libro o conceptos importantes que faltan en los apuntes o en las diapositivas, ejemplos
   sin verificación, diapositivas sin notas, fórmulas que se usan sin haberse presentado.
3. **Inconsistencias** entre apuntes, diapositivas y notas: notación distinta, valores distintos de un mismo
   ejemplo, una definición dicha de dos maneras, un orden de temas que no coincide.
4. **Referencias**: números de sección, ecuación, figura, ejemplo y problema del libro correctos.
5. **Figuras**: cada recorte muestra la figura correcta, completa (sin rótulos cortados), sin el pie «Figura x.y»,
   y coincide con lo que dice el texto que la acompaña.
6. **Originalidad**: ninguna oración copiada o apenas reescrita del libro; citas sólo cortas, entre « », con página,
   y como máximo una o dos por sección. Se reescribe todo lo que se parezca al texto del libro.
7. **Forma**: lo que piden las guías (viñetas cortas, notas de 60 a 200 palabras, una oración por línea, referencias).

## Cómo se trabaja

- Primero se lee el capítulo en el libro (las páginas escaneadas) y se arma la lista de secciones, ecuaciones clave,
  figuras y ejemplos; luego se recorren los apuntes, después las diapositivas con sus notas, y se anotan los hallazgos
  en el archivo de progreso antes de corregir.
- Se corrige en los dos archivos para que queden consistentes. Las correcciones se hacen en el lugar, sin reescribir
  lo que está bien.
- Al terminar se vuelven a pasar todas las verificaciones de las dos guías:
  `tools/check_markdown.sh` sobre ambos archivos, el render del mazo y `check_slides.mjs` en los tres tamaños, en la
  carpeta de borrador propia (ver `tools/DIAPOSITIVAS.md`, Verificación).
- El informe final lista los hallazgos por categoría (los corregidos y los que quedan abiertos, con el motivo).

## Ayudas

- El entorno no trae SymPy (y no se instala): los recálculos van con NumPy/SciPy.
- Una fórmula impresa con varios desvíos es una sola errata: se cita la expresión completa, no se reparte en varias.
- Al citar resultados de `.four` de ngspice se nombra la rejilla (`fourgridsize`): con la de 200 puntos por omisión
  las fases se atrasan unos 0.9°·n y cambian las últimas cifras.
- En SPICE, `I n+ n-` hace circular la corriente por dentro de la fuente de `n+` a `n-`, es decir, la entrega en
  `n-`; una fuente invertida da los signos al revés (pasó en el problema de práctica 17.13 del libro).
- `site/` es la salida de `make docs`: no se borra; si hace falta, se reconstruye con `make docs`.
- Los tiempos de una ventana deslizante dicen en qué instante «termina» (inicio + T o la última muestra): difieren en
  un intervalo de muestreo, y el script de la gráfica puede usar el otro.
- Todo valor citado se reproduce desde los datos publicados, redondeados como se publican (7621 V, no 7621.024 V
  del script). En una cadena de resultados intermedios, cada paso se recalcula desde los valores impresos del paso
  anterior: las matrices de admitancia con tres decimales y los ángulos de cantidades casi iguales con dos fallan.
  Una tabla que imprime un intermedio (una caída, un cociente) y un resultado calculado con él necesita cifras
  suficientes en el intermedio, no sólo en los datos de cada fila. Un ángulo que pasa a forma rectangular (Q, una
  parte imaginaria) lleva tres decimales: 16.699°, no 16.70°.
- Una tabla de conversiones o de fórmulas del libro se comprueba fila por fila con un script contra el recorte de la
  página antes de escribir que «no tiene erratas».
- Una respuesta del libro con un ángulo corrido 180° (o una parte real negativa en una red pasiva) se comprueba en
  ngspice: el libro suele haber corrido la simulación con la fuente invertida.
- Los datos compartidos entre capítulos dicen con cuántas cifras se publican y si los resultados salen de los valores
  sin redondear o de los impresos, con una línea cuando difieren.
- La red de tres barras del capítulo 10 se reutiliza en los capítulos 11, 14 y 19 y en los apéndices A y B: si cambian
  sus valores o su precisión en un lugar, se revisan todos juntos.
- Mirar los enunciados de los problemas en busca de datos imposibles (una transformada que crece sin límite, un
  sistema sin solución): el .txt no los marca.
- Si un valor de SPICE citado no se reproduce, variar la última cifra de cada elemento en ngspice: así aparece el
  valor con que se corrió de verdad.

- Si dos valores citados difieren sólo en la última cifra, buscar primero un valor de elemento redondeado o mal
  copiado en el netlist.
- Ante una errata en un producto, como (0.7071)·10.791, comprobar primero si el producto está bien: puede estar mal
  sólo el ángulo.

- Una errata por admonición, para que cada una corresponda a una línea de las notas; un script corto que compare las
  frases de las dos copias confirma que dicen lo mismo.
- Los .txt corren los números de ecuación de renglón y pierden símbolos («√2» sale «12»): antes de declarar errada
  una referencia a una ecuación, mirar la imagen de la página.
- Cuando «Para practicar» atribuye una propiedad a un problema (polos en el semiplano derecho, por ejemplo),
  calcularla en todos los incisos, no sólo en el señalado.
- Un error numérico citado («diferencia menor que 10⁻⁹ A») nombra el método, el paso o la tolerancia con que se midió.

- En las páginas de dos columnas, el .txt puede poner un encabezado de sección antes de problemas que en la página
  están en la otra columna: los límites de sección de «Para practicar» se confirman en la imagen.

- Un resultado de PSpice del libro que no se reproduce: probar capacitores en cortocircuito o abiertos (un sufijo de
  unidad mal escrito los vuelve enormes o despreciables), combinado con cambios de puntos o de sentidos.
- En ngspice los nombres de vectores de `let` tampoco distinguen mayúsculas: `ia` e `iA` son el mismo.

- Con tres fasores en una respuesta trifásica, verificar los tres contra la rotación de 120°, no sólo el señalado: un
  error de signo suele venir acompañado de otro.
- El «porque» de una errata tiene que distinguir los dos valores a la precisión impresa; si el valor del libro sale con
  ambos, buscar otra razón.
- En potencias calculadas con ngspice, decir qué corriente se conjuga: ngspice mide la corriente de una fuente entrando
  por su borne +.
- Una errata que se agrega a los apuntes se escribe en la misma edición en las notas de la diapositiva, con las mismas
  palabras.
- Pasada rápida de originalidad: buscar secuencias de 7 palabras compartidas con los .txt de las páginas del libro.

- Cuando un resultado es la diferencia de números grandes (Q en una línea entre dos barras), comprobar que el dato
  redondeado que se publica reproduzca el resultado; si no, publicar más cifras y decir por qué.
- El último número de problema de cada sección se verifica en las páginas, no se supone el rango.

- Un listado de SPICE que imprime un nodo que nadie pidió (VM(3)) puede ser un nodo interno de una rama R–L: calcularlo
  antes de declarar errado el listado; a veces el error está en la lectura del texto.
- Un error de simulación citado («el transitorio coincide a 9e-6 V») depende del paso: volver a correrlo con el mismo
  paso y citar el valor medido.
- Cuando el material compara resultados con un límite de referencia, verificar todos los casos contra el límite, no
  sólo el destacado.
- En ngspice por lotes, `j(x)` multiplica por la unidad imaginaria: el conjugado se escribe `real(x) - j(imag(x))`.

- Los picos que imprime un script de gráficas se calculan exactos (forma cerrada o bisección), no como la mayor
  muestra de la grilla de dibujo.
- «La frecuencia» de una respuesta subamortiguada: verificar si se habla de ω0 o de ωd; con ζ cerca de 0.7 difieren
  mucho.
- Un término raro de la traducción (por ejemplo «circuito derivado» por «cortocircuito») se decide mirando la figura
  del circuito equivalente del propio libro antes de declararlo errata.

- Antes de declarar errata un listado de PSpice que no coincide con la figura, armar el circuito en otras
  disposiciones que cumplan la misma condición (por ejemplo, un puente equilibrado con las ramas intercambiadas):
  el libro a veces simula una variante equivalente de la figura.

- **Erratas por omisión:** el texto extraído del PDF no delata un símbolo que falta o está cambiado (v_s por v_x, un
  subíndice perdido). En las ecuaciones de los ejemplos, mirar la imagen de la página a 300–400 ppp
  (`python -m coursetools.crop_figure … salida.png 400`) y rehacer el paso: si la ecuación impresa no lleva a la siguiente, hay una errata.
- **ngspice:** la imagen `fundamentos/ngspice-cli` ya corre `ngspice -b` y espera la carpeta montada en `/w`:
  `MSYS_NO_PATHCONV=1 docker run --rm -v "$(cygpath -m <carpeta>):/w" fundamentos/ngspice-cli archivo.cir`.
- **Resultados citados:** todo número que el material atribuye a ngspice o a Python se vuelve a calcular, aunque el
  material no muestre la netlist o el script; los de la revisión quedan en la carpeta de borrador.
- **Saturación:** cuando el material dice que ningún amplificador se satura, comprobar que la lista sólo tenga
  tensiones de salida reales de los amplificadores, no magnitudes intermedias del cálculo.
- **Signos en los ejemplos:** antes de anotar una errata de signo, mirar en la figura el sentido de las flechas de las
  corrientes de lazo y las polaridades marcadas: un lazo antihorario explica muchos signos que parecen errados.
- **Mediciones con ngspice:** en esta versión `.meas … find v(x,y)` falla; usar `par('v(x)-v(y)')`.
