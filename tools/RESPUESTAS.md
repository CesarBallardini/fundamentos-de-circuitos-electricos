# Guía para resolver los problemas de un capítulo y publicar sus respuestas

Cuarto paso de cada capítulo, después de apuntes, diapositivas y revisión: se resuelven **todos** los problemas de
fin de capítulo del libro (pares e impares, incluidos los «Problemas de mayor extensión») y se publica la lista de
respuestas. Las respuestas salen de nuestras propias soluciones, nunca del apéndice G del libro. Todo en español.
Recién con el capítulo resuelto se comparan sus respuestas con las del apéndice G (véase la regla abajo).

## Archivos

- `docs/respuestas/src/capNN/soluciones_capNN.py`: una función por problema, `problema_2_17()`, que resuelve el
  problema con NumPy/SciPy y devuelve un `dict` con las magnitudes pedidas (nombre → valor, en unidades SI salvo que
  se indique), más las claves `'metodo'` (una línea: cómo se resolvió) y, si corresponde, `'nota'`. El docstring de
  cada función describe el circuito o los datos **con palabras propias** (no el enunciado del libro) y el planteo.
- `docs/respuestas/src/capNN/test_soluciones_capNN.py`: corre todas las funciones y verifica, en cada problema donde
  se pueda, una comprobación independiente del método usado (balance de potencia, LCK/LTK en los nodos, otra forma de
  resolver, una simulación SPICE con el fixture `spice`, que `docs/respuestas/src/conftest.py` toma de los
  ejercicios resueltos).
- `docs/respuestas/capNN-<tema>.md`: la página de respuestas, **generada** desde el módulo con
  `tools/generar_respuestas.py` (no se edita a mano): una tabla por sección con el número de problema, la respuesta
  (valores con unidades, 4 cifras significativas, fasores en forma polar) y el método en una línea.
- `docs/respuestas/src/capNN/figuras.json` y `docs/respuestas/img/capNN/fig-N-MM.png`: las figuras del libro que usa
  cada problema, recortadas sin el pie por `tools/recortar_figuras_problemas.py capNN` (necesita `book/`, que no se
  versiona). Si el JSON existe, el generador pone debajo del número de cada problema la miniatura de su figura,
  enlazada a la imagen completa. Un problema sin figura propia cuyo enunciado empieza «Resuelva el problema X» o
  «Repita el problema X» (o «el problema anterior») hereda la figura de X. Lo que el recorte automático no resuelve se corrige en
  `src/capNN/figuras_ajustes.json` (formato en el docstring del script), nunca editando el PNG o el JSON generado.
  Cada recorte se mira antes de publicarlo: sin restos del pie, sin rótulos cortados, sin texto del enunciado.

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
  `tools/crop_figure.py`). Antes de resolver, se anotan en el archivo de progreso los nodos y elementos de cada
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

## Verificación

```sh
uv run --frozen pytest -q docs/respuestas/src/capNN
uv run --frozen python -I -X utf8 tools/recortar_figuras_problemas.py capNN   # figuras de los problemas
uv run --frozen python -I tools/generar_respuestas.py capNN     # regenera docs/respuestas/capNN-<tema>.md
tools/check_markdown.sh docs/respuestas/capNN-<tema>.md
uv run --frozen ruff format docs/respuestas/src/capNN
uv run --frozen ruff check docs/respuestas/src/capNN
```

- No correr `make format` ni `make lint` mientras otros agentes escriben: recorren todo el repositorio y
  `ruff check --fix` puede cambiar archivos ajenos. Se formatea y verifica sólo la carpeta propia.

- Ningún problema del capítulo queda sin función (el test compara la lista de funciones con la numeración del libro,
  anotada en el módulo como `PROBLEMAS = range(1, 94)` o la que corresponda).
- Ningún archivo nombra una IA, un modelo, su fabricante ni un asistente.
