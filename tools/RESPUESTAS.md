# Guía para resolver los problemas de un capítulo y publicar sus respuestas

Cuarto paso de cada capítulo, después de apuntes, diapositivas y revisión: se resuelven **todos** los problemas de
fin de capítulo del libro (pares e impares, incluidos los «Problemas de mayor extensión») y se publica la lista de
respuestas. Las respuestas salen de nuestras propias soluciones, nunca del apéndice G del libro. Todo en español.
Recién con el capítulo resuelto se comparan sus respuestas con las del apéndice G (véase la regla abajo).

## Archivos

- `src/course/respuestas/capNN/soluciones_capNN.py`: una función por problema, `problema_2_17()`, que resuelve el
  problema con NumPy/SciPy y devuelve un `dict` con las magnitudes pedidas (nombre → valor, en unidades SI salvo que
  se indique), más las claves `'metodo'` (una línea: cómo se resolvió) y, si corresponde, `'nota'`. El docstring de
  cada función describe el circuito o los datos **con palabras propias** (no el enunciado del libro) y el planteo.
- `tests/course/respuestas/capNN/test_soluciones_capNN.py`: corre todas las funciones y verifica, en cada problema donde
  se pueda, una comprobación independiente del método usado (balance de potencia, LCK/LTK en los nodos, otra forma de
  resolver, una simulación SPICE con el fixture `spice`, que `tests/course/conftest.py` toma de los
  ejercicios resueltos).
- `docs/respuestas/capNN-<tema>.md`: la página de respuestas, **generada** desde el módulo con
  `src/coursetools/generar_respuestas.py` (no se edita a mano): por sección, un bloque por problema,
  `<div class="problema" id="pN-M" markdown>`, con la miniatura de la figura, el número y la respuesta (valores con
  unidades, 4 cifras significativas, fasores en forma polar), el método en una línea con la nota y, si existen los
  archivos sueltos del problema, la caja plegada «Código del problema N.M». El ancla es el `id` del bloque, no un
  encabezado: cientos de `####` llenarían la tabla de contenidos. El estilo del bloque (separador y miniatura
  flotante) está en `docs/assets/stylesheets/respuestas.css`.
- `src/course/respuestas/capNN/problemas/problema_N_M.{py,m,cir}` y
  `tests/course/respuestas/capNN/test_problemas_capNN.py`: los programas sueltos de cada problema (sección
  «Código de cada problema»).
- `src/course/respuestas/capNN/figuras.json` y `docs/respuestas/img/capNN/fig-N-MM.png`: las figuras del libro que usa
  cada problema, recortadas sin el pie por `python -m coursetools.recortar_figuras_problemas capNN` (necesita `book/`, que no se
  versiona). Si el JSON existe, el generador pone debajo del número de cada problema la miniatura de su figura,
  enlazada a la imagen completa. Un problema sin figura propia cuyo enunciado empieza «Resuelva el problema X» o
  «Repita el problema X» (o «el problema anterior») hereda la figura de X. Lo que el recorte automático no resuelve se corrige en
  `src/capNN/figuras_ajustes.json` (formato en el docstring del script), nunca editando el PNG o el JSON generado.
  Cada recorte se mira antes de publicarlo: sin restos del pie, sin rótulos cortados, sin texto del enunciado.
- `src/course/respuestas/capNN/desarrollo/problema_N_M.md`: el desarrollo paso a paso del problema (sección
  «Desarrollo de cada problema»). Si existe, el generador lo incluye en la caja plegada «Desarrollo del problema
  N.M», entre el método y la caja de código; el hook `coursetools.hooks.cajas_diferidas` la carga al abrirla.
- `src/course/respuestas/capNN/esquemas.json` (`{"7.83": ["esquema-problema-7-83"]}`) y
  `docs/respuestas/img/capNN/esquema-problema-N-M.png`: el esquema propio de un problema que describe su circuito
  sólo con palabras. Lo dibuja `src/coursetools/figures/respuestas_capNN.py`, con el estilo de `esquemas.py` y la
  carpeta de salida como argumento (`uv run --frozen --group graficas python -X utf8 -I -m
  coursetools.figures.respuestas_capNN docs/respuestas/img/capNN`); el generador pone su miniatura después de las
  figuras del libro. Va aparte de `figuras.json`, que el recorte reescribe entero y `coursetools.practicar` copia a
  los mazos.
- `src/course/respuestas/capNN/inventario.json`: el veredicto de cada problema (`circuito`, `spice`, `motivo`; null
  mientras no se revisó). Lo comprueba `coursetools.auditar_ejemplos` (sección «Inventario» de `tools/APUNTES.md`).

## Reglas

- **Sin enunciados del libro**: la página cita sólo los números de problema y la sección. El docstring describe el
  circuito con datos y palabras propias, lo justo para que la solución se entienda.
- **No se usa el apéndice G** ni ninguna respuesta impresa del libro para resolver: ni para escribir ni para
  comparar mientras se resuelve. Con el capítulo terminado, sus respuestas se comparan con el apéndice G. Ante una
  diferencia se rehace el planteo desde el enunciado y la figura: si aparece un error propio, se corrige la
  solución (nunca se ajusta para que dé lo impreso); si la lectura del enunciado admite la respuesta del apéndice,
  la función devuelve también ese valor, con su clave y la explicación en la `'nota'`. Los errores del apéndice y
  las respuestas impresas que siguen otra lectura se anotan en `docs/respuestas/erratas-del-apendice-g.md`; las
  notas de las soluciones no citan el apéndice.
- Problemas que no tienen una respuesta numérica (diseño, «explique», «dibuje», elegir componentes): la función
  devuelve una respuesta posible verificada (por ejemplo, un diseño que cumple la especificación, comprobado en el
  test) y la `'nota'` aclara que hay otras respuestas válidas. Las preguntas puramente conceptuales llevan una
  respuesta corta en texto propio.
- Problemas que piden PSpice, MATLAB u otra herramienta: se resuelven con Python y, si es un circuito, ngspice.
- Si el enunciado es ambiguo o la figura es ilegible, se elige la interpretación más razonable y se explica en la
  `'nota'`; si un dato del libro parece erróneo, se resuelve con el dato impreso y se señala.
- Las figuras se leen de las páginas escaneadas (`book/work/capNN/pages/pNNNN.png`; recortes más nítidos con
  `src/coursetools/crop_figure.py`). Antes de resolver, se anotan en el archivo de progreso los nodos y elementos de cada
  circuito, para que otro agente pueda auditarlos.

## Convenciones de las respuestas

- Las claves de `SECCIONES` son el número de sección («2.4»), varias secciones juntas («2.5 y 2.6», que el
  generador titula «Secciones …») o un texto («Mayor extensión»).
- Respuestas que son funciones del tiempo: van como texto con `$…$` (por ejemplo `'i(t) [A]': '$20e^{-5t}$'`), y la
  función numérica se expone en el módulo para que el test la verifique.
- Dinero: nunca con `$`, que KaTeX toma como fórmula; la unidad va en la clave (`'costo [USD]'`, `'[centavos]'`).
- En los textos de `'metodo'` y `'nota'` no usar `*` ni `_` sueltos (la nota se muestra en cursiva).
- **Pico o eficaz**, como el libro: hasta el capítulo 10 y en 11.2–11.3, los fasores son de pico (S = ½VI∗); desde
  11.4 (potencia, trifásicos, transformadores) un fasor sin rótulo es eficaz (S = VI∗). Una función del tiempo
  como A cos ωt da siempre el pico. La `nota` lo dice cuando la elección cambia la respuesta.
- Transitorios con el fixture `spice`: la netlist lleva `.tran <paso> <fin> [uic]` y líneas `.meas tran <nombre> …`
  (`find … at=`, `when`, `max`); el fixture devuelve `{nombre: valor}`. Para una diferencia de tensiones,
  `par('v(a)-v(b)')`, porque `find v(a,b)` falla en esta versión de ngspice.
  Otros límites de esta versión: `at=0` da «out of interval» (medir en un instante apenas posterior), `par()` sólo
  funciona en líneas `.meas` y no dentro de `.control`, y un interruptor con histéresis cambia de estado en un paso
  de tiempo, no en el umbral exacto. `.param` no conoce `pi`: se escribe el número. En `EXP(v1 v2 0 tau …)`, un
  retardo TD1 = 0 se toma como ausente y la exponencial arranca un paso tarde: se escribe TD1 = 1e-12.
  Un script con barras invertidas de LaTeX se escribe con la herramienta de archivos, no con un heredoc de la shell,
  que puede juntar `\\` en `\`.
  Fuentes en delta: llevan una resistencia en serie; con 1 µΩ la corriente que circula dentro de la delta queda en el
  nivel del redondeo, así que para medir corrientes internas de la fuente se usa 1 mΩ (tolerancia 1e-4 a 1e-3).
- Barridos de frecuencia con el fixture `spice`: un `.ac` con líneas `.meas ac <nombre> …` (`find vm(x) at=…`,
  `when vp(x)=0`, `when vdb(x)=…`, `max`, `max_at`) devuelve sólo esas mediciones, como un `.tran`. Un `.ac` de un
  punto sin `.meas` sigue devolviendo todos los vectores complejos.
- El fixture no lee la tabla de `.four`: los coeficientes de Fourier de una salida se miden con
  `.meas tran an integ par('v(x)*cos(n*w0*time)') from=… to=…` sobre el último período. `avg` e `integ` arrastran un
  error de un paso si los bordes de la ventana no son puntos de tiempo: una PWL auxiliar con quiebres en esos bordes
  lo evita. Una fuente de corriente PWL no acepta `r=` (repetición) en esta versión: se usa una fuente G controlada
  por una PWL de tensión.
- El entorno no trae SymPy y no se instala: lo simbólico se hace a mano o con NumPy/SciPy (raíces, residuos,
  `solve_ivp`, `quad`). Toda cadena con LaTeX va con `r''`: un `\f` o `\b` sueltos se vuelven caracteres de control,
  y el generador rechaza la página. Un corchete seguido de paréntesis, `[…](…)`, Markdown lo lee como enlace: se
  separan con `·`.

## Desarrollo de cada problema

Cada problema se desarrolla como los ejemplos del libro en los apuntes (el modelo es el ejemplo 10.3 de los apuntes
del capítulo 10), en `src/course/respuestas/capNN/desarrollo/problema_N_M.md`:

- Markdown sin encabezados (la caja va dentro del bloque del problema): párrafos rotulados en cursiva, en este
  orden, `*Planteo.*` (qué se pide, el circuito con palabras propias, las incógnitas y las convenciones de signo),
  `*Ecuaciones.*` (las leyes aplicadas, con los valores), `*Solución.*` (el álgebra, con los valores intermedios y
  las cifras que hagan falta para reproducir el resultado) y `*Verificación.*` (una comprobación independiente: un
  balance de potencia, otro método, un caso límite). Los pasos pueden tomar otros rótulos cuando el problema lo
  pide (`*Tensión de circuito abierto.*`, `*Corriente de cortocircuito.*`), pero siempre hay tres o más y uno de
  verificación, que es lo que exige `coursetools.auditar_ejemplos`.
- El enunciado no se copia: el planteo lo describe con palabras propias, como el docstring de la función.
- Las fórmulas con `$…$` y `$$…$$`, como en los apuntes (valen sus reglas de KaTeX); los resultados coinciden con los
  de `soluciones_capNN.py` y con las cifras de la página.
- Registro impersonal y descriptivo (viñeta «Registro» de `tools/APUNTES.md`); un problema con errata de enunciado
  la nombra con la misma frase de `docs/respuestas/erratas-de-enunciados.md`.
- Si el problema tiene un circuito, su figura está en el bloque (la del libro, de `figuras.json`, o un esquema
  propio, de `esquemas.json`), y el desarrollo se refiere a sus nodos y elementos con los nombres de la figura.
- Después de escribirlo: `python -m coursetools.generar_respuestas capNN`, `tools/check_markdown.sh
  src/course/respuestas/capNN/desarrollo/*.md` (el control de la página no lee lo que entra por un snippet) y, para
  mirar la caja abierta, `make docs`.

## Código de cada problema

Cada problema tiene sus programas sueltos en `src/course/respuestas/capNN/problemas/`, para copiar y correr por
separado: `problema_N_M.py` y `problema_N_M.m` siempre, y `problema_N_M.cir` si tiene circuito (regla abajo). El
generador los muestra en la caja «Código del problema N.M» con pestañas «SPICE (Interactivo)», «Python» y «Octave»
(snippets `--8<--`; la pestaña SPICE es el simulador del navegador). `soluciones_capNN.py` sigue siendo la fuente de
las respuestas: los archivos sueltos la repiten de otra forma y las pruebas comparan.

- **Python** (`problema_N_M.py`): docstring con el número, la sección y el tema en la primera línea (≤ 119
  caracteres: un tema largo se acorta), el circuito descrito con palabras propias y el planteo. `resolver()`
  devuelve un `dict` con **las mismas claves** que `problema_N_M()` de `soluciones_capNN.py` (unidad entre
  corchetes), sin `'metodo'` ni `'nota'`. `main()` imprime una línea por clave, «nombre = valor unidad», con
  `.6g` (texto tal cual), después de `sys.stdout.reconfigure(encoding='utf-8')` para que Ω y ° salgan bien en
  Windows también con la salida redirigida. Sólo NumPy/SciPy y la biblioteca estándar; el archivo no importa
  `soluciones_capNN.py` ni otro archivo del repositorio: una función auxiliar (paralelo, delta-estrella, nodal) se
  copia en cada archivo que la usa.
- **Octave** (`problema_N_M.m`): `function problema_N_M()`, sin argumentos ni bloques `%!test`, que calcula lo mismo
  e imprime las mismas líneas con `printf('… = %.6g unidad\n', …)` (`%s` para texto). Las funciones auxiliares van
  como subfunciones después del `end`. Sintaxis común a Octave y MATLAB: `size(x, 1)` y no `rows`, `x = x + 1` y no
  `+=`, comillas simples.
- **SPICE** (`problema_N_M.cir`): título, comentarios en ASCII que explican nodos y signos, la netlist, `.op` (o
  `.tran` con `.meas`) y `.end`, sin bloque `.control`. Cada magnitud verificada va en una línea
  `* respuesta: <nombre> = <expresión>`, con el nombre de la clave sin la unidad y una expresión de ngspice en
  unidades SI (`v(a)-v(b)`, `-i(v1)`, `100*abs(v(b)-v(d))/v(b)`); en un `.tran` o un `.ac`, la expresión es el
  nombre de una línea `.meas`, porque `let` no ve los resultados de `.meas`. Varios incisos o variantes del mismo
  circuito van como copias independientes en la misma netlist (sufijos de nodo distintos). Una resistencia de
  entrada se mide con una fuente de prueba de 1 A (la tensión en volts es la resistencia en ohms); un conductor que
  importa, con una fuente de 0 V. Valores derivados con llaves: `{20/(20/9)**2}`.
- **En el navegador**: cada bloque de Python y de Octave tiene «Ejecutar» y «Editar» (`docs/assets/js/run-embed.js`).
  La salida muestra con KaTeX lo que el programa escribe entre signos `$` (las funciones del tiempo), en Python y en
  la consola de Octave; `make ejecutar-check` compara el texto original.
  Python corre con Pyodide 314.0.6 (NumPy y SciPy de Pyodide, apenas más viejos que los locales); Octave, en una
  consola de JupyterLite con Octave 10.3 (`tools/octave-lite/`), que escribe el `.m` en su carpeta temporal y llama
  a la función. Por eso cada archivo se basta solo (no lee ni escribe otros archivos) y no usa nada posterior a
  Octave 10. La salida en el navegador tiene que ser idéntica a la local: un residuo de redondeo que cambia de signo
  o de valor entre plataformas (una suma de potencias que da 1e-13) se redondea antes de imprimirlo
  (`round(sum(P), 9) + 0.0` en Python, `round(sum(P)*1e9)/1e9 + 0` en Octave).
  El Octave del navegador no es el paquete `octave` de emscripten-forge sino ese mismo paquete vuelto a compilar
  con todo LAPACK en `-O1` (`octave-10.3.0-hc286ada_100`, un archivo de la versión `octave-wasm-10.3.0-100` de este
  repositorio, que `src/coursetools/construir_octave_lite.py` baja con suma SHA-256 fija). En el publicado, `rcond` de toda
  matriz compleja de 2×2 o más da basura (~1e-27 o menor, distinta en cada llamada) y cada sistema con fasores
  avisaba «matrix singular to machine precision», aunque la solución era la de la máquina. La causa: flang 20.1.7
  compila mal con `-O2` y `-O3` `DZSUM1` e `IZMAX1` en el paquete `lapack`, las dos ayudas de `ZLACN2`, el
  estimador que usan `ZGECON`, `ZTRCON` y los demás `*CON` complejos cuando N > 1; con todo en `-O1` (o con
  flang 22) da como en la máquina, y arreglar sólo `DZSUM1` no alcanza. Octave enlaza LAPACK estático, así que se
  recompilan los dos, con la receta, las versiones de cada dependencia y el compilador del paquete publicado; no
  se reporta aguas arriba. Con ese paquete la consola deja los avisos de matriz singular encendidos, como la
  máquina. Al subir de versión de Octave o de xeus-octave: probar `rcond([1 1j; 1j 3])` (0.25) con el paquete
  publicado antes de recompilar.
  Se verifica con `make ejecutar-check PAGINAS="respuestas/capNN-<tema>/ apuntes/capNN-<tema>/"`
  (`tools/check_ejecutar.mjs`: corre cada bloque con su botón y compara con la corrida local; Octave tarda unos 4 s
  por bloque).
- **Fasores y respuestas complejas** (capítulos 9 a 19): un complejo se imprime `nombre = a+bj unidad`, con las
  partes en `.6g` (Octave: `'%.6g%+.6gj'`, con `j` como Python); puede seguir una segunda línea con módulo y ángulo
  para el lector (la lectura común toma la primera línea del nombre). Antes de imprimir, una parte menor que 1e-9
  del módulo se pone en 0, para que un residuo de 1e-16 o un −0 (que daría −180°) no cambie entre plataformas. En
  Python `-5j` tiene parte real −0.0: escribir `complex(0, -5)` o `1/(1j*w*C)`; lo mismo `-5i` en Octave. Modelo:
  los archivos del capítulo 9 (subfunción `imprimir_fasor` en Octave).
- **ngspice, detalles que cuestan**: `vp()` y `ph()` dan **radianes** (un ángulo en grados es `180/pi*ph(v(x))`,
  un módulo `mag(v(x))`); `pi` no existe dentro de un valor entre llaves `{…}` (sí en `let`): escribir el número.
  Con un `.ac` de una sola frecuencia, `* respuesta:` puede usar `conj`, `real`, `imag`, `mag` y `ph` (potencia
  compleja: `v(a)*conj(-i(v1))`). Un `.ac lin` necesita un punto de margen después del último armónico: por
  redondeo el último puede quedar fuera del intervalo y no se calcula. `.meas … param=` falla en la segunda pasada
  del fixture: no usarlo. `.meas` imprime 6 cifras, así que una tolerancia SPICE menor que unos 5e-6 no se cumple
  (`REL_SPICE` por problema en la prueba). Un transitorio con un salto de di/dt o dv/dt usa `.options method=gear`
  (el trapecio oscila); un valor en 0⁺ se mide 100 ns después de la conmutación, y un capacitor que tiene que
  arrancar descargado lleva `IC=0` y `uic`. Un amplificador operacional ideal es una fuente E de ganancia 1e6 (o
  mayor si la tolerancia lo pide); un transformador ideal, la subcircuito E + fuente de 0 V + F. Una malla de
  fuente y bobinas lleva 1 nΩ en serie; un nodo sin camino de continua, 1 TΩ a tierra; cada fuente de una delta,
  1 µΩ en serie (1 mΩ si se mide la corriente que circula dentro de la delta).
- **Varios armónicos o frecuencias**: una copia del circuito por frecuencia en un solo `.ac` (con L y C escalados
  si las fuentes tienen frecuencias distintas), en lugar de `.tran` con `.four`: los fasores salen exactos.
- **Linealidad y sustitución**: una fuente desconocida se pone en 1 y una fuente aparte `Vref` lleva el valor dado
  (la respuesta es `v(r)/medida`); una impedancia desconocida se reemplaza por una fuente de corriente igual a su
  corriente.
- **Unidades de las claves**: la conversión a SI (`factor_si` en `tests/course/conftest.py`) conoce las
  unidades SI con prefijo, `var`, `1/s`, `Np/s`, `A/s`, `V/s`, `dB`, `dB/década` y `ppm`; una unidad nueva se agrega
  allí. Una clave sin unidad no termina en `]`, y `main()` separa la unidad con
  `nombre, _, unidad = clave.partition(' [')` y `unidad = unidad.removesuffix(']')`. Dos claves de igual nombre y
  distinta unidad se leen bien en Python y Octave (la lectura prefiere la línea que termina en la unidad de la
  clave), pero no en SPICE, que tiene un valor por nombre.
- **Octave, `integral`**: `AbsTol` 1e-14 hace que `quadcc` avise «Error tolerance not met» donde el valor exacto es
  0, y el aviso cambia la salida en el navegador: usar `AbsTol` 1e-12 o mayor.
- **Qué problemas llevan `.cir`**: los que tienen un circuito con valores y cuya simulación ayuda a calcular al
  menos una de las magnitudes pedidas; una netlist que sólo repite una cuenta de una línea no se agrega. Un problema
  inverso o de diseño puede llevar una comprobación directa: el circuito con los valores hallados, que reproduce una
  respuesta (10.94: f0 del oscilador elegido; los trece inversos de 12.31 a 12.82: la impedancia hallada da la
  corriente o la tensión pedida, y por linealidad una fuente aparte lleva el dato de la carga, como en 12.36). No
  llevan: los de conteo de topología, la LCK o la LTK sobre elementos genéricos, las transformaciones
  (estrella-delta), los de potencia o costo sin un circuito, y un elemento solo con su tensión o su corriente dada
  (9.28, 9.29, 12.75; en los apuntes, los ejemplos 6.2, 6.3, 6.8, 6.9, sus problemas de práctica y el ejemplo 11.2:
  ley de Ohm, V = I/(jωC), i = C dv/dt), que conservan su esquema.
  Una respuesta de un circuito que es una función del tiempo en texto («$17.89\cos(3t - 18.43^\circ)$») sí
  lleva `.cir`: la netlist da su fasor (valor pico, referencia coseno), y la prueba lo compara con el de la
  `Senoide` de la que sale el texto (`SENOIDES` y `esperado_spice` en `test_problemas_cap09.py` para 9.38 y
  9.40, y en `test_problemas_cap10.py` para 10.88). Una suma de senoides de varias pulsaciones (10.40, 10.41, 10.44
  a 10.48) se comprueba término a término: `SUMAS` en `test_problemas_cap10.py` da la clave y la `Suma`, y el `.cir`
  nombra «io(t) w0» (la constante) e «io(t) w4» (el fasor de pulsación 4). Una respuesta que es una lista de varios
  valores (la respuesta en varias frecuencias: 14.86, 14.89, 14.95) se comprueba elemento a elemento: `ELEMENTOS` en
  `test_problemas_cap14.py` da el nombre de cada uno, y el `.cir` lleva una línea `* respuesta:` por nombre
  («I en 1 Hz» … «I en 10 kHz»).
- **Pruebas** (`test_problemas_capNN.py`): para cada problema, `cajas.python` compara `resolver()` con
  `problema_N_M()` (rel 1e-9, texto exacto) y también la salida de `main()` releída (rel 1e-5); `cajas.octave` lee la
  salida del `.m` (rel 1e-5) y `cajas.spice` evalúa las líneas `* respuesta:` (rel 1e-6, convirtiendo la clave a SI
  por su unidad: `[mA]`, `[kΩ]`). Una prueba aparte exige `.py` y `.m` para cada número de `PROBLEMAS` y ningún
  archivo sobrante. Los `.m` de una carpeta corren en **un solo proceso de Octave** (`lote_octave` en
  `tests/course/conftest.py`): Octave tarda casi 1 s en arrancar, y un error nombra el archivo.
- **Varios agentes a la vez**: el fixture `spice` escribe cada netlist en un archivo temporal propio y el lote de
  Octave corre en una carpeta temporal propia, así que dos `pytest` de capítulos distintos pueden correr juntos.
  Los nombres de los archivos de prueba tienen que ser únicos en todo el repositorio (pytest importa en modo
  `prepend`): `test_problemas_capNN.py`, no `test_problemas.py`. Los de los módulos de `src/course/` también:
  `tests/course/conftest.py` pone cada carpeta de capítulo en el `sys.path`, y las pruebas los importan por nombre.
- **Ruff**: E741 prohíbe una variable `I` (usar `I_malla`, `I_total`); N803 prohíbe argumentos en mayúscula (una
  función auxiliar recibe `r1`, no `R1`); las mayúsculas locales (`R1 = …`) están permitidas en `src/course/` y `tests/course/`.
  Matrices alineadas a mano entre `# fmt: off` y `# fmt: on`.
- **Escribirlos en serie**: para muchos problemas conviene un script de trabajo (fuera del repositorio) que tome,
  por problema, el docstring, el cuerpo de `resolver()`, las líneas de Octave, las salidas y la netlist, y escriba
  los tres archivos con el mismo `main()` y la misma forma; después `ruff check --fix` y `ruff format` sobre
  `problemas/`. Los valores salen siempre del planteo, nunca copiados de la salida de `soluciones_capNN.py`.

## Verificación

```sh
uv run --frozen pytest -q tests/course/respuestas/capNN
uv run --frozen python -I -X utf8 -m coursetools.recortar_figuras_problemas capNN   # figuras de los problemas
uv run --frozen python -I -m coursetools.generar_respuestas capNN     # regenera docs/respuestas/capNN-<tema>.md
tools/check_markdown.sh docs/respuestas/capNN-<tema>.md
uv run --frozen ruff format src/course/respuestas/capNN tests/course/respuestas/capNN
uv run --frozen ruff check src/course/respuestas/capNN tests/course/respuestas/capNN
```

- No correr `make format` ni `make lint` mientras otros agentes escriben: recorren todo el repositorio y
  `ruff check --fix` puede cambiar archivos ajenos. Se formatea y verifica sólo la carpeta propia.

- Ningún problema del capítulo queda sin función (el test compara la lista de funciones con la numeración del libro,
  anotada en el módulo como `PROBLEMAS = range(1, 94)` o la que corresponda).
- Ningún archivo nombra una IA, un modelo, su fabricante ni un asistente.
