# Respuestas del capítulo 10: Análisis senoidal en estado estable

Respuestas de todos los problemas de fin de capítulo, calculadas con las soluciones de
`src/course/respuestas/cap10/soluciones_cap10.py` y verificadas por sus pruebas.
No provienen del apéndice de respuestas del libro.
Las magnitudes van en unidades del SI y los fasores en forma polar (módulo∠ángulo).
La caja «Código del problema» de cada problema trae su planteo en ngspice (si tiene un circuito), Python
y Octave: tres programas sueltos, que se pueden copiar y correr por separado, y que las pruebas comparan
con estas respuestas.
Los problemas desarrollados tienen además la caja «Desarrollo del problema», con el planteo, las
ecuaciones, la solución y su verificación.

## Sección 10.2

<div class="problema" id="p10-1" markdown>

[![Figura 10.50 del libro](img/cap10/fig-10-50.png){ align=right width="160" loading="lazy" }](img/cap10/fig-10-50.png)

**10.1** — I = 1.97∠5.65° A; i(t) = $1.97\cos(10t + 5.653^\circ)$ A

Nodo b: (2 − Vb)/1 = Vb(j10 + 1/j10 + 1); i = (2 − Vb)/1.

??? note "Desarrollo del problema 10.1"

    --8<-- "src/course/respuestas/cap10/desarrollo/problema_10_1.md"

??? example "Código del problema 10.1"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap10/problemas/problema_10_1.cir"
        ```

    === "Python"

        ```python title="problema_10_1.py"
        --8<-- "src/course/respuestas/cap10/problemas/problema_10_1.py"
        ```

    === "Octave"

        ```matlab title="problema_10_1.m"
        --8<-- "src/course/respuestas/cap10/problemas/problema_10_1.m"
        ```

</div>

<div class="problema" id="p10-2" markdown>

[![Figura 10.51 del libro](img/cap10/fig-10-51.png){ align=right width="160" loading="lazy" }](img/cap10/fig-10-51.png)

**10.2** — Vo = 3.98∠5.71° V

Nodo o: (4 − Vo)/2 = Vo/(−j5) + Vo/(j4).

??? note "Desarrollo del problema 10.2"

    --8<-- "src/course/respuestas/cap10/desarrollo/problema_10_2.md"

??? example "Código del problema 10.2"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap10/problemas/problema_10_2.cir"
        ```

    === "Python"

        ```python title="problema_10_2.py"
        --8<-- "src/course/respuestas/cap10/problemas/problema_10_2.py"
        ```

    === "Octave"

        ```matlab title="problema_10_2.m"
        --8<-- "src/course/respuestas/cap10/problemas/problema_10_2.m"
        ```

</div>

<div class="problema" id="p10-3" markdown>

[![Figura 10.52 del libro](img/cap10/fig-10-52.png){ align=right width="160" loading="lazy" }](img/cap10/fig-10-52.png)

**10.3** — Vo = 3.836∠−35.02° V; vo(t) = $3.836\cos(4t - 35.02^\circ)$ V

Fasores 16∠−90° V y 2∠0° A, −j3 Ω y j8 Ω; nodo A: (Vs − Vo)/(4 − j3) + 2 = Vo/1 + Vo/(6 + j8).

??? note "Desarrollo del problema 10.3"

    --8<-- "src/course/respuestas/cap10/desarrollo/problema_10_3.md"

??? example "Código del problema 10.3"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap10/problemas/problema_10_3.cir"
        ```

    === "Python"

        ```python title="problema_10_3.py"
        --8<-- "src/course/respuestas/cap10/problemas/problema_10_3.py"
        ```

    === "Octave"

        ```matlab title="problema_10_3.m"
        --8<-- "src/course/respuestas/cap10/problemas/problema_10_3.m"
        ```

</div>

<div class="problema" id="p10-4" markdown>

[![Figura 10.53 del libro](img/cap10/fig-10-53.png){ align=right width="160" loading="lazy" }](img/cap10/fig-10-53.png)

**10.4** — I1 = 0 A; i1(t) = 0 A

j500 Ω y −j500 Ω; nodo A: (50 − VA)/2000 = VA/j500 + (VA − 30I1)/(−j500), con I1 = (50 − VA)/2000. *Nota: La solución VA = 50 V, I1 = 0 cumple la ecuación: con I1 = 0 la fuente controlada es un corto y 0.5 H en paralelo con 2 µF resuenan a 10³ rad/s (impedancia infinita), así que no circula corriente por los 2 kΩ. Es la respuesta del circuito tal como está impreso.*

??? note "Desarrollo del problema 10.4"

    --8<-- "src/course/respuestas/cap10/desarrollo/problema_10_4.md"

??? example "Código del problema 10.4"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap10/problemas/problema_10_4.cir"
        ```

    === "Python"

        ```python title="problema_10_4.py"
        --8<-- "src/course/respuestas/cap10/problemas/problema_10_4.py"
        ```

    === "Octave"

        ```matlab title="problema_10_4.m"
        --8<-- "src/course/respuestas/cap10/problemas/problema_10_4.m"
        ```

</div>

<div class="problema" id="p10-5" markdown>

[![Figura 10.54 del libro](img/cap10/fig-10-54.png){ align=right width="160" loading="lazy" }](img/cap10/fig-10-54.png)

**10.5** — Io = 12.4∠4.06° mA; io(t) = $12.4\cos(4000t + 4.062^\circ)$ mA

j1000 Ω y −j125 Ω; nodo A con Io = (25 − VA)/2000 y la fuente controlada VB = 10Io.

??? note "Desarrollo del problema 10.5"

    --8<-- "src/course/respuestas/cap10/desarrollo/problema_10_5.md"

??? example "Código del problema 10.5"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap10/problemas/problema_10_5.cir"
        ```

    === "Python"

        ```python title="problema_10_5.py"
        --8<-- "src/course/respuestas/cap10/problemas/problema_10_5.py"
        ```

    === "Octave"

        ```matlab title="problema_10_5.m"
        --8<-- "src/course/respuestas/cap10/problemas/problema_10_5.m"
        ```

</div>

<div class="problema" id="p10-6" markdown>

[![Figura 10.55 del libro](img/cap10/fig-10-55.png){ align=right width="160" loading="lazy" }](img/cap10/fig-10-55.png)

**10.6** — Vx = 29.1∠−165.96° V

VB = Vx(20 + j10)/20; nodo B: (4Vx − VB)/20 + 3 = Vx/20.

??? note "Desarrollo del problema 10.6"

    --8<-- "src/course/respuestas/cap10/desarrollo/problema_10_6.md"

??? example "Código del problema 10.6"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap10/problemas/problema_10_6.cir"
        ```

    === "Python"

        ```python title="problema_10_6.py"
        --8<-- "src/course/respuestas/cap10/problemas/problema_10_6.py"
        ```

    === "Octave"

        ```matlab title="problema_10_6.m"
        --8<-- "src/course/respuestas/cap10/problemas/problema_10_6.m"
        ```

</div>

<div class="problema" id="p10-7" markdown>

[![Figura 10.56 del libro](img/cap10/fig-10-56.png){ align=right width="160" loading="lazy" }](img/cap10/fig-10-56.png)

**10.7** — V = 124.1∠−153.96° V

Nodo V: (120∠−15° − V)/(40 + j20) = 6∠30° + V/(−j30) + V/50.

??? note "Desarrollo del problema 10.7"

    --8<-- "src/course/respuestas/cap10/desarrollo/problema_10_7.md"

??? example "Código del problema 10.7"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap10/problemas/problema_10_7.cir"
        ```

    === "Python"

        ```python title="problema_10_7.py"
        --8<-- "src/course/respuestas/cap10/problemas/problema_10_7.py"
        ```

    === "Octave"

        ```matlab title="problema_10_7.m"
        --8<-- "src/course/respuestas/cap10/problemas/problema_10_7.m"
        ```

</div>

<div class="problema" id="p10-8" markdown>

[![Figura 10.57 del libro](img/cap10/fig-10-57.png){ align=right width="160" loading="lazy" }](img/cap10/fig-10-57.png)

**10.8** — Io = 7.276∠−52.17° A; io(t) = $7.276\cos(200t - 52.17^\circ)$ A

Nodos A y B con −j100 Ω y j20 Ω; la fuente 0.1vo sale de B y entra en A; io = (VA − VB)/40.

??? note "Desarrollo del problema 10.8"

    --8<-- "src/course/respuestas/cap10/desarrollo/problema_10_8.md"

??? example "Código del problema 10.8"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap10/problemas/problema_10_8.cir"
        ```

    === "Python"

        ```python title="problema_10_8.py"
        --8<-- "src/course/respuestas/cap10/problemas/problema_10_8.py"
        ```

    === "Octave"

        ```matlab title="problema_10_8.m"
        --8<-- "src/course/respuestas/cap10/problemas/problema_10_8.m"
        ```

</div>

<div class="problema" id="p10-9" markdown>

[![Figura 10.58 del libro](img/cap10/fig-10-58.png){ align=right width="160" loading="lazy" }](img/cap10/fig-10-58.png)

**10.9** — Vo = 6.154∠70.25° V; vo(t) = $6.154\cos(1000t + 70.25^\circ)$ V

Nodos A y B con −j20 Ω y j10 Ω, e io = VA/20; vo = VB·30/(30 + j10).

??? note "Desarrollo del problema 10.9"

    --8<-- "src/course/respuestas/cap10/desarrollo/problema_10_9.md"

??? example "Código del problema 10.9"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap10/problemas/problema_10_9.cir"
        ```

    === "Python"

        ```python title="problema_10_9.py"
        --8<-- "src/course/respuestas/cap10/problemas/problema_10_9.py"
        ```

    === "Octave"

        ```matlab title="problema_10_9.m"
        --8<-- "src/course/respuestas/cap10/problemas/problema_10_9.m"
        ```

</div>

<div class="problema" id="p10-10" markdown>

[![Figura 10.59 del libro](img/cap10/fig-10-59.png){ align=right width="160" loading="lazy" }](img/cap10/fig-10-59.png)

**10.10** — Vo = 8951∠3.43° V; vo(t) = $8951\cos(2000t + 3.431^\circ)$ V

Fuente 36∠−90° A, j100 Ω y −j250 Ω; nodos A y B con la fuente 0.1VA saliendo de B. *Nota: El valor grande de vo se debe a la fuente controlada: 0.1 S por 4 kΩ da una ganancia de 400.*

??? note "Desarrollo del problema 10.10"

    --8<-- "src/course/respuestas/cap10/desarrollo/problema_10_10.md"

??? example "Código del problema 10.10"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap10/problemas/problema_10_10.cir"
        ```

    === "Python"

        ```python title="problema_10_10.py"
        --8<-- "src/course/respuestas/cap10/problemas/problema_10_10.py"
        ```

    === "Octave"

        ```matlab title="problema_10_10.m"
        --8<-- "src/course/respuestas/cap10/problemas/problema_10_10.m"
        ```

</div>

<div class="problema" id="p10-11" markdown>

[![Figura 10.60 del libro](img/cap10/fig-10-60.png){ align=right width="160" loading="lazy" }](img/cap10/fig-10-60.png)

**10.11** — Io = 0.2691∠−47.73° A

Nodos B y C con Io = (4 − VC)/(−j5): (4 − VB)/2 + 2Io = (VB − VC)/2, e Io + (VB − VC)/2 = VC/j8.

??? note "Desarrollo del problema 10.11"

    --8<-- "src/course/respuestas/cap10/desarrollo/problema_10_11.md"

??? example "Código del problema 10.11"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap10/problemas/problema_10_11.cir"
        ```

    === "Python"

        ```python title="problema_10_11.py"
        --8<-- "src/course/respuestas/cap10/problemas/problema_10_11.py"
        ```

    === "Octave"

        ```matlab title="problema_10_11.m"
        --8<-- "src/course/respuestas/cap10/problemas/problema_10_11.m"
        ```

</div>

<div class="problema" id="p10-12" markdown>

[![Figura 10.61 del libro](img/cap10/fig-10-61.png){ align=right width="160" loading="lazy" }](img/cap10/fig-10-61.png)

**10.12** — Io = 35.78∠153.43° A; io(t) = $35.78\cos(1000t + 153.4^\circ)$ A

Fuente 20∠−90° A, −j20 Ω y j10 Ω; nodos A y B con io = VB/j10.

??? note "Desarrollo del problema 10.12"

    --8<-- "src/course/respuestas/cap10/desarrollo/problema_10_12.md"

??? example "Código del problema 10.12"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap10/problemas/problema_10_12.cir"
        ```

    === "Python"

        ```python title="problema_10_12.py"
        --8<-- "src/course/respuestas/cap10/problemas/problema_10_12.py"
        ```

    === "Octave"

        ```matlab title="problema_10_12.m"
        --8<-- "src/course/respuestas/cap10/problemas/problema_10_12.m"
        ```

</div>

<div class="problema" id="p10-13" markdown>

[![Figura 10.62 del libro](img/cap10/fig-10-62.png){ align=right width="160" loading="lazy" }](img/cap10/fig-10-62.png)

**10.13** — Vx = 29.36∠62.88° V

Análisis nodal en B y C.

??? note "Desarrollo del problema 10.13"

    --8<-- "src/course/respuestas/cap10/desarrollo/problema_10_13.md"

??? example "Código del problema 10.13"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap10/problemas/problema_10_13.cir"
        ```

    === "Python"

        ```python title="problema_10_13.py"
        --8<-- "src/course/respuestas/cap10/problemas/problema_10_13.py"
        ```

    === "Octave"

        ```matlab title="problema_10_13.m"
        --8<-- "src/course/respuestas/cap10/problemas/problema_10_13.m"
        ```

</div>

<div class="problema" id="p10-14" markdown>

[![Figura 10.63 del libro](img/cap10/fig-10-63.png){ align=right width="160" loading="lazy" }](img/cap10/fig-10-63.png)

**10.14** — V1 = 28.93∠135.38° V; V2 = 49.17∠124.07° V

Matriz de admitancias 2×2: nodo 1 con −20∠30° A y nodo 2 con +20∠30° A.

??? note "Desarrollo del problema 10.14"

    --8<-- "src/course/respuestas/cap10/desarrollo/problema_10_14.md"

??? example "Código del problema 10.14"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap10/problemas/problema_10_14.cir"
        ```

    === "Python"

        ```python title="problema_10_14.py"
        --8<-- "src/course/respuestas/cap10/problemas/problema_10_14.py"
        ```

    === "Octave"

        ```matlab title="problema_10_14.m"
        --8<-- "src/course/respuestas/cap10/problemas/problema_10_14.m"
        ```

</div>

<div class="problema" id="p10-15" markdown>

[![Figura 10.64 del libro](img/cap10/fig-10-64.png){ align=right width="160" loading="lazy" }](img/cap10/fig-10-64.png)

**10.15** — I = 7.906∠43.49° A

Nodos A y B con I = VA/(−j2); la fuente 2I entra en B.

??? note "Desarrollo del problema 10.15"

    --8<-- "src/course/respuestas/cap10/desarrollo/problema_10_15.md"

??? example "Código del problema 10.15"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap10/problemas/problema_10_15.cir"
        ```

    === "Python"

        ```python title="problema_10_15.py"
        --8<-- "src/course/respuestas/cap10/problemas/problema_10_15.py"
        ```

    === "Octave"

        ```matlab title="problema_10_15.m"
        --8<-- "src/course/respuestas/cap10/problemas/problema_10_15.m"
        ```

</div>

<div class="problema" id="p10-16" markdown>

[![Figura 10.65 del libro](img/cap10/fig-10-65.png){ align=right width="160" loading="lazy" }](img/cap10/fig-10-65.png)

**10.16** — Vx = 5.75∠138.95° V

Nodos A y B; Vx es la tensión del inductor j4 Ω, VA − VB. *Nota: Las marcas + y − de Vx están bajo el inductor j4 Ω: se toma Vx = VA − VB.*

??? note "Desarrollo del problema 10.16"

    --8<-- "src/course/respuestas/cap10/desarrollo/problema_10_16.md"

??? example "Código del problema 10.16"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap10/problemas/problema_10_16.cir"
        ```

    === "Python"

        ```python title="problema_10_16.py"
        --8<-- "src/course/respuestas/cap10/problemas/problema_10_16.py"
        ```

    === "Octave"

        ```matlab title="problema_10_16.m"
        --8<-- "src/course/respuestas/cap10/problemas/problema_10_16.m"
        ```

</div>

<div class="problema" id="p10-17" markdown>

[![Figura 10.66 del libro](img/cap10/fig-10-66.png){ align=right width="160" loading="lazy" }](img/cap10/fig-10-66.png)

**10.17** — Io = 9.253∠−162.12° A

Nodos B y C (puente); Io = (VB − VC)/2.

??? note "Desarrollo del problema 10.17"

    --8<-- "src/course/respuestas/cap10/desarrollo/problema_10_17.md"

??? example "Código del problema 10.17"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap10/problemas/problema_10_17.cir"
        ```

    === "Python"

        ```python title="problema_10_17.py"
        --8<-- "src/course/respuestas/cap10/problemas/problema_10_17.py"
        ```

    === "Octave"

        ```matlab title="problema_10_17.m"
        --8<-- "src/course/respuestas/cap10/problemas/problema_10_17.m"
        ```

</div>

<div class="problema" id="p10-18" markdown>

[![Figura 10.67 del libro](img/cap10/fig-10-67.png){ align=right width="160" loading="lazy" }](img/cap10/fig-10-67.png)

**10.18** — Vo = 5.63∠−171.04° V

Nodos A, B y C con la fuente controlada 2VA entrando en B.

??? note "Desarrollo del problema 10.18"

    --8<-- "src/course/respuestas/cap10/desarrollo/problema_10_18.md"

??? example "Código del problema 10.18"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap10/problemas/problema_10_18.cir"
        ```

    === "Python"

        ```python title="problema_10_18.py"
        --8<-- "src/course/respuestas/cap10/problemas/problema_10_18.py"
        ```

    === "Octave"

        ```matlab title="problema_10_18.m"
        --8<-- "src/course/respuestas/cap10/problemas/problema_10_18.m"
        ```

</div>

<div class="problema" id="p10-19" markdown>

[![Figura 10.68 del libro](img/cap10/fig-10-68.png){ align=right width="160" loading="lazy" }](img/cap10/fig-10-68.png)

**10.19** — Vo = 7.682∠50.19° V

Supernodo L–M (VL − VM = 12) y nodo R con la fuente 0.2VL entrando en R.

??? note "Desarrollo del problema 10.19"

    --8<-- "src/course/respuestas/cap10/desarrollo/problema_10_19.md"

??? example "Código del problema 10.19"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap10/problemas/problema_10_19.cir"
        ```

    === "Python"

        ```python title="problema_10_19.py"
        --8<-- "src/course/respuestas/cap10/problemas/problema_10_19.py"
        ```

    === "Octave"

        ```matlab title="problema_10_19.m"
        --8<-- "src/course/respuestas/cap10/problemas/problema_10_19.m"
        ```

</div>

<div class="problema" id="p10-20" markdown>

[![Figura 10.69 del libro](img/cap10/fig-10-69.png){ align=right width="160" loading="lazy" }](img/cap10/fig-10-69.png)

**10.20** — Vo/Vs = $\dfrac{j\omega L}{R(1-\omega^2LC)+j\omega L}$; A = $\dfrac{V_m\,\omega L}{\sqrt{R^2(1-\omega^2LC)^2+\omega^2L^2}}$; φ = $90^\circ-\tan^{-1}\dfrac{\omega L}{R(1-\omega^2LC)}$

L ∥ C = jωL/(1 − ω²LC); divisor de tensión; A es el módulo de Vm·Vo/Vs y φ su ángulo. *Nota: Como la entrada y la salida se escriben con seno, φ es directamente el ángulo de Vo/Vs; si 1 − ω²LC < 0 la arcotangente se toma en el cuadrante correcto (φ entre −90° y 0°).*

??? note "Desarrollo del problema 10.20"

    --8<-- "src/course/respuestas/cap10/desarrollo/problema_10_20.md"

??? example "Código del problema 10.20"

    === "Python"

        ```python title="problema_10_20.py"
        --8<-- "src/course/respuestas/cap10/problemas/problema_10_20.py"
        ```

    === "Octave"

        ```matlab title="problema_10_20.m"
        --8<-- "src/course/respuestas/cap10/problemas/problema_10_20.m"
        ```

</div>

<div class="problema" id="p10-21" markdown>

[![Figura 10.70 del libro](img/cap10/fig-10-70.png){ align=right width="160" loading="lazy" }](img/cap10/fig-10-70.png)

**10.21** — a) Vo/Vi = $\dfrac{1}{1-\omega^2LC+j\omega RC}$; a) ω = 0 = 1; a) ω → ∞ = 0; a) ω² = 1/LC = $-\dfrac{j}{R}\sqrt{L/C}$; b) Vo/Vi = $\dfrac{-\omega^2LC}{1-\omega^2LC+j\omega RC}$; b) ω = 0 = 0; b) ω → ∞ = 1; b) ω² = 1/LC = $\dfrac{j}{R}\sqrt{L/C}$

Divisor de tensión; en la resonancia jωL + 1/(jωC) = 0 y sólo queda R en el denominador. *Nota: a) es un pasabajos y b) un pasaaltos; en la resonancia el módulo vale √(L/C)/R, en cuadratura con la entrada.*

??? note "Desarrollo del problema 10.21"

    --8<-- "src/course/respuestas/cap10/desarrollo/problema_10_21.md"

??? example "Código del problema 10.21"

    === "Python"

        ```python title="problema_10_21.py"
        --8<-- "src/course/respuestas/cap10/problemas/problema_10_21.py"
        ```

    === "Octave"

        ```matlab title="problema_10_21.m"
        --8<-- "src/course/respuestas/cap10/problemas/problema_10_21.m"
        ```

</div>

<div class="problema" id="p10-22" markdown>

[![Figura 10.71 del libro](img/cap10/fig-10-71.png){ align=right width="160" loading="lazy" }](img/cap10/fig-10-71.png)

**10.22** — Vo/Vs = $\dfrac{R_2+j\omega L}{R_1+R_2-\omega^2LCR_1+j\omega(L+R_1R_2C)}$

Z = (R2 + jωL) ∥ 1/(jωC) = (R2 + jωL)/(1 − ω²LC + jωR2C); Vo/Vs = Z/(R1 + Z).

??? note "Desarrollo del problema 10.22"

    --8<-- "src/course/respuestas/cap10/desarrollo/problema_10_22.md"

??? example "Código del problema 10.22"

    === "Python"

        ```python title="problema_10_22.py"
        --8<-- "src/course/respuestas/cap10/problemas/problema_10_22.py"
        ```

    === "Octave"

        ```matlab title="problema_10_22.m"
        --8<-- "src/course/respuestas/cap10/problemas/problema_10_22.m"
        ```

</div>

<div class="problema" id="p10-23" markdown>

[![Figura 10.72 del libro](img/cap10/fig-10-72.png){ align=right width="160" loading="lazy" }](img/cap10/fig-10-72.png)

**10.23** — V = $\dfrac{(1-\omega^2LC)\,V_s}{1-\omega^2LC+j\omega RC(2-\omega^2LC)}$

Nodo V: (Vs − V)/R = jωC·V + V/(jωL + 1/jωC), y 1/(jωL + 1/jωC) = jωC/(1 − ω²LC). *Nota: En ω² = 1/LC la rama LC serie es un cortocircuito y V = 0.*

??? note "Desarrollo del problema 10.23"

    --8<-- "src/course/respuestas/cap10/desarrollo/problema_10_23.md"

??? example "Código del problema 10.23"

    === "Python"

        ```python title="problema_10_23.py"
        --8<-- "src/course/respuestas/cap10/problemas/problema_10_23.py"
        ```

    === "Octave"

        ```matlab title="problema_10_23.m"
        --8<-- "src/course/respuestas/cap10/problemas/problema_10_23.m"
        ```

</div>

## Sección 10.3

<div class="problema" id="p10-24" markdown>

[![Figura 10.51 del libro](img/cap10/fig-10-51.png){ align=right width="160" loading="lazy" }](img/cap10/fig-10-51.png)

**10.24** — I1 = 0.199∠−84.29° A; I2 = 0.995∠−84.29° A; Vo = 3.98∠5.71° V

Malla 1: (2 − j5)I1 + j5I2 = 4; malla 2: j5I1 − j1I2 = 0; Vo = j4I2.

??? note "Desarrollo del problema 10.24"

    --8<-- "src/course/respuestas/cap10/desarrollo/problema_10_24.md"

??? example "Código del problema 10.24"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap10/problemas/problema_10_24.cir"
        ```

    === "Python"

        ```python title="problema_10_24.py"
        --8<-- "src/course/respuestas/cap10/problemas/problema_10_24.py"
        ```

    === "Octave"

        ```matlab title="problema_10_24.m"
        --8<-- "src/course/respuestas/cap10/problemas/problema_10_24.m"
        ```

</div>

<div class="problema" id="p10-25" markdown>

[![Figura 10.73 del libro](img/cap10/fig-10-73.png){ align=right width="160" loading="lazy" }](img/cap10/fig-10-73.png)

**10.25** — Io = 1.414∠45.00° A; io(t) = $1.414\cos(2t + 45^\circ)$ A

Mallas horarias con −j2 Ω y j4 Ω: (4 − j2)I1 + j2I2 = 10, j2I1 + j2I2 = −6∠−90°; io = I1 − I2.

??? note "Desarrollo del problema 10.25"

    --8<-- "src/course/respuestas/cap10/desarrollo/problema_10_25.md"

??? example "Código del problema 10.25"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap10/problemas/problema_10_25.cir"
        ```

    === "Python"

        ```python title="problema_10_25.py"
        --8<-- "src/course/respuestas/cap10/problemas/problema_10_25.py"
        ```

    === "Octave"

        ```matlab title="problema_10_25.m"
        --8<-- "src/course/respuestas/cap10/problemas/problema_10_25.m"
        ```

</div>

<div class="problema" id="p10-26" markdown>

[![Figura 10.74 del libro](img/cap10/fig-10-74.png){ align=right width="160" loading="lazy" }](img/cap10/fig-10-74.png)

**10.26** — Io = 39.53∠−18.43° mA; io(t) = $39.53\cos(1000t - 18.43^\circ)$ mA

j400 Ω y −j1000 Ω; mallas: (2000 + j400)I1 − j400I2 = 10, −j400I1 − j600I2 = −20∠−90°; io = I1 − I2.

??? note "Desarrollo del problema 10.26"

    --8<-- "src/course/respuestas/cap10/desarrollo/problema_10_26.md"

??? example "Código del problema 10.26"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap10/problemas/problema_10_26.cir"
        ```

    === "Python"

        ```python title="problema_10_26.py"
        --8<-- "src/course/respuestas/cap10/problemas/problema_10_26.py"
        ```

    === "Octave"

        ```matlab title="problema_10_26.m"
        --8<-- "src/course/respuestas/cap10/problemas/problema_10_26.m"
        ```

</div>

<div class="problema" id="p10-27" markdown>

[![Figura 10.75 del libro](img/cap10/fig-10-75.png){ align=right width="160" loading="lazy" }](img/cap10/fig-10-75.png)

**10.27** — I1 = 4.698∠95.24° A; I2 = 0.9929∠37.70° A

Malla 1: −j10I1 + j20I2 = 40∠30°; malla 2: j20I1 + (40 − j20)I2 = −50.

??? note "Desarrollo del problema 10.27"

    --8<-- "src/course/respuestas/cap10/desarrollo/problema_10_27.md"

??? example "Código del problema 10.27"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap10/problemas/problema_10_27.cir"
        ```

    === "Python"

        ```python title="problema_10_27.py"
        --8<-- "src/course/respuestas/cap10/problemas/problema_10_27.py"
        ```

    === "Octave"

        ```matlab title="problema_10_27.m"
        --8<-- "src/course/respuestas/cap10/problemas/problema_10_27.m"
        ```

</div>

<div class="problema" id="p10-28" markdown>

[![Figura 10.76 del libro](img/cap10/fig-10-76.png){ align=right width="160" loading="lazy" }](img/cap10/fig-10-76.png)

**10.28** — I1 = 2.741∠−41.07° A; i1(t) = $2.741\cos(4t - 41.07^\circ)$ A; I2 = 4.114∠92.00° A; i2(t) = $4.114\cos(4t + 92^\circ)$ A

Ramas 1 + j4, 1 − j0.25 (común) y 1 + j4 Ω; matriz de mallas 2×2 con V = [v1, −v2].

??? note "Desarrollo del problema 10.28"

    --8<-- "src/course/respuestas/cap10/desarrollo/problema_10_28.md"

??? example "Código del problema 10.28"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap10/problemas/problema_10_28.cir"
        ```

    === "Python"

        ```python title="problema_10_28.py"
        --8<-- "src/course/respuestas/cap10/problemas/problema_10_28.py"
        ```

    === "Octave"

        ```matlab title="problema_10_28.m"
        --8<-- "src/course/respuestas/cap10/problemas/problema_10_28.m"
        ```

</div>

<div class="problema" id="p10-29" markdown>

[![Figura 10.77 del libro](img/cap10/fig-10-77.png){ align=right width="160" loading="lazy" }](img/cap10/fig-10-77.png)

**10.29** — I1 = 4.667∠−20.17° A; I2 = 1.79∠37.35° A

Mallas horarias: (5 + j5)I1 − (2 + j1)I2 = 30∠20°; −(2 + j1)I1 + (5 − j3)I2 = 0. *Nota: La fuente tiene el + a la izquierda: eleva la tensión en el sentido horario de I1.*

??? note "Desarrollo del problema 10.29"

    --8<-- "src/course/respuestas/cap10/desarrollo/problema_10_29.md"

??? example "Código del problema 10.29"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap10/problemas/problema_10_29.cir"
        ```

    === "Python"

        ```python title="problema_10_29.py"
        --8<-- "src/course/respuestas/cap10/problemas/problema_10_29.py"
        ```

    === "Octave"

        ```matlab title="problema_10_29.m"
        --8<-- "src/course/respuestas/cap10/problemas/problema_10_29.m"
        ```

</div>

<div class="problema" id="p10-30" markdown>

[![Figura 10.78 del libro](img/cap10/fig-10-78.png){ align=right width="160" loading="lazy" }](img/cap10/fig-10-78.png)

**10.30** — Vo = 56.25∠33.93° V; vo(t) = $56.25\cos(100t + 33.93^\circ)$ V

j30, j40, −j200 y j20 Ω; tres mallas con V = [120∠90°, 0, −80]; vo = −j200(I2 − I3). *Nota: El enunciado no nombra la incógnita; la figura marca vo sobre el capacitor: se calcula esa tensión.*

??? note "Desarrollo del problema 10.30"

    --8<-- "src/course/respuestas/cap10/desarrollo/problema_10_30.md"

??? example "Código del problema 10.30"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap10/problemas/problema_10_30.cir"
        ```

    === "Python"

        ```python title="problema_10_30.py"
        --8<-- "src/course/respuestas/cap10/problemas/problema_10_30.py"
        ```

    === "Octave"

        ```matlab title="problema_10_30.m"
        --8<-- "src/course/respuestas/cap10/problemas/problema_10_30.m"
        ```

</div>

<div class="problema" id="p10-31" markdown>

[![Figura 10.79 del libro](img/cap10/fig-10-79.png){ align=right width="160" loading="lazy" }](img/cap10/fig-10-79.png)

**10.31** — Io = 2.18∠61.43° A

Tres mallas horarias; Io es la corriente de la malla central.

??? note "Desarrollo del problema 10.31"

    --8<-- "src/course/respuestas/cap10/desarrollo/problema_10_31.md"

??? example "Código del problema 10.31"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap10/problemas/problema_10_31.cir"
        ```

    === "Python"

        ```python title="problema_10_31.py"
        --8<-- "src/course/respuestas/cap10/problemas/problema_10_31.py"
        ```

    === "Octave"

        ```matlab title="problema_10_31.m"
        --8<-- "src/course/respuestas/cap10/problemas/problema_10_31.m"
        ```

</div>

<div class="problema" id="p10-32" markdown>

[![Figura 10.80 del libro](img/cap10/fig-10-80.png){ align=right width="160" loading="lazy" }](img/cap10/fig-10-80.png)

**10.32** — Vo = 3.578∠33.43° V; Io = 5.367∠−56.57° A

I1 = 4∠−30° (fuente de corriente); malla 2: 2(I2 − I1) + j4I2 − 3Vo = 0 con Vo = 2(I1 − I2); malla 3: 3Vo − j2I3 = 0, Io = I3. *Nota: La fuente controlada tiene el − arriba, así que la tensión de B es −3Vo.*

??? note "Desarrollo del problema 10.32"

    --8<-- "src/course/respuestas/cap10/desarrollo/problema_10_32.md"

??? example "Código del problema 10.32"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap10/problemas/problema_10_32.cir"
        ```

    === "Python"

        ```python title="problema_10_32.py"
        --8<-- "src/course/respuestas/cap10/problemas/problema_10_32.py"
        ```

    === "Octave"

        ```matlab title="problema_10_32.m"
        --8<-- "src/course/respuestas/cap10/problemas/problema_10_32.m"
        ```

</div>

<div class="problema" id="p10-33" markdown>

[![Figura 10.64 del libro](img/cap10/fig-10-64.png){ align=right width="160" loading="lazy" }](img/cap10/fig-10-64.png)

**10.33** — I = 7.906∠43.49° A

I2 = 5 A; malla 1: 2I1 − j2(I1 − I3) = 20∠−90°; supermalla 3–4: −j2(I3 − I1) + j(I3 − 5) + 4I4 = 0; I4 − I3 = 2I e I = I1 − I3.

??? note "Desarrollo del problema 10.33"

    --8<-- "src/course/respuestas/cap10/desarrollo/problema_10_33.md"

??? example "Código del problema 10.33"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap10/problemas/problema_10_33.cir"
        ```

    === "Python"

        ```python title="problema_10_33.py"
        --8<-- "src/course/respuestas/cap10/problemas/problema_10_33.py"
        ```

    === "Octave"

        ```matlab title="problema_10_33.m"
        --8<-- "src/course/respuestas/cap10/problemas/problema_10_33.m"
        ```

</div>

<div class="problema" id="p10-34" markdown>

[![Figura 10.28 del libro](img/cap10/fig-10-28.png){ align=right width="160" loading="lazy" }](img/cap10/fig-10-28.png)

**10.34** — Io = 1.465∠38.48° A

Malla 1: (8 − j2)(I1 − I2) + (10 + j4)(I1 − I3) = j40; supermalla 2–3: 5I2 + (8 − j2)(I2 − I1) + (10 + j4)(I3 − I1) + (20 + j15)I3 = 0; I3 − I2 = 3. *Nota: Mismo circuito del ejemplo 10.10, resuelto aquí por mallas.*

??? note "Desarrollo del problema 10.34"

    --8<-- "src/course/respuestas/cap10/desarrollo/problema_10_34.md"

??? example "Código del problema 10.34"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap10/problemas/problema_10_34.cir"
        ```

    === "Python"

        ```python title="problema_10_34.py"
        --8<-- "src/course/respuestas/cap10/problemas/problema_10_34.py"
        ```

    === "Octave"

        ```matlab title="problema_10_34.m"
        --8<-- "src/course/respuestas/cap10/problemas/problema_10_34.m"
        ```

</div>

<div class="problema" id="p10-35" markdown>

[![Figura 10.30 del libro](img/cap10/fig-10-30.png){ align=right width="160" loading="lazy" }](img/cap10/fig-10-30.png)

**10.35** — Io = 1.971∠−2.10° A

Malla superior: (4 + j2)I1 + (1 − j3)(I1 − I3) + 8(I1 − I2) = 0; supermalla: 8(I2 − I1) + (1 − j3)(I3 − I1) + (10 − j5)I3 = 20; I3 − I2 = −j4.

??? note "Desarrollo del problema 10.35"

    --8<-- "src/course/respuestas/cap10/desarrollo/problema_10_35.md"

??? example "Código del problema 10.35"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap10/problemas/problema_10_35.cir"
        ```

    === "Python"

        ```python title="problema_10_35.py"
        --8<-- "src/course/respuestas/cap10/problemas/problema_10_35.py"
        ```

    === "Octave"

        ```matlab title="problema_10_35.m"
        --8<-- "src/course/respuestas/cap10/problemas/problema_10_35.m"
        ```

</div>

<div class="problema" id="p10-36" markdown>

[![Figura 10.81 del libro](img/cap10/fig-10-81.png){ align=right width="160" loading="lazy" }](img/cap10/fig-10-81.png)

**10.36** — Vo = 11.65∠52.82° V

Las fuentes de corriente fijan I1 = j4 e I3 = −2; malla 2: −j3I2 + 12 + 2(I2 − I3) + 2(I2 − I1) = 0; Vo = 2(I1 − I2).

??? note "Desarrollo del problema 10.36"

    --8<-- "src/course/respuestas/cap10/desarrollo/problema_10_36.md"

??? example "Código del problema 10.36"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap10/problemas/problema_10_36.cir"
        ```

    === "Python"

        ```python title="problema_10_36.py"
        --8<-- "src/course/respuestas/cap10/problemas/problema_10_36.py"
        ```

    === "Octave"

        ```matlab title="problema_10_36.m"
        --8<-- "src/course/respuestas/cap10/problemas/problema_10_36.m"
        ```

</div>

<div class="problema" id="p10-37" markdown>

[![Figura 10.82 del libro](img/cap10/fig-10-82.png){ align=right width="160" loading="lazy" }](img/cap10/fig-10-82.png)

**10.37** — I1 = 2.38∠−96.37° A; I2 = 2.38∠143.63° A; I3 = 2.38∠23.63° A

Mallas horarias IA, IB (izquierda) e IC (derecha); las corrientes de los cables marcados son I1 = IA, I2 = IB − IA, I3 = −IB. *Nota: I1, I2 e I3 se toman como las corrientes de los cables superior, medio e inferior, hacia la derecha como indican las flechas; suman cero.*

??? note "Desarrollo del problema 10.37"

    --8<-- "src/course/respuestas/cap10/desarrollo/problema_10_37.md"

??? example "Código del problema 10.37"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap10/problemas/problema_10_37.cir"
        ```

    === "Python"

        ```python title="problema_10_37.py"
        --8<-- "src/course/respuestas/cap10/problemas/problema_10_37.py"
        ```

    === "Octave"

        ```matlab title="problema_10_37.m"
        --8<-- "src/course/respuestas/cap10/problemas/problema_10_37.m"
        ```

</div>

<div class="problema" id="p10-38" markdown>

[![Figura 10.83 del libro](img/cap10/fig-10-83.png){ align=right width="160" loading="lazy" }](img/cap10/fig-10-83.png)

**10.38** — Io = 3.35∠174.29° A

I1 = 2 A; malla 2: 2(I2 − 2) + j10 − j4(I2 − I4) = 0; supermalla 3–4: j2(I3 − 2) + I3 − j4(I4 − I2) + I4 = 0; I4 − I3 = 4; Io = −I2. *Nota: Io es la corriente del cable superior que sale del + de la fuente de tensión hacia la izquierda.*

??? note "Desarrollo del problema 10.38"

    --8<-- "src/course/respuestas/cap10/desarrollo/problema_10_38.md"

??? example "Código del problema 10.38"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap10/problemas/problema_10_38.cir"
        ```

    === "Python"

        ```python title="problema_10_38.py"
        --8<-- "src/course/respuestas/cap10/problemas/problema_10_38.py"
        ```

    === "Octave"

        ```matlab title="problema_10_38.m"
        --8<-- "src/course/respuestas/cap10/problemas/problema_10_38.m"
        ```

</div>

<div class="problema" id="p10-39" markdown>

[![Figura 10.84 del libro](img/cap10/fig-10-84.png){ align=right width="160" loading="lazy" }](img/cap10/fig-10-84.png)

**10.39** — I1 = 0.3814∠109.60° A; I2 = 0.3443∠124.41° A; I3 = 0.1455∠−60.42° A; Ix = 0.1005∠48.50° A

Tres mallas horarias (izquierda, derecha y superior); Ix = I1 − I2.

??? note "Desarrollo del problema 10.39"

    --8<-- "src/course/respuestas/cap10/desarrollo/problema_10_39.md"

??? example "Código del problema 10.39"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap10/problemas/problema_10_39.cir"
        ```

    === "Python"

        ```python title="problema_10_39.py"
        --8<-- "src/course/respuestas/cap10/problemas/problema_10_39.py"
        ```

    === "Octave"

        ```matlab title="problema_10_39.m"
        --8<-- "src/course/respuestas/cap10/problemas/problema_10_39.m"
        ```

</div>

## Sección 10.4

<div class="problema" id="p10-40" markdown>

[![Figura 10.85 del libro](img/cap10/fig-10-85.png){ align=right width="160" loading="lazy" }](img/cap10/fig-10-85.png)

**10.40** — io(t) = $4 + 0.7906\cos(4t - 71.57^\circ)$ A

Continua: el inductor es un corto, io = 8/2 = 4 A. Alterna (ω = 4): nodo A con j4 Ω y la fuente de 8 V en corto.

??? note "Desarrollo del problema 10.40"

    --8<-- "src/course/respuestas/cap10/desarrollo/problema_10_40.md"

??? example "Código del problema 10.40"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap10/problemas/problema_10_40.cir"
        ```

    === "Python"

        ```python title="problema_10_40.py"
        --8<-- "src/course/respuestas/cap10/problemas/problema_10_40.py"
        ```

    === "Octave"

        ```matlab title="problema_10_40.m"
        --8<-- "src/course/respuestas/cap10/problemas/problema_10_40.m"
        ```

</div>

<div class="problema" id="p10-41" markdown>

[![Figura 10.86 del libro](img/cap10/fig-10-86.png){ align=right width="160" loading="lazy" }](img/cap10/fig-10-86.png)

**10.41** — vo(t) = $4.243\cos(2t + 45^\circ) + 3.578\cos(4t - 63.43^\circ)$ V

Vo/Vs = jωRC/(1 + jωRC) = j0.5ω/(1 + j0.5ω); se aplica a cada término y se suman las respuestas.

??? note "Desarrollo del problema 10.41"

    --8<-- "src/course/respuestas/cap10/desarrollo/problema_10_41.md"

??? example "Código del problema 10.41"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap10/problemas/problema_10_41.cir"
        ```

    === "Python"

        ```python title="problema_10_41.py"
        --8<-- "src/course/respuestas/cap10/problemas/problema_10_41.py"
        ```

    === "Octave"

        ```matlab title="problema_10_41.m"
        --8<-- "src/course/respuestas/cap10/problemas/problema_10_41.m"
        ```

</div>

<div class="problema" id="p10-42" markdown>

[![Figura 10.87 del libro](img/cap10/fig-10-87.png){ align=right width="160" loading="lazy" }](img/cap10/fig-10-87.png)

**10.42** — Io' = 0.7198∠30.26° A; Io'' = 0.6108∠−149.74° A; Io = 0.109∠30.26° A

Superposición: cada fuente con la otra en corto; Io es la corriente que entra en −j40 Ω ∥ (60 Ω + fuente).

??? note "Desarrollo del problema 10.42"

    --8<-- "src/course/respuestas/cap10/desarrollo/problema_10_42.md"

??? example "Código del problema 10.42"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap10/problemas/problema_10_42.cir"
        ```

    === "Python"

        ```python title="problema_10_42.py"
        --8<-- "src/course/respuestas/cap10/problemas/problema_10_42.py"
        ```

    === "Octave"

        ```matlab title="problema_10_42.m"
        --8<-- "src/course/respuestas/cap10/problemas/problema_10_42.m"
        ```

</div>

<div class="problema" id="p10-43" markdown>

[![Figura 10.88 del libro](img/cap10/fig-10-88.png){ align=right width="160" loading="lazy" }](img/cap10/fig-10-88.png)

**10.43** — Ix = 9.903∠−129.17° A; ix(t) = $9.903\cos(2t - 129.2^\circ)$ A

j8 Ω y 3 − j4 Ω; superposición: división de corriente con la fuente de tensión en corto, y divisor con la fuente de corriente abierta.

??? note "Desarrollo del problema 10.43"

    --8<-- "src/course/respuestas/cap10/desarrollo/problema_10_43.md"

??? example "Código del problema 10.43"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap10/problemas/problema_10_43.cir"
        ```

    === "Python"

        ```python title="problema_10_43.py"
        --8<-- "src/course/respuestas/cap10/problemas/problema_10_43.py"
        ```

    === "Octave"

        ```matlab title="problema_10_43.m"
        --8<-- "src/course/respuestas/cap10/problemas/problema_10_43.m"
        ```

</div>

<div class="problema" id="p10-44" markdown>

[![Figura 10.89 del libro](img/cap10/fig-10-89.png){ align=right width="160" loading="lazy" }](img/cap10/fig-10-89.png)

**10.44** — vx(t) = $147.7\cos(6t + 26.5^\circ) + 21.41\cos(2t - 105.5^\circ)$ V

ω = 6: Vx = Is·16 ∥ (20 + j30); ω = 2: Vx = 50∠−90°·16/(36 + j10). Se suman en el tiempo.

??? note "Desarrollo del problema 10.44"

    --8<-- "src/course/respuestas/cap10/desarrollo/problema_10_44.md"

??? example "Código del problema 10.44"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap10/problemas/problema_10_44.cir"
        ```

    === "Python"

        ```python title="problema_10_44.py"
        --8<-- "src/course/respuestas/cap10/problemas/problema_10_44.py"
        ```

    === "Octave"

        ```matlab title="problema_10_44.m"
        --8<-- "src/course/respuestas/cap10/problemas/problema_10_44.m"
        ```

</div>

<div class="problema" id="p10-45" markdown>

[![Figura 10.90 del libro](img/cap10/fig-10-90.png){ align=right width="160" loading="lazy" }](img/cap10/fig-10-90.png)

**10.45** — i(t) = $0.7911\cos(10t + 21.47^\circ) + 0.2995\cos(4t + 86.57^\circ)$ A

I = (V1 − V2)/(20 + jωL) para cada pulsación: 16∠30°/(20 + j3) y −6∠−90°/(20 + j1.2). *Nota: Junto a la fuente de la derecha hay una etiqueta «−j1 Ω» sin elemento dibujado; se la ignora (una reactancia fija no tiene sentido con dos frecuencias distintas).*

??? note "Desarrollo del problema 10.45"

    --8<-- "src/course/respuestas/cap10/desarrollo/problema_10_45.md"

??? example "Código del problema 10.45"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap10/problemas/problema_10_45.cir"
        ```

    === "Python"

        ```python title="problema_10_45.py"
        --8<-- "src/course/respuestas/cap10/problemas/problema_10_45.py"
        ```

    === "Octave"

        ```matlab title="problema_10_45.m"
        --8<-- "src/course/respuestas/cap10/problemas/problema_10_45.m"
        ```

</div>

<div class="problema" id="p10-46" markdown>

[![Figura 10.91 del libro](img/cap10/fig-10-91.png){ align=right width="160" loading="lazy" }](img/cap10/fig-10-91.png)

**10.46** — vo(t) = $10 + 10.73\cos(3t - 26.57^\circ) + 21.47\cos(2t - 63.43^\circ)$ V

Continua: vo = 10 V (inductor en corto). ω = 3: nodo A con −j4 y j6 Ω. ω = 2: 4∠−90° A sobre 6 ∥ −j6 ∥ j4 Ω.

??? note "Desarrollo del problema 10.46"

    --8<-- "src/course/respuestas/cap10/desarrollo/problema_10_46.md"

??? example "Código del problema 10.46"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap10/problemas/problema_10_46.cir"
        ```

    === "Python"

        ```python title="problema_10_46.py"
        --8<-- "src/course/respuestas/cap10/problemas/problema_10_46.py"
        ```

    === "Octave"

        ```matlab title="problema_10_46.m"
        --8<-- "src/course/respuestas/cap10/problemas/problema_10_46.m"
        ```

</div>

<div class="problema" id="p10-47" markdown>

[![Figura 10.92 del libro](img/cap10/fig-10-92.png){ align=right width="160" loading="lazy" }](img/cap10/fig-10-92.png)

**10.47** — io(t) = $4 + 0.5038\cos(t - 70.91^\circ) + 0.3352\cos(3t - 76.43^\circ)$ A

Continua: io = 24/(2 + 4) = 4 A. ω = 1 (10∠−120° V) y ω = 3 (2∠0° A): A y B quedan unidos por la fuente de 24 V en corto; división de tensión o de corriente.

??? note "Desarrollo del problema 10.47"

    --8<-- "src/course/respuestas/cap10/desarrollo/problema_10_47.md"

??? example "Código del problema 10.47"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap10/problemas/problema_10_47.cir"
        ```

    === "Python"

        ```python title="problema_10_47.py"
        --8<-- "src/course/respuestas/cap10/problemas/problema_10_47.py"
        ```

    === "Octave"

        ```matlab title="problema_10_47.m"
        --8<-- "src/course/respuestas/cap10/problemas/problema_10_47.m"
        ```

</div>

<div class="problema" id="p10-48" markdown>

[![Figura 10.93 del libro](img/cap10/fig-10-93.png){ align=right width="160" loading="lazy" }](img/cap10/fig-10-93.png)

**10.48** — io(t) = $100 + 217.5\cos(2000t + 134.1^\circ) + 1178\cos(4000t + 97.38^\circ)$ mA

Continua: io = 24/(100 + 80 + 60) = 0.1 A. ω = 2000 (−j25, j80 Ω) y ω = 4000 (−j12.5, j160 Ω): análisis nodal con las otras fuentes anuladas. *Nota: io sube por los 100 Ω, desde la fuente de 24 V hacia el nodo superior.*

??? note "Desarrollo del problema 10.48"

    --8<-- "src/course/respuestas/cap10/desarrollo/problema_10_48.md"

??? example "Código del problema 10.48"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap10/problemas/problema_10_48.cir"
        ```

    === "Python"

        ```python title="problema_10_48.py"
        --8<-- "src/course/respuestas/cap10/problemas/problema_10_48.py"
        ```

    === "Octave"

        ```matlab title="problema_10_48.m"
        --8<-- "src/course/respuestas/cap10/problemas/problema_10_48.m"
        ```

</div>

## Sección 10.5

<div class="problema" id="p10-49" markdown>

[![Figura 10.94 del libro](img/cap10/fig-10-94.png){ align=right width="160" loading="lazy" }](img/cap10/fig-10-94.png)

**10.49** — I = 4.472∠−33.43° A; i(t) = $4.472\cos(200t - 33.43^\circ)$ A

La fuente 8∠−60° A con 5 Ω en paralelo pasa a 40∠−60° V con 5 Ω en serie; I = 40∠−60°/(8 + j1 − j5).

??? note "Desarrollo del problema 10.49"

    --8<-- "src/course/respuestas/cap10/desarrollo/problema_10_49.md"

??? example "Código del problema 10.49"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap10/problemas/problema_10_49.cir"
        ```

    === "Python"

        ```python title="problema_10_49.py"
        --8<-- "src/course/respuestas/cap10/problemas/problema_10_49.py"
        ```

    === "Octave"

        ```matlab title="problema_10_49.m"
        --8<-- "src/course/respuestas/cap10/problemas/problema_10_49.m"
        ```

</div>

<div class="problema" id="p10-50" markdown>

[![Figura 10.95 del libro](img/cap10/fig-10-95.png){ align=right width="160" loading="lazy" }](img/cap10/fig-10-95.png)

**10.50** — Vo = 3.616∠−40.60° V; vo(t) = $3.616\cos(10^{5}t - 40.6^\circ)$ V

5 V con 20 Ω pasa a 0.25 A ∥ 20 Ω ∥ −j50 Ω, y vuelve a fuente de tensión 0.25·(20 ∥ −j50) en serie con 20 ∥ −j50; divisor con j40 + 80 Ω.

??? note "Desarrollo del problema 10.50"

    --8<-- "src/course/respuestas/cap10/desarrollo/problema_10_50.md"

??? example "Código del problema 10.50"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap10/problemas/problema_10_50.cir"
        ```

    === "Python"

        ```python title="problema_10_50.py"
        --8<-- "src/course/respuestas/cap10/problemas/problema_10_50.py"
        ```

    === "Octave"

        ```matlab title="problema_10_50.m"
        --8<-- "src/course/respuestas/cap10/problemas/problema_10_50.m"
        ```

</div>

<div class="problema" id="p10-51" markdown>

[![Figura 10.87 del libro](img/cap10/fig-10-87.png){ align=right width="160" loading="lazy" }](img/cap10/fig-10-87.png)

**10.51** — Io = 0.109∠30.26° A

Cada fuente de tensión con su impedancia serie pasa a fuente de corriente (−j2 A ∥ j10 Ω y 0.5∠45° A ∥ 60 Ω); todo queda en paralelo en el nodo A; Io = VA/(−j40) + (VA − 30∠45°)/60.

??? note "Desarrollo del problema 10.51"

    --8<-- "src/course/respuestas/cap10/desarrollo/problema_10_51.md"

??? example "Código del problema 10.51"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap10/problemas/problema_10_51.cir"
        ```

    === "Python"

        ```python title="problema_10_51.py"
        --8<-- "src/course/respuestas/cap10/problemas/problema_10_51.py"
        ```

    === "Octave"

        ```matlab title="problema_10_51.m"
        --8<-- "src/course/respuestas/cap10/problemas/problema_10_51.m"
        ```

</div>

<div class="problema" id="p10-52" markdown>

[![Figura 10.96 del libro](img/cap10/fig-10-96.png){ align=right width="160" loading="lazy" }](img/cap10/fig-10-96.png)

**10.52** — Ix = 5.238∠17.35° A

60 V con 2 + j4 Ω pasa a fuente de corriente; con 6 Ω vuelve a fuente de tensión; se suma −j2 Ω y se pasa otra vez a corriente, en paralelo con 5∠90° A; división de corriente con 4 − j3 Ω.

??? note "Desarrollo del problema 10.52"

    --8<-- "src/course/respuestas/cap10/desarrollo/problema_10_52.md"

??? example "Código del problema 10.52"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap10/problemas/problema_10_52.cir"
        ```

    === "Python"

        ```python title="problema_10_52.py"
        --8<-- "src/course/respuestas/cap10/problemas/problema_10_52.py"
        ```

    === "Octave"

        ```matlab title="problema_10_52.m"
        --8<-- "src/course/respuestas/cap10/problemas/problema_10_52.m"
        ```

</div>

<div class="problema" id="p10-53" markdown>

[![Figura 10.97 del libro](img/cap10/fig-10-97.png){ align=right width="160" loading="lazy" }](img/cap10/fig-10-97.png)

**10.53** — Vo = 6.86∠−59.04° V

Transformaciones sucesivas: 5 A ∥ 4 ∥ j2 Ω, fuente de tensión con −j3 Ω en serie, fuente de corriente ∥ 2 Ω y, al final, divisor de tensión con j4 y −j2 Ω.

??? note "Desarrollo del problema 10.53"

    --8<-- "src/course/respuestas/cap10/desarrollo/problema_10_53.md"

??? example "Código del problema 10.53"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap10/problemas/problema_10_53.cir"
        ```

    === "Python"

        ```python title="problema_10_53.py"
        --8<-- "src/course/respuestas/cap10/problemas/problema_10_53.py"
        ```

    === "Octave"

        ```matlab title="problema_10_53.m"
        --8<-- "src/course/respuestas/cap10/problemas/problema_10_53.m"
        ```

</div>

<div class="problema" id="p10-54" markdown>

[![Figura 10.56 del libro](img/cap10/fig-10-56.png){ align=right width="160" loading="lazy" }](img/cap10/fig-10-56.png)

**10.54** — V = 124.1∠−153.96° V

120∠−15° V con 40 + j20 Ω pasa a fuente de corriente; se resta la de 6∠30° A que sale del nodo y se multiplica por (40 + j20) ∥ −j30 ∥ 50 Ω.

??? note "Desarrollo del problema 10.54"

    --8<-- "src/course/respuestas/cap10/desarrollo/problema_10_54.md"

??? example "Código del problema 10.54"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap10/problemas/problema_10_54.cir"
        ```

    === "Python"

        ```python title="problema_10_54.py"
        --8<-- "src/course/respuestas/cap10/problemas/problema_10_54.py"
        ```

    === "Octave"

        ```matlab title="problema_10_54.m"
        --8<-- "src/course/respuestas/cap10/problemas/problema_10_54.m"
        ```

</div>

## Sección 10.6

<div class="problema" id="p10-55" markdown>

[![Figura 10.98 del libro](img/cap10/fig-10-98.png){ align=right width="160" loading="lazy" }](img/cap10/fig-10-98.png)

**10.55** — a) Zth = 22.36∠−63.43° Ω; a) Vth = 50∠−150.00° V; a) IN = 2.236∠−86.57° A; b) Zth = 10∠25.99° Ω; b) Vth = 33.92∠57.99° V; b) IN = 3.392∠32.01° A

Vth a circuito abierto (divisor de tensión o de corriente); Zth con las fuentes anuladas; ZN = Zth e IN = Vth/Zth.

??? note "Desarrollo del problema 10.55"

    --8<-- "src/course/respuestas/cap10/desarrollo/problema_10_55.md"

??? example "Código del problema 10.55"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap10/problemas/problema_10_55.cir"
        ```

    === "Python"

        ```python title="problema_10_55.py"
        --8<-- "src/course/respuestas/cap10/problemas/problema_10_55.py"
        ```

    === "Octave"

        ```matlab title="problema_10_55.m"
        --8<-- "src/course/respuestas/cap10/problemas/problema_10_55.m"
        ```

</div>

<div class="problema" id="p10-56" markdown>

[![Figura 10.99 del libro](img/cap10/fig-10-99.png){ align=right width="160" loading="lazy" }](img/cap10/fig-10-99.png)

**10.56** — a) Zth = 7.211∠−33.69° Ω; a) Vth = 14.42∠−33.69° V; a) IN = 2 A; b) Zth = 5.423∠−77.47° Ω; b) Vth = 19.4∠−59.04° V; b) IN = 3.578∠18.43° A

a) Zth = 6 + j4 ∥ (−j2) = 6 − j4 Ω y Vth = 2Zth. b) Zth = −j5 ∥ (j10 + 30 ∥ 60) y Vth por divisores.

??? note "Desarrollo del problema 10.56"

    --8<-- "src/course/respuestas/cap10/desarrollo/problema_10_56.md"

??? example "Código del problema 10.56"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap10/problemas/problema_10_56.cir"
        ```

    === "Python"

        ```python title="problema_10_56.py"
        --8<-- "src/course/respuestas/cap10/problemas/problema_10_56.py"
        ```

    === "Octave"

        ```matlab title="problema_10_56.m"
        --8<-- "src/course/respuestas/cap10/problemas/problema_10_56.m"
        ```

</div>

<div class="problema" id="p10-57" markdown>

[![Figura 10.100 del libro](img/cap10/fig-10-100.png){ align=right width="160" loading="lazy" }](img/cap10/fig-10-100.png)

**10.57** — Zth = 21.63∠−33.69° Ω; Vth = 107.3∠146.57° V; IN = 4.961∠−179.74° A

Zth = 2 + (5 − j10) ∥ j20; Vth = 60∠120°·j20/(5 + j10); IN = Vth/Zth.

??? note "Desarrollo del problema 10.57"

    --8<-- "src/course/respuestas/cap10/desarrollo/problema_10_57.md"

??? example "Código del problema 10.57"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap10/problemas/problema_10_57.cir"
        ```

    === "Python"

        ```python title="problema_10_57.py"
        --8<-- "src/course/respuestas/cap10/problemas/problema_10_57.py"
        ```

    === "Octave"

        ```matlab title="problema_10_57.m"
        --8<-- "src/course/respuestas/cap10/problemas/problema_10_57.m"
        ```

</div>

<div class="problema" id="p10-58" markdown>

[![Figura 10.101 del libro](img/cap10/fig-10-101.png){ align=right width="160" loading="lazy" }](img/cap10/fig-10-101.png)

**10.58** — Zth = 11.18∠26.57° Ω; Vth = 55.9∠71.57° V

Zth = (8 − j6) ∥ j10; Vth = 5∠45°·Zth.

??? note "Desarrollo del problema 10.58"

    --8<-- "src/course/respuestas/cap10/desarrollo/problema_10_58.md"

??? example "Código del problema 10.58"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap10/problemas/problema_10_58.cir"
        ```

    === "Python"

        ```python title="problema_10_58.py"
        --8<-- "src/course/respuestas/cap10/problemas/problema_10_58.py"
        ```

    === "Octave"

        ```matlab title="problema_10_58.m"
        --8<-- "src/course/respuestas/cap10/problemas/problema_10_58.m"
        ```

</div>

<div class="problema" id="p10-59" markdown>

[![Figura 10.102 del libro](img/cap10/fig-10-102.png){ align=right width="160" loading="lazy" }](img/cap10/fig-10-102.png)

**10.59** — Zsal = 38.47∠98.97° Ω

Con 1 A entrando por la salida: Vo = j2 (sobre el capacitor), VA = j40(1 + 0.2Vo) y Zsal = VA + 10 − j2 = −6 + j38 Ω. *Nota: La parte real negativa se debe a la fuente controlada, que entrega potencia.*

??? note "Desarrollo del problema 10.59"

    --8<-- "src/course/respuestas/cap10/desarrollo/problema_10_59.md"

??? example "Código del problema 10.59"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap10/problemas/problema_10_59.cir"
        ```

    === "Python"

        ```python title="problema_10_59.py"
        --8<-- "src/course/respuestas/cap10/problemas/problema_10_59.py"
        ```

    === "Octave"

        ```matlab title="problema_10_59.m"
        --8<-- "src/course/respuestas/cap10/problemas/problema_10_59.m"
        ```

</div>

<div class="problema" id="p10-60" markdown>

[![Figura 10.103 del libro](img/cap10/fig-10-103.png){ align=right width="160" loading="lazy" }](img/cap10/fig-10-103.png)

**10.60** — a) Zth = 1.333 Ω; a) Vth = 9.615∠33.69° V; b) Zth = 4.807∠−56.31° Ω; b) Vth = 9.615∠56.31° V

Análisis nodal en c y a para las tensiones a circuito abierto; Zth con las fuentes anuladas (a–b: 4 ∥ (−j4 + 10 ∥ j5); c–d: −j4 ∥ (10 ∥ j5 + 4)). *Nota: El terminal d está sobre el cable que lleva a a, así que Vcd = Vc − Va.*

??? note "Desarrollo del problema 10.60"

    --8<-- "src/course/respuestas/cap10/desarrollo/problema_10_60.md"

??? example "Código del problema 10.60"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap10/problemas/problema_10_60.cir"
        ```

    === "Python"

        ```python title="problema_10_60.py"
        --8<-- "src/course/respuestas/cap10/problemas/problema_10_60.py"
        ```

    === "Octave"

        ```matlab title="problema_10_60.m"
        --8<-- "src/course/respuestas/cap10/problemas/problema_10_60.m"
        ```

</div>

<div class="problema" id="p10-61" markdown>

[![Figura 10.104 del libro](img/cap10/fig-10-104.png){ align=right width="160" loading="lazy" }](img/cap10/fig-10-104.png)

**10.61** — Zth = 10∠143.13° Ω; Vth = 26.83∠153.43° V

A circuito abierto la corriente de los 4 Ω es −1.5Ix y la LCK en A da Ix = 2 + 1.5Ix; Zth con una fuente de prueba de 1 A en a.

??? note "Desarrollo del problema 10.61"

    --8<-- "src/course/respuestas/cap10/desarrollo/problema_10_61.md"

??? example "Código del problema 10.61"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap10/problemas/problema_10_61.cir"
        ```

    === "Python"

        ```python title="problema_10_61.py"
        --8<-- "src/course/respuestas/cap10/problemas/problema_10_61.py"
        ```

    === "Octave"

        ```matlab title="problema_10_61.m"
        --8<-- "src/course/respuestas/cap10/problemas/problema_10_61.m"
        ```

</div>

<div class="problema" id="p10-62" markdown>

[![Figura 10.105 del libro](img/cap10/fig-10-105.png){ align=right width="160" loading="lazy" }](img/cap10/fig-10-105.png)

**10.62** — Zth = 2.29∠−103.24° Ω; Vth = 3.073∠140.19° V; vo(t) = $2.299\cos(t - 163.3^\circ)$ V

Thevenin visto por los 2 Ω (−j4, j2 y −j8 Ω, con la fuente 3io); vo = Vth·2/(2 + Zth).

??? note "Desarrollo del problema 10.62"

    --8<-- "src/course/respuestas/cap10/desarrollo/problema_10_62.md"

??? example "Código del problema 10.62"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap10/problemas/problema_10_62.cir"
        ```

    === "Python"

        ```python title="problema_10_62.py"
        --8<-- "src/course/respuestas/cap10/problemas/problema_10_62.py"
        ```

    === "Octave"

        ```matlab title="problema_10_62.m"
        --8<-- "src/course/respuestas/cap10/problemas/problema_10_62.m"
        ```

</div>

<div class="problema" id="p10-63" markdown>

[![Figura 10.106 del libro](img/cap10/fig-10-106.png){ align=right width="160" loading="lazy" }](img/cap10/fig-10-106.png)

**10.63** — ZN = 1000 Ω; IN = 5.657∠75.00° A

j2000 ∥ 2000 Ω en serie con −j1000 Ω; IN es la corriente de cortocircuito (división de corriente).

??? note "Desarrollo del problema 10.63"

    --8<-- "src/course/respuestas/cap10/desarrollo/problema_10_63.md"

??? example "Código del problema 10.63"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap10/problemas/problema_10_63.cir"
        ```

    === "Python"

        ```python title="problema_10_63.py"
        --8<-- "src/course/respuestas/cap10/problemas/problema_10_63.py"
        ```

    === "Octave"

        ```matlab title="problema_10_63.m"
        --8<-- "src/course/respuestas/cap10/problemas/problema_10_63.m"
        ```

</div>

<div class="problema" id="p10-64" markdown>

[![Figura 10.107 del libro](img/cap10/fig-10-107.png){ align=right width="160" loading="lazy" }](img/cap10/fig-10-107.png)

**10.64** — ZN = 44.72∠63.43° Ω; IN = 3∠60.00° A

Con la fuente abierta, entre a y b quedan 60 + 40 Ω en paralelo con j80 − j30 Ω: ZN = 100 ∥ j50. Va − Vb a circuito abierto con la corriente repartida entre las dos ramas; IN = Vth/ZN.

??? note "Desarrollo del problema 10.64"

    --8<-- "src/course/respuestas/cap10/desarrollo/problema_10_64.md"

??? example "Código del problema 10.64"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap10/problemas/problema_10_64.cir"
        ```

    === "Python"

        ```python title="problema_10_64.py"
        --8<-- "src/course/respuestas/cap10/problemas/problema_10_64.py"
        ```

    === "Octave"

        ```matlab title="problema_10_64.m"
        --8<-- "src/course/respuestas/cap10/problemas/problema_10_64.m"
        ```

</div>

<div class="problema" id="p10-65" markdown>

[![Figura 10.108 del libro](img/cap10/fig-10-108.png){ align=right width="160" loading="lazy" }](img/cap10/fig-10-108.png)

**10.65** — ZN = 0.7845∠−78.69° Ω; IN = 5∠90.00° A; io(t) = $0.5423\cos(2t - 77.47^\circ)$ A

Norton visto por el inductor: ZN = (2 − j2) ∥ (−j1), IN = corriente de cortocircuito; io = IN·ZN/(ZN + j8).

??? note "Desarrollo del problema 10.65"

    --8<-- "src/course/respuestas/cap10/desarrollo/problema_10_65.md"

??? example "Código del problema 10.65"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap10/problemas/problema_10_65.cir"
        ```

    === "Python"

        ```python title="problema_10_65.py"
        --8<-- "src/course/respuestas/cap10/problemas/problema_10_65.py"
        ```

    === "Octave"

        ```matlab title="problema_10_65.m"
        --8<-- "src/course/respuestas/cap10/problemas/problema_10_65.m"
        ```

</div>

<div class="problema" id="p10-66" markdown>

[![Figura 10.109 del libro](img/cap10/fig-10-109.png){ align=right width="160" loading="lazy" }](img/cap10/fig-10-109.png)

**10.66** — Zth = 0.6704∠129.56° Ω; Vth = 29.79∠−3.62° V; IN = 44.43∠−133.18° A

Fasores 2∠−90° A y 12∠0° V, −j10 Ω y j5 Ω; Vth por análisis nodal con la fuente 2vo; Zth con 1 A de prueba y las fuentes independientes anuladas.

??? note "Desarrollo del problema 10.66"

    --8<-- "src/course/respuestas/cap10/desarrollo/problema_10_66.md"

??? example "Código del problema 10.66"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap10/problemas/problema_10_66.cir"
        ```

    === "Python"

        ```python title="problema_10_66.py"
        --8<-- "src/course/respuestas/cap10/problemas/problema_10_66.py"
        ```

    === "Octave"

        ```matlab title="problema_10_66.m"
        --8<-- "src/course/respuestas/cap10/problemas/problema_10_66.m"
        ```

</div>

<div class="problema" id="p10-67" markdown>

[![Figura 10.110 del libro](img/cap10/fig-10-110.png){ align=right width="160" loading="lazy" }](img/cap10/fig-10-110.png)

**10.67** — Zth = 11.29∠5.48° Ω; Vth = 4.944∠−69.66° V; IN = 0.4377∠−75.14° A

Vth = Va − Vb con dos divisores de tensión; Zth = (13 − j5) ∥ 10 + 12 ∥ (8 + j6) con la fuente en corto.

??? note "Desarrollo del problema 10.67"

    --8<-- "src/course/respuestas/cap10/desarrollo/problema_10_67.md"

??? example "Código del problema 10.67"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap10/problemas/problema_10_67.cir"
        ```

    === "Python"

        ```python title="problema_10_67.py"
        --8<-- "src/course/respuestas/cap10/problemas/problema_10_67.py"
        ```

    === "Octave"

        ```matlab title="problema_10_67.m"
        --8<-- "src/course/respuestas/cap10/problemas/problema_10_67.m"
        ```

</div>

<div class="problema" id="p10-68" markdown>

[![Figura 10.111 del libro](img/cap10/fig-10-111.png){ align=right width="160" loading="lazy" }](img/cap10/fig-10-111.png)

**10.68** — Zth = 1.921∠−50.19° Ω; Vth = 11.52∠−140.19° V

Las dos partes se acoplan sólo por las fuentes controladas: io = (Vs − vo/3)/4 y vo = 4io·Zp con Zp = −j2 ∥ j10 = −j2.5 Ω; con 1 A de prueba, Zth = Zp/(1 + Zp/3).

??? note "Desarrollo del problema 10.68"

    --8<-- "src/course/respuestas/cap10/desarrollo/problema_10_68.md"

??? example "Código del problema 10.68"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap10/problemas/problema_10_68.cir"
        ```

    === "Python"

        ```python title="problema_10_68.py"
        --8<-- "src/course/respuestas/cap10/problemas/problema_10_68.py"
        ```

    === "Octave"

        ```matlab title="problema_10_68.m"
        --8<-- "src/course/respuestas/cap10/problemas/problema_10_68.m"
        ```

</div>

## Sección 10.7

<div class="problema" id="p10-69" markdown>

[![Figura 10.112 del libro](img/cap10/fig-10-112.png){ align=right width="160" loading="lazy" }](img/cap10/fig-10-112.png)

**10.69** — Vo/Vs = $-j\omega RC$; vo(t) = $V_m\cos(\omega t + 180^\circ) = -V_m\cos\omega t$

Vo/Vs = −R/(1/jωC) = −jωRC; con ωRC = 1 y Vs = Vm∠−90°, Vo = −j·Vm∠−90° = Vm∠180°.

??? note "Desarrollo del problema 10.69"

    --8<-- "src/course/respuestas/cap10/desarrollo/problema_10_69.md"

??? example "Código del problema 10.69"

    === "Python"

        ```python title="problema_10_69.py"
        --8<-- "src/course/respuestas/cap10/problemas/problema_10_69.py"
        ```

    === "Octave"

        ```matlab title="problema_10_69.m"
        --8<-- "src/course/respuestas/cap10/problemas/problema_10_69.m"
        ```

</div>

<div class="problema" id="p10-70" markdown>

[![Figura 10.113 del libro](img/cap10/fig-10-113.png){ align=right width="160" loading="lazy" }](img/cap10/fig-10-113.png)

**10.70** — Vo = 0.09997∠91.43° V; vo(t) = $0.09997\cos(4\times 10^{4}t + 91.43^\circ)$ V

Inversor: Vo = −(Zf/50k)·Vs con Zf = 100k ∥ (−j2.5k) Ω.

??? note "Desarrollo del problema 10.70"

    --8<-- "src/course/respuestas/cap10/desarrollo/problema_10_70.md"

??? example "Código del problema 10.70"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap10/problemas/problema_10_70.cir"
        ```

    === "Python"

        ```python title="problema_10_70.py"
        --8<-- "src/course/respuestas/cap10/problemas/problema_10_70.py"
        ```

    === "Octave"

        ```matlab title="problema_10_70.m"
        --8<-- "src/course/respuestas/cap10/problemas/problema_10_70.m"
        ```

</div>

<div class="problema" id="p10-71" markdown>

[![Figura 10.114 del libro](img/cap10/fig-10-114.png){ align=right width="160" loading="lazy" }](img/cap10/fig-10-114.png)

**10.71** — Vo = 48∠29.52° V; vo(t) = $48\cos(2t + 29.52^\circ)$ V

Vo = (1 + Zf/2k)·Vs con Zf = 10k ∥ (−j10⁶) Ω; a 2 rad/s el capacitor casi no influye.

??? note "Desarrollo del problema 10.71"

    --8<-- "src/course/respuestas/cap10/desarrollo/problema_10_71.md"

??? example "Código del problema 10.71"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap10/problemas/problema_10_71.cir"
        ```

    === "Python"

        ```python title="problema_10_71.py"
        --8<-- "src/course/respuestas/cap10/problemas/problema_10_71.py"
        ```

    === "Octave"

        ```matlab title="problema_10_71.m"
        --8<-- "src/course/respuestas/cap10/problemas/problema_10_71.m"
        ```

</div>

<div class="problema" id="p10-72" markdown>

[![Figura 10.115 del libro](img/cap10/fig-10-115.png){ align=right width="160" loading="lazy" }](img/cap10/fig-10-115.png)

**10.72** — Io = 35.78∠−26.57° µA; io(t) = $35.78\cos(10^{4}t - 26.57^\circ)$ µA

El seguidor copia VA = Vs·(−j10⁵)/(50k − j10⁵) sin cargar el RC; io = VA/100k.

??? note "Desarrollo del problema 10.72"

    --8<-- "src/course/respuestas/cap10/desarrollo/problema_10_72.md"

??? example "Código del problema 10.72"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap10/problemas/problema_10_72.cir"
        ```

    === "Python"

        ```python title="problema_10_72.py"
        --8<-- "src/course/respuestas/cap10/problemas/problema_10_72.py"
        ```

    === "Octave"

        ```matlab title="problema_10_72.m"
        --8<-- "src/course/respuestas/cap10/problemas/problema_10_72.m"
        ```

</div>

<div class="problema" id="p10-73" markdown>

[![Figura 10.116 del libro](img/cap10/fig-10-116.png){ align=right width="160" loading="lazy" }](img/cap10/fig-10-116.png)

**10.73** — Zen = 21.21∠−45.00° kΩ

Con Vs = 1 V: VP = Vo (seguidor), nodo P: (VM − Vo)/R2 = jωC2·Vo, nodo M con C1 hacia Vo; Zen = Vs/Is.

??? note "Desarrollo del problema 10.73"

    --8<-- "src/course/respuestas/cap10/desarrollo/problema_10_73.md"

??? example "Código del problema 10.73"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap10/problemas/problema_10_73.cir"
        ```

    === "Python"

        ```python title="problema_10_73.py"
        --8<-- "src/course/respuestas/cap10/problemas/problema_10_73.py"
        ```

    === "Octave"

        ```matlab title="problema_10_73.m"
        --8<-- "src/course/respuestas/cap10/problemas/problema_10_73.m"
        ```

</div>

<div class="problema" id="p10-74" markdown>

[![Figura 10.117 del libro](img/cap10/fig-10-117.png){ align=right width="160" loading="lazy" }](img/cap10/fig-10-117.png)

**10.74** — Av = $-\dfrac{C_1}{C_2}\cdot\dfrac{1+j\omega R_2C_2}{1+j\omega R_1C_1}$; ω = 0 = $-C_1/C_2$; ω → ∞ = $-R_2/R_1$; ω = 1/R1C1 = $-\dfrac{C_1}{C_2}\cdot\dfrac{1+jR_2C_2/R_1C_1}{1+j}$; ω = 1/R2C2 = $-\dfrac{C_1}{C_2}\cdot\dfrac{1+j}{1+jR_1C_1/R_2C_2}$

Av = −(R2 + 1/jωC2)/(R1 + 1/jωC1); se multiplica arriba y abajo por jω y se evalúa en cada caso.

??? note "Desarrollo del problema 10.74"

    --8<-- "src/course/respuestas/cap10/desarrollo/problema_10_74.md"

??? example "Código del problema 10.74"

    === "Python"

        ```python title="problema_10_74.py"
        --8<-- "src/course/respuestas/cap10/problemas/problema_10_74.py"
        ```

    === "Octave"

        ```matlab title="problema_10_74.m"
        --8<-- "src/course/respuestas/cap10/problemas/problema_10_74.m"
        ```

</div>

<div class="problema" id="p10-75" markdown>

[![Figura 10.118 del libro](img/cap10/fig-10-118.png){ align=right width="160" loading="lazy" }](img/cap10/fig-10-118.png)

**10.75** — ganancia |Vo/Vs| = 0.125; desfase = 180°

Análisis nodal en M y P con VN = VP y Vo = 3VP; con estos valores Vo/Vs = 3s²/(s² + ω0²), ω0 = 1/RC = 10⁴ rad/s, que en ω = 2000 da −0.125. *Nota: La salida queda en oposición de fase con la entrada. Con ganancia 3 el término de amortiguamiento (3 − K)ω0s se anula: el filtro está en el límite de oscilación.*

??? note "Desarrollo del problema 10.75"

    --8<-- "src/course/respuestas/cap10/desarrollo/problema_10_75.md"

??? example "Código del problema 10.75"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap10/problemas/problema_10_75.cir"
        ```

    === "Python"

        ```python title="problema_10_75.py"
        --8<-- "src/course/respuestas/cap10/problemas/problema_10_75.py"
        ```

    === "Octave"

        ```matlab title="problema_10_75.m"
        --8<-- "src/course/respuestas/cap10/problemas/problema_10_75.m"
        ```

</div>

<div class="problema" id="p10-76" markdown>

[![Figura 10.119 del libro](img/cap10/fig-10-119.png){ align=right width="160" loading="lazy" }](img/cap10/fig-10-119.png)

**10.76** — Vo = 0.3123∠−21.34° V; Io = 0.07809∠68.66° mA

VP = Vo; nodo P: (VM − Vo)/10k = Vo/(−j2k); nodo M: (Vs − VM)/(−j4k) = (VM − Vo)/10k + (VM − Vo)/20k.

??? note "Desarrollo del problema 10.76"

    --8<-- "src/course/respuestas/cap10/desarrollo/problema_10_76.md"

??? example "Código del problema 10.76"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap10/problemas/problema_10_76.cir"
        ```

    === "Python"

        ```python title="problema_10_76.py"
        --8<-- "src/course/respuestas/cap10/problemas/problema_10_76.py"
        ```

    === "Octave"

        ```matlab title="problema_10_76.m"
        --8<-- "src/course/respuestas/cap10/problemas/problema_10_76.m"
        ```

</div>

<div class="problema" id="p10-77" markdown>

[![Figura 10.120 del libro](img/cap10/fig-10-120.png){ align=right width="160" loading="lazy" }](img/cap10/fig-10-120.png)

**10.77** — Vo/Vs = $\dfrac{R_2+R_3+j\omega R_2R_3C_2}{R_3(1+j\omega R_1C_1)(1+j\omega R_2C_2)}$

VP = Vs/(1 + jωR1C1); Vo = VP(1 + Zf/R3) con Zf = R2/(1 + jωR2C2).

??? note "Desarrollo del problema 10.77"

    --8<-- "src/course/respuestas/cap10/desarrollo/problema_10_77.md"

??? example "Código del problema 10.77"

    === "Python"

        ```python title="problema_10_77.py"
        --8<-- "src/course/respuestas/cap10/problemas/problema_10_77.py"
        ```

    === "Octave"

        ```matlab title="problema_10_77.m"
        --8<-- "src/course/respuestas/cap10/problemas/problema_10_77.m"
        ```

</div>

<div class="problema" id="p10-78" markdown>

[![Figura 10.121 del libro](img/cap10/fig-10-121.png){ align=right width="160" loading="lazy" }](img/cap10/fig-10-121.png)

**10.78** — Vo = 3.946∠−99.46° V; vo(t) = $3.946\cos(400t - 99.46^\circ)$ V

Fuente 2∠−90° V, −j10 kΩ y −j5 kΩ; Vo = 3VP; análisis nodal en A y P.

??? note "Desarrollo del problema 10.78"

    --8<-- "src/course/respuestas/cap10/desarrollo/problema_10_78.md"

??? example "Código del problema 10.78"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap10/problemas/problema_10_78.cir"
        ```

    === "Python"

        ```python title="problema_10_78.py"
        --8<-- "src/course/respuestas/cap10/problemas/problema_10_78.py"
        ```

    === "Octave"

        ```matlab title="problema_10_78.m"
        --8<-- "src/course/respuestas/cap10/problemas/problema_10_78.m"
        ```

</div>

<div class="problema" id="p10-79" markdown>

[![Figura 10.122 del libro](img/cap10/fig-10-122.png){ align=right width="160" loading="lazy" }](img/cap10/fig-10-122.png)

**10.79** — Vo = 35.78∠26.57° V; vo(t) = $35.78\cos(1000t + 26.57^\circ)$ V

Vo1 = −(20k ∥ −j10k)/10k·Vs; Vo = −40k/(−j5k)·Vo1.

??? note "Desarrollo del problema 10.79"

    --8<-- "src/course/respuestas/cap10/desarrollo/problema_10_79.md"

??? example "Código del problema 10.79"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap10/problemas/problema_10_79.cir"
        ```

    === "Python"

        ```python title="problema_10_79.py"
        --8<-- "src/course/respuestas/cap10/problemas/problema_10_79.py"
        ```

    === "Octave"

        ```matlab title="problema_10_79.m"
        --8<-- "src/course/respuestas/cap10/problemas/problema_10_79.m"
        ```

</div>

<div class="problema" id="p10-80" markdown>

[![Figura 10.123 del libro](img/cap10/fig-10-123.png){ align=right width="160" loading="lazy" }](img/cap10/fig-10-123.png)

**10.80** — Vo = 3.922∠−71.31° V; vo(t) = $3.922\cos(1000t - 71.31^\circ)$ V

Entrada − del segundo: Vo1/10k + jωC2·Vo = 0, Vo1 = −j2Vo; entrada − del primero: jωC1Vs + Vo1/20k + Vo/50k = 0.

??? note "Desarrollo del problema 10.80"

    --8<-- "src/course/respuestas/cap10/desarrollo/problema_10_80.md"

??? example "Código del problema 10.80"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap10/problemas/problema_10_80.cir"
        ```

    === "Python"

        ```python title="problema_10_80.py"
        --8<-- "src/course/respuestas/cap10/problemas/problema_10_80.py"
        ```

    === "Octave"

        ```matlab title="problema_10_80.m"
        --8<-- "src/course/respuestas/cap10/problemas/problema_10_80.m"
        ```

</div>

## Sección 10.8

<div class="problema" id="p10-81" markdown>

[![Figura 10.124 del libro](img/cap10/fig-10-124.png){ align=right width="160" loading="lazy" }](img/cap10/fig-10-124.png)

**10.81** — Vo = 28.25∠18.74° V

Análisis .ac de un punto en ngspice; aquí, nodal modificado.

??? note "Desarrollo del problema 10.81"

    --8<-- "src/course/respuestas/cap10/desarrollo/problema_10_81.md"

??? example "Código del problema 10.81"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap10/problemas/problema_10_81.cir"
        ```

    === "Python"

        ```python title="problema_10_81.py"
        --8<-- "src/course/respuestas/cap10/problemas/problema_10_81.py"
        ```

    === "Octave"

        ```matlab title="problema_10_81.m"
        --8<-- "src/course/respuestas/cap10/problemas/problema_10_81.m"
        ```

</div>

<div class="problema" id="p10-82" markdown>

[![Figura 10.68 del libro](img/cap10/fig-10-68.png){ align=right width="160" loading="lazy" }](img/cap10/fig-10-68.png)

**10.82** — Vo = 7.682∠50.19° V

Simulación .ac a ω = 1 rad/s (j2 Ω → 2 H, −j4 Ω → 0.25 F); coincide con el 10.19.

??? note "Desarrollo del problema 10.82"

    --8<-- "src/course/respuestas/cap10/desarrollo/problema_10_82.md"

??? example "Código del problema 10.82"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap10/problemas/problema_10_82.cir"
        ```

    === "Python"

        ```python title="problema_10_82.py"
        --8<-- "src/course/respuestas/cap10/problemas/problema_10_82.py"
        ```

    === "Octave"

        ```matlab title="problema_10_82.m"
        --8<-- "src/course/respuestas/cap10/problemas/problema_10_82.m"
        ```

</div>

<div class="problema" id="p10-83" markdown>

[![Figura 10.125 del libro](img/cap10/fig-10-125.png){ align=right width="160" loading="lazy" }](img/cap10/fig-10-125.png)

**10.83** — Vo = 6.638∠20.00° V; vo(t) = $6.638\cos(1000t + 20^\circ)$ V

Simulación .ac de un punto a 159.2 Hz; j10 Ω y −j250 Ω.

??? note "Desarrollo del problema 10.83"

    --8<-- "src/course/respuestas/cap10/desarrollo/problema_10_83.md"

??? example "Código del problema 10.83"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap10/problemas/problema_10_83.cir"
        ```

    === "Python"

        ```python title="problema_10_83.py"
        --8<-- "src/course/respuestas/cap10/problemas/problema_10_83.py"
        ```

    === "Octave"

        ```matlab title="problema_10_83.m"
        --8<-- "src/course/respuestas/cap10/problemas/problema_10_83.m"
        ```

</div>

<div class="problema" id="p10-84" markdown>

[![Figura 10.126 del libro](img/cap10/fig-10-126.png){ align=right width="160" loading="lazy" }](img/cap10/fig-10-126.png)

**10.84** — Vo = 1.664∠33.69° V

Simulación .ac a ω = 1 rad/s con una fuente G para 2Vx.

??? note "Desarrollo del problema 10.84"

    --8<-- "src/course/respuestas/cap10/desarrollo/problema_10_84.md"

??? example "Código del problema 10.84"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap10/problemas/problema_10_84.cir"
        ```

    === "Python"

        ```python title="problema_10_84.py"
        --8<-- "src/course/respuestas/cap10/problemas/problema_10_84.py"
        ```

    === "Octave"

        ```matlab title="problema_10_84.m"
        --8<-- "src/course/respuestas/cap10/problemas/problema_10_84.m"
        ```

</div>

<div class="problema" id="p10-85" markdown>

[![Figura 10.127 del libro](img/cap10/fig-10-127.png){ align=right width="160" loading="lazy" }](img/cap10/fig-10-127.png)

**10.85** — Vo = 0.4471∠14.38° V

Simulación .ac a ω = 1 rad/s; Vo es la tensión del resistor de 1 Ω.

??? note "Desarrollo del problema 10.85"

    --8<-- "src/course/respuestas/cap10/desarrollo/problema_10_85.md"

??? example "Código del problema 10.85"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap10/problemas/problema_10_85.cir"
        ```

    === "Python"

        ```python title="problema_10_85.py"
        --8<-- "src/course/respuestas/cap10/problemas/problema_10_85.py"
        ```

    === "Octave"

        ```matlab title="problema_10_85.m"
        --8<-- "src/course/respuestas/cap10/problemas/problema_10_85.m"
        ```

</div>

<div class="problema" id="p10-86" markdown>

[![Figura 10.128 del libro](img/cap10/fig-10-128.png){ align=right width="160" loading="lazy" }](img/cap10/fig-10-128.png)

**10.86** — V1 = 60∠30.00° V; V2 = 293.3∠−107.44° V; V3 = 110.2∠94.17° V

Simulación .ac a ω = 1 rad/s; V1 es la propia fuente.

??? note "Desarrollo del problema 10.86"

    --8<-- "src/course/respuestas/cap10/desarrollo/problema_10_86.md"

??? example "Código del problema 10.86"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap10/problemas/problema_10_86.cir"
        ```

    === "Python"

        ```python title="problema_10_86.py"
        --8<-- "src/course/respuestas/cap10/problemas/problema_10_86.py"
        ```

    === "Octave"

        ```matlab title="problema_10_86.m"
        --8<-- "src/course/respuestas/cap10/problemas/problema_10_86.m"
        ```

</div>

<div class="problema" id="p10-87" markdown>

[![Figura 10.129 del libro](img/cap10/fig-10-129.png){ align=right width="160" loading="lazy" }](img/cap10/fig-10-129.png)

**10.87** — V1 = 15.91∠−10.43° V; V2 = 5.174∠41.42° V; V3 = 2.272∠27.61° V

Simulación .ac a ω = 1 rad/s (reactancias como L y C de ese valor).

??? note "Desarrollo del problema 10.87"

    --8<-- "src/course/respuestas/cap10/desarrollo/problema_10_87.md"

??? example "Código del problema 10.87"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap10/problemas/problema_10_87.cir"
        ```

    === "Python"

        ```python title="problema_10_87.py"
        --8<-- "src/course/respuestas/cap10/problemas/problema_10_87.py"
        ```

    === "Octave"

        ```matlab title="problema_10_87.m"
        --8<-- "src/course/respuestas/cap10/problemas/problema_10_87.m"
        ```

</div>

<div class="problema" id="p10-88" markdown>

[![Figura 10.130 del libro](img/cap10/fig-10-130.png){ align=right width="160" loading="lazy" }](img/cap10/fig-10-130.png)

**10.88** — vo(t) = $34.96\cos(4t + 12.62^\circ)$ V; io(t) = $0.8912\cos(4t - 88.69^\circ)$ A

Simulación .ac de un punto (ω = 4 rad/s) con una fuente E para 0.5vo y una F para 4io. *Nota: La fuente 4io extrae corriente del nodo B hacia tierra (flecha hacia abajo).*

??? note "Desarrollo del problema 10.88"

    --8<-- "src/course/respuestas/cap10/desarrollo/problema_10_88.md"

??? example "Código del problema 10.88"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap10/problemas/problema_10_88.cir"
        ```

    === "Python"

        ```python title="problema_10_88.py"
        --8<-- "src/course/respuestas/cap10/problemas/problema_10_88.py"
        ```

    === "Octave"

        ```matlab title="problema_10_88.m"
        --8<-- "src/course/respuestas/cap10/problemas/problema_10_88.m"
        ```

</div>

## Sección 10.9

<div class="problema" id="p10-89" markdown>

[![Figura 10.131 del libro](img/cap10/fig-10-131.png){ align=right width="160" loading="lazy" }](img/cap10/fig-10-131.png)

**10.89** — Leq = $\dfrac{R_1R_3R_4}{R_2}C$; ejemplo Zen = 1000∠90.00° Ω

Las entradas − copian Ven; nodo n1: Ven/R1 = (V2 − Ven)/R2; nodo n3: (V2 − Ven)/R3 = jωC(Ven − V4); Ien = (Ven − V4)/R4 = Ven·R2/(jωCR1R3R4). *Nota: El ejemplo usa R1 = R2 = R3 = R4 = 1 kΩ, C = 1 µF y ω = 1000 rad/s: Leq = 1 H y Zen = j1000 Ω.*

??? note "Desarrollo del problema 10.89"

    --8<-- "src/course/respuestas/cap10/desarrollo/problema_10_89.md"

??? example "Código del problema 10.89"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap10/problemas/problema_10_89.cir"
        ```

    === "Python"

        ```python title="problema_10_89.py"
        --8<-- "src/course/respuestas/cap10/problemas/problema_10_89.py"
        ```

    === "Octave"

        ```matlab title="problema_10_89.m"
        --8<-- "src/course/respuestas/cap10/problemas/problema_10_89.m"
        ```

</div>

<div class="problema" id="p10-90" markdown>

[![Figura 10.132 del libro](img/cap10/fig-10-132.png){ align=right width="160" loading="lazy" }](img/cap10/fig-10-132.png)

**10.90** — VL/Vi = $\dfrac{1}{3+j(\omega RC-1/\omega RC)}$; f0 = $\dfrac{1}{2\pi RC}$; VL/Vi en f0 = 0.3333; Av = 3

El brazo RC da 1/(3 + j(ωRC − 1/ωRC)), real (desfase cero) cuando ωRC = 1; allí vale 1/3 y se requiere una ganancia 3 para compensarlo. *Nota: El enunciado imprime f = ½π RC; la frecuencia correcta es f = 1/(2πRC). Vo = VL − VR2 también queda en fase con Vi en esa frecuencia, porque el brazo R1–R2 es resistivo.*

??? note "Desarrollo del problema 10.90"

    --8<-- "src/course/respuestas/cap10/desarrollo/problema_10_90.md"

??? example "Código del problema 10.90"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap10/problemas/problema_10_90.cir"
        ```

    === "Python"

        ```python title="problema_10_90.py"
        --8<-- "src/course/respuestas/cap10/problemas/problema_10_90.py"
        ```

    === "Octave"

        ```matlab title="problema_10_90.m"
        --8<-- "src/course/respuestas/cap10/problemas/problema_10_90.m"
        ```

</div>

<div class="problema" id="p10-91" markdown>

[![Figura 10.133 del libro](img/cap10/fig-10-133.png){ align=right width="160" loading="lazy" }](img/cap10/fig-10-133.png)

**10.91** — a) f0 = 177.9 kHz; b) R = 40 kΩ

β = 10k/(10k + R + jωL + 1/jωC) es real en ω = 1/√(LC); oscila si 5β ≥ 1, es decir R ≤ 40 kΩ. *Nota: El enunciado pide el valor mínimo, pero 40 kΩ es el valor límite: con R menor la ganancia de lazo supera 1 (la oscilación crece) y con R mayor no hay oscilación; es un máximo.*

??? note "Desarrollo del problema 10.91"

    --8<-- "src/course/respuestas/cap10/desarrollo/problema_10_91.md"

??? example "Código del problema 10.91"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap10/problemas/problema_10_91.cir"
        ```

    === "Python"

        ```python title="problema_10_91.py"
        --8<-- "src/course/respuestas/cap10/problemas/problema_10_91.py"
        ```

    === "Octave"

        ```matlab title="problema_10_91.m"
        --8<-- "src/course/respuestas/cap10/problemas/problema_10_91.m"
        ```

</div>

<div class="problema" id="p10-92" markdown>

[![Figura 10.134 del libro](img/cap10/fig-10-134.png){ align=right width="160" loading="lazy" }](img/cap10/fig-10-134.png)

**10.92** — a) Ro = 100 kΩ; b) f0 = 1.125 MHz

El tanque LC ∥ 10 kΩ es resistivo (10 kΩ) en ω = 1/√(LC); oscila si 11·10k/(10k + Ro) ≥ 1, es decir Ro ≤ 100 kΩ. *Nota: Igual que en el 10.91, el valor pedido como mínimo es el límite superior de Ro: con Ro mayor la ganancia de lazo es menor que 1.*

??? note "Desarrollo del problema 10.92"

    --8<-- "src/course/respuestas/cap10/desarrollo/problema_10_92.md"

??? example "Código del problema 10.92"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap10/problemas/problema_10_92.cir"
        ```

    === "Python"

        ```python title="problema_10_92.py"
        --8<-- "src/course/respuestas/cap10/problemas/problema_10_92.py"
        ```

    === "Octave"

        ```matlab title="problema_10_92.m"
        --8<-- "src/course/respuestas/cap10/problemas/problema_10_92.m"
        ```

</div>

<div class="problema" id="p10-93" markdown>

[![Figura 10.135 del libro](img/cap10/fig-10-135.png){ align=right width="160" loading="lazy" }](img/cap10/fig-10-135.png)

**10.93** — f0 = $\dfrac{1}{2\pi\sqrt{LC_T}},\ C_T=\dfrac{C_1C_2}{C_1+C_2}$; condición de ganancia = $R_f/R_i \ge C_2/C_1$

La parte imaginaria de la red de realimentación se anula cuando jωL + 1/jωC1 + 1/jωC2 = 0, ω² = (C1 + C2)/(LC1C2); allí VX/Vo = −C1/C2 y el inversor debe compensarlo. *Nota: Con un amplificador ideal (salida de impedancia nula) C1 no influiría; la condición de la sugerencia equivale a suponer una resistencia de salida finita, y así lo verifican las pruebas.*

??? note "Desarrollo del problema 10.93"

    --8<-- "src/course/respuestas/cap10/desarrollo/problema_10_93.md"

??? example "Código del problema 10.93"

    === "Python"

        ```python title="problema_10_93.py"
        --8<-- "src/course/respuestas/cap10/problemas/problema_10_93.py"
        ```

    === "Octave"

        ```matlab title="problema_10_93.m"
        --8<-- "src/course/respuestas/cap10/problemas/problema_10_93.m"
        ```

</div>

<div class="problema" id="p10-94" markdown>

[![Figura 10.135 del libro](img/cap10/fig-10-135.png){ align=right width="160" loading="lazy" }](img/cap10/fig-10-135.png)

**10.94** — C1 = 20 nF; C2 = 20 nF; L = 1.013 mH; Ri = 100 kΩ; Rf = 120 kΩ; f0 = 50 kHz

Se eligen C1 = C2 = 20 nF (CT = 10 nF) y L = 1/((2π·50 kHz)²CT); Ri = 100 kΩ ≫ XC2 = 159 Ω y Rf/Ri = 1.2 > C2/C1 = 1 para que arranque. *Nota: Es un diseño posible entre muchos; cualquier L, C1, C2 con LCT = 1/(2π·50 kHz)² sirve. Ri debe ser mucho mayor que XC2: con Ri = 10 kΩ la carga ya desplaza la frecuencia cerca de un 1 %.*

??? note "Desarrollo del problema 10.94"

    --8<-- "src/course/respuestas/cap10/desarrollo/problema_10_94.md"

??? example "Código del problema 10.94"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap10/problemas/problema_10_94.cir"
        ```

    === "Python"

        ```python title="problema_10_94.py"
        --8<-- "src/course/respuestas/cap10/problemas/problema_10_94.py"
        ```

    === "Octave"

        ```matlab title="problema_10_94.m"
        --8<-- "src/course/respuestas/cap10/problemas/problema_10_94.m"
        ```

</div>

<div class="problema" id="p10-95" markdown>

[![Figura 10.136 del libro](img/cap10/fig-10-136.png){ align=right width="160" loading="lazy" }](img/cap10/fig-10-136.png)

**10.95** — f0 = $\dfrac{1}{2\pi\sqrt{C(L_1+L_2)}}$; condición de ganancia = $R_f/R_i \ge L_1/L_2$

La red se vuelve resistiva cuando jω(L1 + L2) + 1/jωC = 0, ω² = 1/(C(L1 + L2)); allí VX/Vo = −L2/L1.

??? note "Desarrollo del problema 10.95"

    --8<-- "src/course/respuestas/cap10/desarrollo/problema_10_95.md"

??? example "Código del problema 10.95"

    === "Python"

        ```python title="problema_10_95.py"
        --8<-- "src/course/respuestas/cap10/problemas/problema_10_95.py"
        ```

    === "Octave"

        ```matlab title="problema_10_95.m"
        --8<-- "src/course/respuestas/cap10/problemas/problema_10_95.m"
        ```

</div>

<div class="problema" id="p10-96" markdown>

[![Figura 10.137 del libro](img/cap10/fig-10-137.png){ align=right width="160" loading="lazy" }](img/cap10/fig-10-137.png)

**10.96** — a) V2/Vo = $\dfrac{1}{3+j(\omega L/R-R/\omega L)}$; b) f0 = $\dfrac{R}{2\pi L}$; c) relación = $R_2 = 2R_1$

Con x = jωL: VM/Vo = R(R + x)/(R² + 3Rx + x²) y V2/VM = x/(R + x), de donde V2/Vo = Rx/(R² + 3Rx + x²); es real en ωL = R y vale 1/3, así que la ganancia 1 + R2/R1 debe ser 3. *Nota: R2 = 2R1 mantiene la oscilación; un R2 algo mayor la hace arrancar.*

??? note "Desarrollo del problema 10.96"

    --8<-- "src/course/respuestas/cap10/desarrollo/problema_10_96.md"

??? example "Código del problema 10.96"

    === "Python"

        ```python title="problema_10_96.py"
        --8<-- "src/course/respuestas/cap10/problemas/problema_10_96.py"
        ```

    === "Octave"

        ```matlab title="problema_10_96.m"
        --8<-- "src/course/respuestas/cap10/problemas/problema_10_96.m"
        ```

</div>
