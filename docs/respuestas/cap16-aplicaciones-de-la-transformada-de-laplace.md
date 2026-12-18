# Respuestas del capítulo 16: Aplicaciones de la transformada de Laplace

Respuestas de todos los problemas de fin de capítulo, calculadas con las soluciones de
`src/course/respuestas/cap16/soluciones_cap16.py` y verificadas por sus pruebas.
No provienen del apéndice de respuestas del libro.
Las magnitudes van en unidades del SI.
La caja «Código del problema» de cada problema trae su planteo en ngspice (si tiene un circuito), Python
y Octave: tres programas sueltos, que se pueden copiar y correr por separado, y que las pruebas comparan
con estas respuestas.

## Secciones 16.2 y 16.3

<div class="problema" id="p16-1" markdown>

[![Figura 16.35 del libro](img/cap16/fig-16-35.png){ align=right width="160" loading="lazy" }](img/cap16/fig-16-35.png)

**16.1** — I(s) = $\frac{1}{s^{2} + s + 1}$ A·s; i(t) = $1.155e^{-0.5t}\sin(0.866t)$ A; i(1 s) = 0.5335 A; i(2 s) = 0.4193 A

I = (1/s)/(1 + s + 1/s); polos complejos −0.5 ± j0.866. *Nota: Se supone el circuito sin energía inicial (el capacitor descargado y el inductor sin corriente).*

??? example "Código del problema 16.1"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap16/problemas/problema_16_1.cir"
        ```

    === "Python"

        ```python title="problema_16_1.py"
        --8<-- "src/course/respuestas/cap16/problemas/problema_16_1.py"
        ```

    === "Octave"

        ```matlab title="problema_16_1.m"
        --8<-- "src/course/respuestas/cap16/problemas/problema_16_1.m"
        ```

</div>

<div class="problema" id="p16-2" markdown>

[![Figura 16.36 del libro](img/cap16/fig-16-36.png){ align=right width="160" loading="lazy" }](img/cap16/fig-16-36.png)

**16.2** — Vx(s) = $\frac{5.333s + 10.67}{s(s^{2} + 2.667s + 2.667)}$ V·s; vx(t) = $4 - 4e^{-1.333t}\cos(0.9428t)$ V; vx(0.5 s) = 2.17 V; vx(2 s) = 4.086 V

Circuito transformado (condiciones iniciales como fuentes), nodos en s y fracciones parciales. *Nota: Sin energía inicial, porque la fuente es nula para t < 0.*

??? example "Código del problema 16.2"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap16/problemas/problema_16_2.cir"
        ```

    === "Python"

        ```python title="problema_16_2.py"
        --8<-- "src/course/respuestas/cap16/problemas/problema_16_2.py"
        ```

    === "Octave"

        ```matlab title="problema_16_2.m"
        --8<-- "src/course/respuestas/cap16/problemas/problema_16_2.m"
        ```

</div>

<div class="problema" id="p16-3" markdown>

[![Figura 16.37 del libro](img/cap16/fig-16-37.png){ align=right width="160" loading="lazy" }](img/cap16/fig-16-37.png)

**16.3** — I(s) = $\frac{20s + 40}{s(s + 15)}$ mA·s; i(t) = $2.667 + 17.33e^{-15t}$ mA; i(0.05 s) = 10.85 mA; i(0.2 s) = 3.53 mA

Divisor de corriente en s, I = 10·Is/(s + 15), con Is = 4/s + 2 (mA); equivale a superponer la respuesta al escalón y al impulso.

??? example "Código del problema 16.3"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap16/problemas/problema_16_3.cir"
        ```

    === "Python"

        ```python title="problema_16_3.py"
        --8<-- "src/course/respuestas/cap16/problemas/problema_16_3.py"
        ```

    === "Octave"

        ```matlab title="problema_16_3.m"
        --8<-- "src/course/respuestas/cap16/problemas/problema_16_3.m"
        ```

</div>

<div class="problema" id="p16-4" markdown>

[![Figura 16.38 del libro](img/cap16/fig-16-38.png){ align=right width="160" loading="lazy" }](img/cap16/fig-16-38.png)

**16.4** — Vo(s) = $\frac{12.5}{s + 2.5}$ V·s; vo(t) = $12.5e^{-2.5t}$ V; vo(0.2 s) = 7.582 V; vo(1 s) = 1.026 V

Nodo o: i + 4i = s·Vo con i = (5 − Vo)/2; Vo = 12.5/(s + 2.5). El impulso deja el capacitor en 12.5 V en t = 0+.

??? example "Código del problema 16.4"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap16/problemas/problema_16_4.cir"
        ```

    === "Python"

        ```python title="problema_16_4.py"
        --8<-- "src/course/respuestas/cap16/problemas/problema_16_4.py"
        ```

    === "Octave"

        ```matlab title="problema_16_4.m"
        --8<-- "src/course/respuestas/cap16/problemas/problema_16_4.m"
        ```

</div>

<div class="problema" id="p16-5" markdown>

[![Figura 16.39 del libro](img/cap16/fig-16-39.png){ align=right width="160" loading="lazy" }](img/cap16/fig-16-39.png)

**16.5** — Io(s) = $\frac{s^{2}}{(s + 2)(s^{2} + s + 2)}$ A·s; io(t) = $e^{-2t} - 0.7559e^{-0.5t}\sin(1.323t)$ A; io(0.5 s) = 0.006258 A; io(2 s) = −0.114 A

Divisor de corriente: Io = (s/2)/(1/s + 1/2 + s/2)·Is. *Nota: Se supone el circuito sin energía inicial.*

??? example "Código del problema 16.5"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap16/problemas/problema_16_5.cir"
        ```

    === "Python"

        ```python title="problema_16_5.py"
        --8<-- "src/course/respuestas/cap16/problemas/problema_16_5.py"
        ```

    === "Octave"

        ```matlab title="problema_16_5.m"
        --8<-- "src/course/respuestas/cap16/problemas/problema_16_5.m"
        ```

</div>

<div class="problema" id="p16-6" markdown>

[![Figura 16.40 del libro](img/cap16/fig-16-40.png){ align=right width="160" loading="lazy" }](img/cap16/fig-16-40.png)

**16.6** — V(s) = $\frac{20}{s + 1}$ V·s; v(t) = $20e^{-t}$ V; v(0.5 s) = 12.13 V; v(2 s) = 2.707 V

v(0) = vs = 20 V; modelo del capacitor con la fuente v(0)/s en serie; τ = RC = 1 s.

??? example "Código del problema 16.6"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap16/problemas/problema_16_6.cir"
        ```

    === "Python"

        ```python title="problema_16_6.py"
        --8<-- "src/course/respuestas/cap16/problemas/problema_16_6.py"
        ```

    === "Octave"

        ```matlab title="problema_16_6.m"
        --8<-- "src/course/respuestas/cap16/problemas/problema_16_6.m"
        ```

</div>

<div class="problema" id="p16-7" markdown>

[![Figura 16.41 del libro](img/cap16/fig-16-41.png){ align=right width="160" loading="lazy" }](img/cap16/fig-16-41.png)

**16.7** — Vo(s) = $\frac{4s + 1}{s(s^{2} + 1.5s + 1)}$ V·s; vo(t) = $1 - e^{-0.75t}(\cos(0.6614t) - 4.914\sin(0.6614t))$ V; vo(0.5 s) = 1.447 V; vo(2 s) = 2.008 V

Circuito transformado (condiciones iniciales como fuentes), nodos en s y fracciones parciales. *Nota: Sin energía inicial: las dos fuentes son nulas para t < 0.*

??? example "Código del problema 16.7"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap16/problemas/problema_16_7.cir"
        ```

    === "Python"

        ```python title="problema_16_7.py"
        --8<-- "src/course/respuestas/cap16/problemas/problema_16_7.py"
        ```

    === "Octave"

        ```matlab title="problema_16_7.m"
        --8<-- "src/course/respuestas/cap16/problemas/problema_16_7.m"
        ```

</div>

<div class="problema" id="p16-8" markdown>

[![Figura 16.42 del libro](img/cap16/fig-16-42.png){ align=right width="160" loading="lazy" }](img/cap16/fig-16-42.png)

**16.8** — Vo(s) = $\frac{-s + 14}{s(s + 4)}$ V·s; vo(t) = $3.5 - 4.5e^{-4t}$ V; vo(0.1 s) = 0.4836 V; vo(0.5 s) = 2.891 V

Nodo o: (3/s − Vo) + (4/s − Vo) = 0.5·s·Vo + 0.5 (la fuente C·v(0) = −0.5 en paralelo).

??? example "Código del problema 16.8"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap16/problemas/problema_16_8.cir"
        ```

    === "Python"

        ```python title="problema_16_8.py"
        --8<-- "src/course/respuestas/cap16/problemas/problema_16_8.py"
        ```

    === "Octave"

        ```matlab title="problema_16_8.m"
        --8<-- "src/course/respuestas/cap16/problemas/problema_16_8.m"
        ```

</div>

<div class="problema" id="p16-9" markdown>

[![Figura 16.43 del libro](img/cap16/fig-16-43.png){ align=right width="160" loading="lazy" }](img/cap16/fig-16-43.png)

**16.9** — a) Zent(s) = $\frac{2s^{2} + 2}{(s + 1)^{2}}$ Ω; b) Zent(s) = $\frac{1.667s^{2} + 2s}{s^{2} + 2.333s + 2}$ Ω

a) (s + 1/s) ∥ 2; b) s ∥ [1 + 2 ∥ (2/s + 1)]; se reducen a un cociente de polinomios. *Nota: En b) los bornes son los extremos del inductor; el resistor de 2 Ω es la diagonal que va del extremo inferior del inductor al nodo entre el resistor de 1 Ω superior y el capacitor.*

??? example "Código del problema 16.9"

    === "Python"

        ```python title="problema_16_9.py"
        --8<-- "src/course/respuestas/cap16/problemas/problema_16_9.py"
        ```

    === "Octave"

        ```matlab title="problema_16_9.m"
        --8<-- "src/course/respuestas/cap16/problemas/problema_16_9.m"
        ```

</div>

<div class="problema" id="p16-10" markdown>

[![Figura 16.44 del libro](img/cap16/fig-16-44.png){ align=right width="160" loading="lazy" }](img/cap16/fig-16-44.png)

**16.10** — Vth(s) = $\frac{40}{(s + 2)(s + 4)}$ V·s; Zth(s) = $\frac{4}{s + 4}$ Ω; Vo(s) = $\frac{40}{s^{2} + 6s + 12}$ V·s; vo(t) = $23.09e^{-3t}\sin(1.732t)$ V; vo(0.5 s) = 3.925 V; vo(1 s) = 1.135 V

Thevenin visto por la rama 1 H + 2 Ω: Vth = 4Vs/(s + 4), Zth = 4/(s + 4); Vo = Vth·(s + 2)/(s + 2 + Zth) = 40/(s² + 6s + 12). *Nota: Se supone el circuito sin energía inicial.*

??? example "Código del problema 16.10"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap16/problemas/problema_16_10.cir"
        ```

    === "Python"

        ```python title="problema_16_10.py"
        --8<-- "src/course/respuestas/cap16/problemas/problema_16_10.py"
        ```

    === "Octave"

        ```matlab title="problema_16_10.m"
        --8<-- "src/course/respuestas/cap16/problemas/problema_16_10.m"
        ```

</div>

<div class="problema" id="p16-11" markdown>

[![Figura 16.45 del libro](img/cap16/fig-16-45.png){ align=right width="160" loading="lazy" }](img/cap16/fig-16-45.png)

**16.11** — I1(s) = $\frac{50s + 160}{s(s + 2.438)(s + 6.562)}$ A·s; I2(s) = $\frac{10}{(s + 2.438)(s + 6.562)}$ A·s; i1(t) = $10 - 3.787e^{-2.438t} - 6.213e^{-6.562t}$ A; i1(0.5 s) = 8.647 A; i2(t) = $2.425e^{-2.438t} - 2.425e^{-6.562t}$ A; i2(0.5 s) = 0.6254 A

Mallas en s: (1 + s/4)I1 − (s/4)I2 = 10/s y −(s/4)I1 + (4 + 5s/4)I2 = 0. *Nota: Ambas corrientes en sentido horario; sin energía inicial.*

??? example "Código del problema 16.11"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap16/problemas/problema_16_11.cir"
        ```

    === "Python"

        ```python title="problema_16_11.py"
        --8<-- "src/course/respuestas/cap16/problemas/problema_16_11.py"
        ```

    === "Octave"

        ```matlab title="problema_16_11.m"
        --8<-- "src/course/respuestas/cap16/problemas/problema_16_11.m"
        ```

</div>

<div class="problema" id="p16-12" markdown>

[![Figura 16.46 del libro](img/cap16/fig-16-46.png){ align=right width="160" loading="lazy" }](img/cap16/fig-16-46.png)

**16.12** — Vo(s) = $\frac{1.5s + 6.5}{(s + 1)(s^{2} + 0.125s + 0.5)}$ V·s; vo(t) = $3.636e^{-t} - e^{-0.0625t}(3.636\cos(0.7043t) - 6.97\sin(0.7043t))$ V; vo(1 s) = 2.974 V; vo(3 s) = 6.686 V

Nodo o: (Vs − Vo)/s + 3/s = 2s·Vo + Vo/4. *Nota: Sin energía inicial.*

??? example "Código del problema 16.12"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap16/problemas/problema_16_12.cir"
        ```

    === "Python"

        ```python title="problema_16_12.py"
        --8<-- "src/course/respuestas/cap16/problemas/problema_16_12.py"
        ```

    === "Octave"

        ```matlab title="problema_16_12.m"
        --8<-- "src/course/respuestas/cap16/problemas/problema_16_12.m"
        ```

</div>

<div class="problema" id="p16-13" markdown>

[![Figura 16.47 del libro](img/cap16/fig-16-47.png){ align=right width="160" loading="lazy" }](img/cap16/fig-16-47.png)

**16.13** — Io(s) = $\frac{1}{(s + 1)(s + 2)}$ A·s; io(t) = $e^{-t} - e^{-2t}$ A; io(0.5 s) = 0.2387 A; io(1 s) = 0.2325 A

Io = Is·(2 + 1/s)/(2 + 1/s + 2s + 1) = Is/(s + 1): el factor 2s + 1 se cancela. *Nota: Sin energía inicial.*

??? example "Código del problema 16.13"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap16/problemas/problema_16_13.cir"
        ```

    === "Python"

        ```python title="problema_16_13.py"
        --8<-- "src/course/respuestas/cap16/problemas/problema_16_13.py"
        ```

    === "Octave"

        ```matlab title="problema_16_13.m"
        --8<-- "src/course/respuestas/cap16/problemas/problema_16_13.m"
        ```

</div>

<div class="problema" id="p16-14" markdown>

[![Figura 16.48 del libro](img/cap16/fig-16-48.png){ align=right width="160" loading="lazy" }](img/cap16/fig-16-48.png)

**16.14** — Io(s) = $\frac{5s^{2} + 10s + 6}{s(s^{2} + 1.2s + 0.4)}$ A·s; io(t) = $15 - e^{-0.6t}(10\cos(0.2t) + 10\sin(0.2t))$ A; io(0.5 s) = 6.889 A; io(2 s) = 11.05 A

Para t < 0 (cd con 5 V): el inductor es un cortocircuito, io(0) = 5 A y vC(0) = 0; para t > 0 la fuente vale 15 V. Nodo a en s con la fuente L·io(0) del inductor.

??? example "Código del problema 16.14"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap16/problemas/problema_16_14.cir"
        ```

    === "Python"

        ```python title="problema_16_14.py"
        --8<-- "src/course/respuestas/cap16/problemas/problema_16_14.py"
        ```

    === "Octave"

        ```matlab title="problema_16_14.m"
        --8<-- "src/course/respuestas/cap16/problemas/problema_16_14.m"
        ```

</div>

<div class="problema" id="p16-15" markdown>

[![Figura 16.49 del libro](img/cap16/fig-16-49.png){ align=right width="160" loading="lazy" }](img/cap16/fig-16-49.png)

**16.15** — Vx(s) = $\frac{-5s^{2} - 100}{(s + 2)(s - 6.079)(s + 6.579)}$ V·s; vx(t) = $-2.785e^{6.079t} + 3.243e^{-2t} - 5.459e^{-6.579t}$ V; vx(0.2 s) = −8.683 V; vx(0.5 s) = −57.21 V

Nodo a con Va = Vx + Vb: Vx = −Vb·(s² + 20)/(s² + 0.5s − 40), Vb = 5/(s + 2). *Nota: La red es inestable: tiene un polo en s = +6.079, y vx crece sin límite. Sin energía inicial.*

??? example "Código del problema 16.15"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap16/problemas/problema_16_15.cir"
        ```

    === "Python"

        ```python title="problema_16_15.py"
        --8<-- "src/course/respuestas/cap16/problemas/problema_16_15.py"
        ```

    === "Octave"

        ```matlab title="problema_16_15.m"
        --8<-- "src/course/respuestas/cap16/problemas/problema_16_15.m"
        ```

</div>

<div class="problema" id="p16-16" markdown>

[![Figura 16.50 del libro](img/cap16/fig-16-50.png){ align=right width="160" loading="lazy" }](img/cap16/fig-16-50.png)

**16.16** — Io(s) = $\frac{-s^{2} + 6.5}{(s + 2)(s^{2} + s + 1.5)}$ A·s; io(t) = $0.7143e^{-2t} - e^{-0.5t}(1.714\cos(1.118t) - 3.194\sin(1.118t))$ A; io(0.5 s) = 0.4503 A; io(2 s) = 1.327 A

Para t < 0 (cd con 3 V): inductor en cortocircuito y capacitor abierto, Va = 2 V, Vb = 3 V, vo = −1 V, vm = −0.5 V; vC(0) = 2.5 V e io(0) = −1 A. Para t > 0, nodos en s con esas condiciones. *Nota: io es la corriente del inductor en el sentido de la flecha, del borne − de la fuente 3u(−t) hacia el nodo inferior común.*

??? example "Código del problema 16.16"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap16/problemas/problema_16_16.cir"
        ```

    === "Python"

        ```python title="problema_16_16.py"
        --8<-- "src/course/respuestas/cap16/problemas/problema_16_16.py"
        ```

    === "Octave"

        ```matlab title="problema_16_16.m"
        --8<-- "src/course/respuestas/cap16/problemas/problema_16_16.m"
        ```

</div>

<div class="problema" id="p16-17" markdown>

[![Figura 16.51 del libro](img/cap16/fig-16-51.png){ align=right width="160" loading="lazy" }](img/cap16/fig-16-51.png)

**16.17** — Io(s) = $\frac{2s^{2} + 4s + 4}{s(s + 1)(s^{2} + 1)}$ A·s; io(t) = $4 - e^{-t} - 3\cos(t) + \sin(t)$ A; io(0.5 s) = 1.24 A; io(2 s) = 6.022 A

Supernodo p–q (Vp − Vq = 2/(s + 1)) y nodo m, en s. *Nota: Sin energía inicial.*

??? example "Código del problema 16.17"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap16/problemas/problema_16_17.cir"
        ```

    === "Python"

        ```python title="problema_16_17.py"
        --8<-- "src/course/respuestas/cap16/problemas/problema_16_17.py"
        ```

    === "Octave"

        ```matlab title="problema_16_17.m"
        --8<-- "src/course/respuestas/cap16/problemas/problema_16_17.m"
        ```

</div>

<div class="problema" id="p16-18" markdown>

[![Figura 16.52 del libro](img/cap16/fig-16-52.png){ align=right width="160" loading="lazy" }](img/cap16/fig-16-52.png)

**16.18** — a) Vs(s) = $\frac{3}{s} - \frac{3}{s}e^{-s}$ V·s; b) Vo(s) = $\frac{3}{s(s^{2} + 0.5s + 1)} - \frac{3}{s(s^{2} + 0.5s + 1)}e^{-s}$ V·s; b) vo(t) = $[3 - e^{-0.25t}(3\cos(0.9682t) + 0.7746\sin(0.9682t))]\,u(t) + [-3 + e^{-0.25(t - 1)}(3\cos(0.9682(t - 1)) + 0.7746\sin(0.9682(t - 1)))]\,u(t - 1)$ V; b) vo(0.5 s) = 0.3386 V; b) vo(2 s) = 2.033 V

vs = 3u(t) − 3u(t − 1); H = 1/(s² + 0.5s + 1), y el término con e^(−s) se invierte retardado 1 s. *Nota: La figura rotula «1 Ω» el elemento en serie, pero lo dibuja como un inductor; se toma 1 H. Con un resistor de 1 Ω la red sería de primer orden.*

??? example "Código del problema 16.18"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap16/problemas/problema_16_18.cir"
        ```

    === "Python"

        ```python title="problema_16_18.py"
        --8<-- "src/course/respuestas/cap16/problemas/problema_16_18.py"
        ```

    === "Octave"

        ```matlab title="problema_16_18.m"
        --8<-- "src/course/respuestas/cap16/problemas/problema_16_18.m"
        ```

</div>

<div class="problema" id="p16-19" markdown>

[![Figura 16.53 del libro](img/cap16/fig-16-53.png){ align=right width="160" loading="lazy" }](img/cap16/fig-16-53.png)

**16.19** — Vo(s) = $\frac{2s + 6}{(s + 0.5)(s + 2)}$ V·s; vo(t) = $3.333e^{-0.5t} - 1.333e^{-2t}$ V; vo(0.5 s) = 2.105 V; vo(2 s) = 1.202 V

Circuito transformado (condiciones iniciales como fuentes), nodos en s y fracciones parciales.

??? example "Código del problema 16.19"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap16/problemas/problema_16_19.cir"
        ```

    === "Python"

        ```python title="problema_16_19.py"
        --8<-- "src/course/respuestas/cap16/problemas/problema_16_19.py"
        ```

    === "Octave"

        ```matlab title="problema_16_19.m"
        --8<-- "src/course/respuestas/cap16/problemas/problema_16_19.m"
        ```

</div>

<div class="problema" id="p16-20" markdown>

[![Figura 16.54 del libro](img/cap16/fig-16-54.png){ align=right width="160" loading="lazy" }](img/cap16/fig-16-54.png)

**16.20** — Vo(s) = $\frac{-s^{2} - 2s - 0.5}{(s + 1)(s^{2} + s + 0.5)}$ V·s; vo(t) = $e^{-t} - 2e^{-0.5t}\cos(0.5t)$ V; vo(0.5 s) = −0.9026 V; vo(2 s) = −0.2622 V

Circuito transformado (condiciones iniciales como fuentes), nodos en s y fracciones parciales.

??? example "Código del problema 16.20"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap16/problemas/problema_16_20.cir"
        ```

    === "Python"

        ```python title="problema_16_20.py"
        --8<-- "src/course/respuestas/cap16/problemas/problema_16_20.py"
        ```

    === "Octave"

        ```matlab title="problema_16_20.m"
        --8<-- "src/course/respuestas/cap16/problemas/problema_16_20.m"
        ```

</div>

<div class="problema" id="p16-21" markdown>

[![Figura 16.55 del libro](img/cap16/fig-16-55.png){ align=right width="160" loading="lazy" }](img/cap16/fig-16-55.png)

**16.21** — Vo(s) = $\frac{20}{s(s + 0.3395)(s^{2} + 0.1605s + 2.946)}$ V·s; vo(t) = $20 - 19.6e^{-0.3395t} - e^{-0.08025t}(0.4043\cos(1.714t) + 3.899\sin(1.714t))$ V; vo(1 s) = 2.537 V; vo(5 s) = 14.62 V

Circuito transformado (condiciones iniciales como fuentes), nodos en s y fracciones parciales. El resistor en serie con la fuente de corriente no influye en vo. *Nota: Sin energía inicial; el valor final es 10 A · 2 Ω = 20 V.*

??? example "Código del problema 16.21"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap16/problemas/problema_16_21.cir"
        ```

    === "Python"

        ```python title="problema_16_21.py"
        --8<-- "src/course/respuestas/cap16/problemas/problema_16_21.py"
        ```

    === "Octave"

        ```matlab title="problema_16_21.m"
        --8<-- "src/course/respuestas/cap16/problemas/problema_16_21.m"
        ```

</div>

<div class="problema" id="p16-22" markdown>

[![Figura 16.56 del libro](img/cap16/fig-16-56.png){ align=right width="160" loading="lazy" }](img/cap16/fig-16-56.png)

**16.22** — V1(s) = $\frac{12s^{2} + 18s + 9}{(s + 1)(s^{2} + 1.75s + 1.125)}$ V·s; V2(s) = $\frac{9}{(s + 1)(s^{2} + 1.75s + 1.125)}$ V·s; v1(t) = $8e^{-t} + e^{-0.875t}(4\cos(0.5995t) - 5.838\sin(0.5995t))$ V; v1(1 s) = 2.947 V; v2(t) = $24e^{-t} - e^{-0.875t}(24\cos(0.5995t) - 5.004\sin(0.5995t))$ V; v2(1 s) = 1.746 V

Dos nodos en s: Is = V1 + (V1 − V2)/(4s) y (V1 − V2)/(4s) = V2/2 + s·V2/3.

??? example "Código del problema 16.22"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap16/problemas/problema_16_22.cir"
        ```

    === "Python"

        ```python title="problema_16_22.py"
        --8<-- "src/course/respuestas/cap16/problemas/problema_16_22.py"
        ```

    === "Octave"

        ```matlab title="problema_16_22.m"
        --8<-- "src/course/respuestas/cap16/problemas/problema_16_22.m"
        ```

</div>

<div class="problema" id="p16-23" markdown>

[![Figura 16.57 del libro](img/cap16/fig-16-57.png){ align=right width="160" loading="lazy" }](img/cap16/fig-16-57.png)

**16.23** — V(s) = $\frac{5s + 480}{s^{2} + 8s + 20}$ V·s; I(s) = $\frac{-2s^{2} - 14.75s + 80}{s(s^{2} + 8s + 20)}$ A·s; v(t) = $e^{-4t}(5\cos(2t) + 230\sin(2t))$ V; v(0.1 s) = 33.91 V; i(t) = $4 - e^{-4t}(6\cos(2t) + 11.37\sin(2t))$ A; i(0.1 s) = −1.457 A

Nodo en s: 4/s = V/10 + (V/(4s) − 2/s) + (s·V/80 − 5/80); polos −4 ± j2.

??? example "Código del problema 16.23"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap16/problemas/problema_16_23.cir"
        ```

    === "Python"

        ```python title="problema_16_23.py"
        --8<-- "src/course/respuestas/cap16/problemas/problema_16_23.py"
        ```

    === "Octave"

        ```matlab title="problema_16_23.m"
        --8<-- "src/course/respuestas/cap16/problemas/problema_16_23.m"
        ```

</div>

<div class="problema" id="p16-24" markdown>

[![Figura 16.58 del libro](img/cap16/fig-16-58.png){ align=right width="160" loading="lazy" }](img/cap16/fig-16-58.png)

**16.24** — V(s) = $\frac{12s}{s^{2} + 400}$ V·s; v(t) = $12\cos(20t)$ V; v(0.05 s) = 6.484 V; v(0.1 s) = −4.994 V

v(0) = 12 V (el capacitor estaba conectado a la fuente); LC sin pérdidas: V = 12s/(s² + 400). *Nota: Se supone que el inductor no lleva corriente antes de la conmutación (estaba desconectado).*

??? example "Código del problema 16.24"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap16/problemas/problema_16_24.cir"
        ```

    === "Python"

        ```python title="problema_16_24.py"
        --8<-- "src/course/respuestas/cap16/problemas/problema_16_24.py"
        ```

    === "Octave"

        ```matlab title="problema_16_24.m"
        --8<-- "src/course/respuestas/cap16/problemas/problema_16_24.m"
        ```

</div>

<div class="problema" id="p16-25" markdown>

[![Figura 16.59 del libro](img/cap16/fig-16-59.png){ align=right width="160" loading="lazy" }](img/cap16/fig-16-59.png)

**16.25** — V(s) = $\frac{2s^{3} + 12s^{2} + 50s + 192}{(s + 3)^{2}(s^{2} + 16)}$ V·s; v(t) = $2.202e^{-3t} + 3.84te^{-3t} - 0.2016\cos(4t) + 0.6912\sin(4t)$ V; v(0.5 s) = 1.632 V; v(2 s) = 0.7377 V

Lazo: I = (Vs − 2/s)/(6 + s + 9/s), V = 9I/s + 2/s; polo doble en −3 y par ±j4. *Nota: Se supone el inductor sin corriente en t = 0 (la llave estaba abierta).*

??? example "Código del problema 16.25"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap16/problemas/problema_16_25.cir"
        ```

    === "Python"

        ```python title="problema_16_25.py"
        --8<-- "src/course/respuestas/cap16/problemas/problema_16_25.py"
        ```

    === "Octave"

        ```matlab title="problema_16_25.m"
        --8<-- "src/course/respuestas/cap16/problemas/problema_16_25.m"
        ```

</div>

<div class="problema" id="p16-26" markdown>

[![Figura 16.60 del libro](img/cap16/fig-16-60.png){ align=right width="160" loading="lazy" }](img/cap16/fig-16-60.png)

**16.26** — Vo(s) = $-\frac{3}{(s + 2)(s + 5)}$ V·s; vo(t) = $-e^{-2t} + e^{-5t}$ V; vo(0.2 s) = −0.3024 V; vo(1 s) = −0.1286 V

Vo/Vs = −Zf/R1 = −1/(s + 2), con Zf = 10 kΩ ∥ 1/(50 µF·s). *Nota: Amplificador operacional ideal y capacitor descargado.*

??? example "Código del problema 16.26"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap16/problemas/problema_16_26.cir"
        ```

    === "Python"

        ```python title="problema_16_26.py"
        --8<-- "src/course/respuestas/cap16/problemas/problema_16_26.py"
        ```

    === "Octave"

        ```matlab title="problema_16_26.m"
        --8<-- "src/course/respuestas/cap16/problemas/problema_16_26.m"
        ```

</div>

<div class="problema" id="p16-27" markdown>

[![Figura 16.61 del libro](img/cap16/fig-16-61.png){ align=right width="160" loading="lazy" }](img/cap16/fig-16-61.png)

**16.27** — I1(s) = $\frac{6.667s + 6.667}{(s + 0.1315)(s + 2.535)(s + 3)}$ A·s; I2(s) = $\frac{-3.333s + 3.333}{(s + 0.1315)(s + 2.535)(s + 3)}$ A·s; i1(t) = $0.8397e^{-0.1315t} + 9.16e^{-2.535t} - 10e^{-3t}$ A; i1(0.5 s) = 1.134 A; i2(t) = $0.547e^{-0.1315t} - 10.55e^{-2.535t} + 10e^{-3t}$ A; i2(0.5 s) = −0.2256 A

Mallas en s con i1 e i2 entrando por los puntos: Vs = 2sI1 + sI2 + (I1 − I2) y 0 = −(I1 − I2) + 2sI2 + sI1 + I2. *Nota: Sin energía inicial.*

??? example "Código del problema 16.27"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap16/problemas/problema_16_27.cir"
        ```

    === "Python"

        ```python title="problema_16_27.py"
        --8<-- "src/course/respuestas/cap16/problemas/problema_16_27.py"
        ```

    === "Octave"

        ```matlab title="problema_16_27.m"
        --8<-- "src/course/respuestas/cap16/problemas/problema_16_27.m"
        ```

</div>

<div class="problema" id="p16-28" markdown>

[![Figura 16.62 del libro](img/cap16/fig-16-62.png){ align=right width="160" loading="lazy" }](img/cap16/fig-16-62.png)

**16.28** — Vo(s) = $-\frac{12}{(s + 0.4384)(s + 4.562)}$ V·s; vo(t) = $-2.91e^{-0.4384t} + 2.91e^{-4.562t}$ V; vo(0.5 s) = −2.04 V; vo(2 s) = −1.211 V

Mallas en s con la inductancia mutua (los puntos en extremos opuestos de las bobinas, abajo en el primario y arriba en el secundario). *Nota: Sin energía inicial.*

??? example "Código del problema 16.28"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap16/problemas/problema_16_28.cir"
        ```

    === "Python"

        ```python title="problema_16_28.py"
        --8<-- "src/course/respuestas/cap16/problemas/problema_16_28.py"
        ```

    === "Octave"

        ```matlab title="problema_16_28.m"
        --8<-- "src/course/respuestas/cap16/problemas/problema_16_28.m"
        ```

</div>

<div class="problema" id="p16-29" markdown>

[![Figura 16.63 del libro](img/cap16/fig-16-63.png){ align=right width="160" loading="lazy" }](img/cap16/fig-16-63.png)

**16.29** — Io(s) = $\frac{10s + 5}{(s + 1)(s + 1.5)}$ A·s; io(t) = $-10e^{-t} + 20e^{-1.5t}$ A; io(0.5 s) = 3.382 A; io(1 s) = 0.7838 A

La carga reflejada al primario es (8 ∥ 4/s)/n² = 2/(2s + 1); Io = Vs/(1 + 2/(2s + 1)). *Nota: Capacitor descargado en t = 0.*

??? example "Código del problema 16.29"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap16/problemas/problema_16_29.cir"
        ```

    === "Python"

        ```python title="problema_16_29.py"
        --8<-- "src/course/respuestas/cap16/problemas/problema_16_29.py"
        ```

    === "Octave"

        ```matlab title="problema_16_29.m"
        --8<-- "src/course/respuestas/cap16/problemas/problema_16_29.m"
        ```

</div>

## Sección 16.4

<div class="problema" id="p16-30" markdown>

**16.30** — Y(s) = $\frac{1.333s^{2}}{(s + 0.3333)^{2}}$; y(t) = $1.333\delta(t) - 0.8889e^{-0.3333t} + 0.1481te^{-0.3333t}$; y(1 s) = −0.5308; y(3 s) = −0.1635

Y = H·X = (4/3)s²/(s + 1/3)²; la división deja una constante, que es un impulso, y el resto se invierte con el polo doble. *Nota: La salida lleva el impulso 1.333δ(t) en el origen; los valores numéricos son de la parte regular.*

??? example "Código del problema 16.30"

    === "Python"

        ```python title="problema_16_30.py"
        --8<-- "src/course/respuestas/cap16/problemas/problema_16_30.py"
        ```

    === "Octave"

        ```matlab title="problema_16_30.m"
        --8<-- "src/course/respuestas/cap16/problemas/problema_16_30.m"
        ```

</div>

<div class="problema" id="p16-31" markdown>

**16.31** — H(s) = $\frac{10s^{2}}{s^{2} + 4}$

La entrada es 1/s, así que H = Y/X = s·10s/(s² + 4).

??? example "Código del problema 16.31"

    === "Python"

        ```python title="problema_16_31.py"
        --8<-- "src/course/respuestas/cap16/problemas/problema_16_31.py"
        ```

    === "Octave"

        ```matlab title="problema_16_31.m"
        --8<-- "src/course/respuestas/cap16/problemas/problema_16_31.m"
        ```

</div>

<div class="problema" id="p16-32" markdown>

**16.32** — a) Y(s) = $\frac{s + 3}{s(s^{2} + 4s + 5)}$; a) y(t) = $0.6 - e^{-2t}(0.6\cos(t) + 0.2\sin(t))$; a) y(1 s) = 0.5334; b) Y(s) = $\frac{6s + 18}{(s + 2)^{2}(s^{2} + 4s + 5)}$; b) y(t) = $6e^{-2t} + 6te^{-2t} - e^{-2t}(6\cos(t) + 6\sin(t))$; b) y(1 s) = 0.502

Y = H·X con X = 1/s y X = 6/(s + 2)²; fracciones parciales con el par −2 ± j y el polo doble −2.

??? example "Código del problema 16.32"

    === "Python"

        ```python title="problema_16_32.py"
        --8<-- "src/course/respuestas/cap16/problemas/problema_16_32.py"
        ```

    === "Octave"

        ```matlab title="problema_16_32.m"
        --8<-- "src/course/respuestas/cap16/problemas/problema_16_32.m"
        ```

</div>

<div class="problema" id="p16-33" markdown>

**16.33** — H(s) = $\frac{2.5s^{3} + 8s^{2} + 90s + 240}{(s + 3)(s^{2} + 4s + 20)}$

Y(s) = 4/s + 0.5/(s + 3) − (2s + 16)/(s² + 4s + 20) (el seno se escribe con s + 2 desplazado); H = s·Y. *Nota: H(∞) = y(0+) = 2.5 y H(0) = y(∞) = 4, como pide la respuesta dada.*

??? example "Código del problema 16.33"

    === "Python"

        ```python title="problema_16_33.py"
        --8<-- "src/course/respuestas/cap16/problemas/problema_16_33.py"
        ```

    === "Octave"

        ```matlab title="problema_16_33.m"
        --8<-- "src/course/respuestas/cap16/problemas/problema_16_33.m"
        ```

</div>

<div class="problema" id="p16-34" markdown>

[![Figura 16.64 del libro](img/cap16/fig-16-64.png){ align=right width="160" loading="lazy" }](img/cap16/fig-16-64.png)

**16.34** — H(s) = $\frac{10}{s^{2} + 4.5s + 15}$

Divisor de tensión: H = Zp/(2 + s + Zp), Zp = 4 ∥ 10/s = 4/(1 + 0.4s).

??? example "Código del problema 16.34"

    === "Python"

        ```python title="problema_16_34.py"
        --8<-- "src/course/respuestas/cap16/problemas/problema_16_34.py"
        ```

    === "Octave"

        ```matlab title="problema_16_34.m"
        --8<-- "src/course/respuestas/cap16/problemas/problema_16_34.m"
        ```

</div>

<div class="problema" id="p16-35" markdown>

[![Figura 16.65 del libro](img/cap16/fig-16-65.png){ align=right width="160" loading="lazy" }](img/cap16/fig-16-65.png)

**16.35** — H(s) = $\frac{3s}{(s + 0.2417)(s + 2.758)}$

Nodo m: i + 2i = Vm/(s + 3), con i = 0.5s(Vs − Vm); Vo = 3Vm/(s + 3).

??? example "Código del problema 16.35"

    === "Python"

        ```python title="problema_16_35.py"
        --8<-- "src/course/respuestas/cap16/problemas/problema_16_35.py"
        ```

    === "Octave"

        ```matlab title="problema_16_35.m"
        --8<-- "src/course/respuestas/cap16/problemas/problema_16_35.m"
        ```

</div>

<div class="problema" id="p16-36" markdown>

**16.36** — h(t) = $5e^{-t} - 3e^{-2t} + 6e^{-4t}$; h(0.5 s) = 2.741; h(1 s) = 1.543

h(t) = L⁻¹{H(s)}, término por término: 1/(s + a) ⇔ e^(−at).

??? example "Código del problema 16.36"

    === "Python"

        ```python title="problema_16_36.py"
        --8<-- "src/course/respuestas/cap16/problemas/problema_16_36.py"
        ```

    === "Octave"

        ```matlab title="problema_16_36.m"
        --8<-- "src/course/respuestas/cap16/problemas/problema_16_36.m"
        ```

</div>

<div class="problema" id="p16-37" markdown>

[![Figura 16.66 del libro](img/cap16/fig-16-66.png){ align=right width="160" loading="lazy" }](img/cap16/fig-16-66.png)

**16.37** — a) I1/Vs = $\frac{0.3333s^{2} - 1}{(s - 1.431)(s + 2.097)}$ S; b) I2/Vx = $-\frac{1.5}{s}$ S

I2 = (Vx − 4Vx)/(2s) da b) directamente; el nodo x con esa I2 da Vx y luego I1 = (Vs − Vx)/3. *Nota: La red es inestable: I1/Vs tiene un polo en s = +1.43.*

??? example "Código del problema 16.37"

    === "Python"

        ```python title="problema_16_37.py"
        --8<-- "src/course/respuestas/cap16/problemas/problema_16_37.py"
        ```

    === "Octave"

        ```matlab title="problema_16_37.m"
        --8<-- "src/course/respuestas/cap16/problemas/problema_16_37.m"
        ```

</div>

<div class="problema" id="p16-38" markdown>

[![Figura 16.67 del libro](img/cap16/fig-16-67.png){ align=right width="160" loading="lazy" }](img/cap16/fig-16-67.png)

**16.38** — a) H1(s) = $\frac{1}{(s + 1)(s^{2} + s + 2)}$; b) H2(s) = $\frac{1}{(s + 0.5698)(s^{2} + 0.4302s + 1.755)}$ Ω; c) H3(s) = $\frac{1}{(s + 0.5698)(s^{2} + 0.4302s + 1.755)}$; d) H4(s) = $\frac{1}{(s + 1)(s^{2} + s + 2)}$ S

Reducción de la escalera: Va/Vs = (s² + s + 1)/(s³ + 2s² + 3s + 2) y Vo/Va = 1/(s² + s + 1); Is = Vs·Ya/(1 + Ya). Como Io = Vo/1 Ω, H3 = H2 y H4 = H1 en valor.

??? example "Código del problema 16.38"

    === "Python"

        ```python title="problema_16_38.py"
        --8<-- "src/course/respuestas/cap16/problemas/problema_16_38.py"
        ```

    === "Octave"

        ```matlab title="problema_16_38.m"
        --8<-- "src/course/respuestas/cap16/problemas/problema_16_38.m"
        ```

</div>

<div class="problema" id="p16-39" markdown>

[![Figura 16.68 del libro](img/cap16/fig-16-68.png){ align=right width="160" loading="lazy" }](img/cap16/fig-16-68.png)

**16.39** — H(s) = $1 + sRC$

Ganancia no inversora 1 + Zf/Zg con Zf = R (de la salida a la entrada −) y Zg = 1/(sC).

??? example "Código del problema 16.39"

    === "Python"

        ```python title="problema_16_39.py"
        --8<-- "src/course/respuestas/cap16/problemas/problema_16_39.py"
        ```

    === "Octave"

        ```matlab title="problema_16_39.m"
        --8<-- "src/course/respuestas/cap16/problemas/problema_16_39.m"
        ```

</div>

<div class="problema" id="p16-40" markdown>

[![Figura 16.69 del libro](img/cap16/fig-16-69.png){ align=right width="160" loading="lazy" }](img/cap16/fig-16-69.png)

**16.40** — H(s) = $\frac{R}{R + sL}$; a) h(t) = $\frac{R}{L}e^{-Rt/L}$ 1/s; b) y(t) = $1 - e^{-Rt/L}$

Divisor de tensión H = R/(R + sL) = (R/L)/(s + R/L); la respuesta al escalón es la inversa de H/s.

??? example "Código del problema 16.40"

    === "Python"

        ```python title="problema_16_40.py"
        --8<-- "src/course/respuestas/cap16/problemas/problema_16_40.py"
        ```

    === "Octave"

        ```matlab title="problema_16_40.m"
        --8<-- "src/course/respuestas/cap16/problemas/problema_16_40.m"
        ```

</div>

<div class="problema" id="p16-41" markdown>

**16.41** — IL(s) = $\frac{-2s + 6}{(s + 1)(s + 4)}$ A·s; iL(t) = $2.667e^{-t} - 4.667e^{-4t}$ A; iL(0.5 s) = 0.9859 A; iL(1 s) = 0.8955 A

Is = V/4 + IL con V = s·IL − L·iL(0) = s·IL + 2: IL = (6 − 2s)/((s + 1)(s + 4)).

??? example "Código del problema 16.41"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap16/problemas/problema_16_41.cir"
        ```

    === "Python"

        ```python title="problema_16_41.py"
        --8<-- "src/course/respuestas/cap16/problemas/problema_16_41.py"
        ```

    === "Octave"

        ```matlab title="problema_16_41.m"
        --8<-- "src/course/respuestas/cap16/problemas/problema_16_41.m"
        ```

</div>

<div class="problema" id="p16-42" markdown>

**16.42** — h(t) = $3e^{-t} - 3e^{-2t} - 2te^{-2t}$; h(0.5 s) = 0.3481; h(1 s) = 0.427

Fracciones parciales: 3/(s + 1) − 3/(s + 2) − 2/(s + 2)²; 1/(s + a)² ⇔ te^(−at).

??? example "Código del problema 16.42"

    === "Python"

        ```python title="problema_16_42.py"
        --8<-- "src/course/respuestas/cap16/problemas/problema_16_42.py"
        ```

    === "Octave"

        ```matlab title="problema_16_42.m"
        --8<-- "src/course/respuestas/cap16/problemas/problema_16_42.m"
        ```

</div>

## Sección 16.5

<div class="problema" id="p16-43" markdown>

**16.43** — A = $\begin{bmatrix}0 & 1 \\ -1 & -1\end{bmatrix}$; B = $\begin{bmatrix}0 \\ 1\end{bmatrix}$; C = $\begin{bmatrix}0 & 1\end{bmatrix}$; D = $\begin{bmatrix}0\end{bmatrix}$; autovalores = −0.5 ± j0.866; i(t) = $1.155e^{-0.5t}\sin(0.866t)$ A; i(1 s) = 0.5335 A

x1 = vC, x2 = i: dvC/dt = i/C y di/dt = (vs − Ri − vC)/L, con R = 1 Ω, L = 1 H, C = 1 F; y = i.

??? example "Código del problema 16.43"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap16/problemas/problema_16_43.cir"
        ```

    === "Python"

        ```python title="problema_16_43.py"
        --8<-- "src/course/respuestas/cap16/problemas/problema_16_43.py"
        ```

    === "Octave"

        ```matlab title="problema_16_43.m"
        --8<-- "src/course/respuestas/cap16/problemas/problema_16_43.m"
        ```

</div>

<div class="problema" id="p16-44" markdown>

**16.44** — A = $\begin{bmatrix}-1.333 & -0.3333 \\ 2.667 & -1.333\end{bmatrix}$; B = $\begin{bmatrix}1 \\ 0\end{bmatrix}$; C = $\begin{bmatrix}1.333 & 0.3333\end{bmatrix}$; D = $\begin{bmatrix}0\end{bmatrix}$; autovalores = −1.333 ± j0.9428; vx(t) = $4 - 4e^{-1.333t}\cos(0.9428t)$ V; vx(0.5 s) = 2.17 V

x1 = iL, x2 = vC (+ del lado de x). Nodo x: iL = vx/2 + (vx − vC)/4, así vx = (4iL + vC)/3; diL/dt = vs − vx y dvC/dt = 8·(vx − vC)/4. *Nota: vx(t) es la respuesta a vs = 4u(t), la misma de 16.2.*

??? example "Código del problema 16.44"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap16/problemas/problema_16_44.cir"
        ```

    === "Python"

        ```python title="problema_16_44.py"
        --8<-- "src/course/respuestas/cap16/problemas/problema_16_44.py"
        ```

    === "Octave"

        ```matlab title="problema_16_44.m"
        --8<-- "src/course/respuestas/cap16/problemas/problema_16_44.m"
        ```

</div>

<div class="problema" id="p16-45" markdown>

[![Figura 16.70 del libro](img/cap16/fig-16-70.png){ align=right width="160" loading="lazy" }](img/cap16/fig-16-70.png)

**16.45** — A = $\begin{bmatrix}-2 & 4 \\ -1 & 0\end{bmatrix}$; B = $\begin{bmatrix}2 & 0 \\ 1 & -1\end{bmatrix}$; C = $\begin{bmatrix}-1 & 0\end{bmatrix}$; D = $\begin{bmatrix}1 & 0\end{bmatrix}$; autovalores = −1 ± j1.732; Vo/V1 = $\frac{s^{2}}{s^{2} + 2s + 4}$; Vo/V2 = $\frac{4}{s^{2} + 2s + 4}$

x1 = vC (+ del lado de v1), x2 = iL (del nodo o hacia v2); vo = v1 − vC; nodo o: C·dvC/dt = vo/2 + iL; L·diL/dt = vo − v2; entradas z = [v1, v2].

??? example "Código del problema 16.45"

    === "Python"

        ```python title="problema_16_45.py"
        --8<-- "src/course/respuestas/cap16/problemas/problema_16_45.py"
        ```

    === "Octave"

        ```matlab title="problema_16_45.m"
        --8<-- "src/course/respuestas/cap16/problemas/problema_16_45.m"
        ```

</div>

<div class="problema" id="p16-46" markdown>

[![Figura 16.71 del libro](img/cap16/fig-16-71.png){ align=right width="160" loading="lazy" }](img/cap16/fig-16-71.png)

**16.46** — A = $\begin{bmatrix}0 & -1 \\ 0.5 & -0.125\end{bmatrix}$; B = $\begin{bmatrix}1 & 0 \\ 0 & 0.5\end{bmatrix}$; C = $\begin{bmatrix}0 & 1\end{bmatrix}$; D = $\begin{bmatrix}0 & 0\end{bmatrix}$; autovalores = −0.0625 ± j0.7043; Vo/Vs = $\frac{0.5}{s^{2} + 0.125s + 0.5}$; Vo/Is = $\frac{0.5s}{s^{2} + 0.125s + 0.5}$ Ω

x1 = iL, x2 = vo: diL/dt = vs − vo; 2·dvo/dt = iL − vo/4 + is; entradas z = [vs, is].

??? example "Código del problema 16.46"

    === "Python"

        ```python title="problema_16_46.py"
        --8<-- "src/course/respuestas/cap16/problemas/problema_16_46.py"
        ```

    === "Octave"

        ```matlab title="problema_16_46.m"
        --8<-- "src/course/respuestas/cap16/problemas/problema_16_46.m"
        ```

</div>

<div class="problema" id="p16-47" markdown>

[![Figura 16.72 del libro](img/cap16/fig-16-72.png){ align=right width="160" loading="lazy" }](img/cap16/fig-16-72.png)

**16.47** — A = $\begin{bmatrix}-2 & 4 \\ -1 & 0\end{bmatrix}$; B = $\begin{bmatrix}2 & 0 \\ 1 & -1\end{bmatrix}$; C = $\begin{bmatrix}-0.5 & 1 \\ 0 & 1\end{bmatrix}$; D = $\begin{bmatrix}0.5 & 0 \\ 0 & 0\end{bmatrix}$; autovalores = −1 ± j1.732

El mismo estado de 16.45 (x1 = vC, x2 = iL = i2); i1 = vo/2 + iL = (v1 − vC)/2 + iL; salidas y = [i1, i2] y entradas z = [v1, v2]. *Nota: La figura no dice qué salidas se piden; se toman las corrientes i1 e i2 que rotula.*

??? example "Código del problema 16.47"

    === "Python"

        ```python title="problema_16_47.py"
        --8<-- "src/course/respuestas/cap16/problemas/problema_16_47.py"
        ```

    === "Octave"

        ```matlab title="problema_16_47.m"
        --8<-- "src/course/respuestas/cap16/problemas/problema_16_47.m"
        ```

</div>

<div class="problema" id="p16-48" markdown>

**16.48** — A = $\begin{bmatrix}0 & 1 \\ -3 & -4\end{bmatrix}$; B = $\begin{bmatrix}0 \\ 1\end{bmatrix}$; C = $\begin{bmatrix}1 & 0\end{bmatrix}$; D = $\begin{bmatrix}0\end{bmatrix}$; autovalores = −3, −1

x1 = y, x2 = dy/dt: dx1/dt = x2, dx2/dt = −3x1 − 4x2 + z; y = x1.

??? example "Código del problema 16.48"

    === "Python"

        ```python title="problema_16_48.py"
        --8<-- "src/course/respuestas/cap16/problemas/problema_16_48.py"
        ```

    === "Octave"

        ```matlab title="problema_16_48.m"
        --8<-- "src/course/respuestas/cap16/problemas/problema_16_48.m"
        ```

</div>

<div class="problema" id="p16-49" markdown>

**16.49** — A = $\begin{bmatrix}0 & 1 \\ -6 & -5\end{bmatrix}$; B = $\begin{bmatrix}0 \\ 1\end{bmatrix}$; C = $\begin{bmatrix}1 & 1\end{bmatrix}$; D = $\begin{bmatrix}0\end{bmatrix}$; autovalores = −3, −2; H(s) = $\frac{s + 1}{(s + 2)(s + 3)}$

H = (s + 1)/(s² + 5s + 6); con x1″ + 5x1′ + 6x1 = z y x2 = x1′, la salida es y = x1 + x2 (forma canónica controlable). *Nota: Hay otras elecciones de estado válidas; todas dan la misma H(s).*

??? example "Código del problema 16.49"

    === "Python"

        ```python title="problema_16_49.py"
        --8<-- "src/course/respuestas/cap16/problemas/problema_16_49.py"
        ```

    === "Octave"

        ```matlab title="problema_16_49.m"
        --8<-- "src/course/respuestas/cap16/problemas/problema_16_49.m"
        ```

</div>

<div class="problema" id="p16-50" markdown>

**16.50** — A = $\begin{bmatrix}0 & 1 & 0 \\ 0 & 0 & 1 \\ -6 & -11 & -6\end{bmatrix}$; B = $\begin{bmatrix}0 \\ 0 \\ 1\end{bmatrix}$; C = $\begin{bmatrix}1 & 0 & 0\end{bmatrix}$; D = $\begin{bmatrix}0\end{bmatrix}$; autovalores = −3, −2, −1

x1 = y, x2 = y′, x3 = y″: dx3/dt = −6x1 − 11x2 − 6x3 + z; y = x1.

??? example "Código del problema 16.50"

    === "Python"

        ```python title="problema_16_50.py"
        --8<-- "src/course/respuestas/cap16/problemas/problema_16_50.py"
        ```

    === "Octave"

        ```matlab title="problema_16_50.m"
        --8<-- "src/course/respuestas/cap16/problemas/problema_16_50.m"
        ```

</div>

<div class="problema" id="p16-51" markdown>

**16.51** — H(s) = $\frac{8}{s^{2} + 4s + 8}$; autovalores = −2 ± j2; y(t) = $1 - e^{-2t}(\cos(2t) + \sin(2t))$; y(0.5 s) = 0.4917; y(1 s) = 0.9333

H = C(sI − A)⁻¹B = 8/(s² + 4s + 8); Y = H/s y fracciones parciales. *Nota: Estado inicial nulo.*

??? example "Código del problema 16.51"

    === "Python"

        ```python title="problema_16_51.py"
        --8<-- "src/course/respuestas/cap16/problemas/problema_16_51.py"
        ```

    === "Octave"

        ```matlab title="problema_16_51.m"
        --8<-- "src/course/respuestas/cap16/problemas/problema_16_51.m"
        ```

</div>

<div class="problema" id="p16-52" markdown>

**16.52** — autovalores = −3 ± j1; y1(t) = $-2.4 + e^{-3t}(4.4\cos(t) - 0.8\sin(t))$; y1(0.5 s) = −1.624; y2(t) = $-1.2 - e^{-3t}(0.8\cos(t) - 0.6\sin(t))$; y2(0.5 s) = −1.292

Las entradas son z = [1, 2]u(t): B·z = [3, 4]u(t) y D·z = [2, −2]u(t); Y = [C(sI − A)⁻¹B + D]Z. *Nota: La matriz C impresa trae un «−0», que es 0. Estado inicial nulo; tanto y1 como y2 tienen un salto en t = 0 por el término D.*

??? example "Código del problema 16.52"

    === "Python"

        ```python title="problema_16_52.py"
        --8<-- "src/course/respuestas/cap16/problemas/problema_16_52.py"
        ```

    === "Octave"

        ```matlab title="problema_16_52.m"
        --8<-- "src/course/respuestas/cap16/problemas/problema_16_52.m"
        ```

</div>

## Sección 16.6

<div class="problema" id="p16-53" markdown>

[![Figura 16.73 del libro](img/cap16/fig-16-73.png){ align=right width="160" loading="lazy" }](img/cap16/fig-16-73.png)

**16.53** — H(s) = $\frac{1/(LC)}{s^{2} + s/(RC) + 1/(LC)}$; polos = $-\frac{1}{2RC} \pm \sqrt{\frac{1}{4R^{2}C^{2}} - \frac{1}{LC}}$; condición = estable para R > 0 (con L > 0 y C > 0)

Divisor de corriente: Io/Is = (1/(sL))/(1/R + sC + 1/(sL)). Routh–Hurwitz de s² + s/(RC) + 1/(LC): la primera columna es 1, 1/(RC), 1/(LC), toda positiva si R, L, C > 0, y la parte real de los polos, −1/(2RC), es negativa. *Nota: Con R → ∞ (sin pérdidas) los polos quedan sobre el eje jω, y con R < 0 pasan al semiplano derecho.*

??? example "Código del problema 16.53"

    === "Python"

        ```python title="problema_16_53.py"
        --8<-- "src/course/respuestas/cap16/problemas/problema_16_53.py"
        ```

    === "Octave"

        ```matlab title="problema_16_53.m"
        --8<-- "src/course/respuestas/cap16/problemas/problema_16_53.m"
        ```

</div>

<div class="problema" id="p16-54" markdown>

[![Figura 16.74 del libro](img/cap16/fig-16-74.png){ align=right width="160" loading="lazy" }](img/cap16/fig-16-74.png)

**16.54** — H(s) = $\frac{3}{(s + 1)(s + 4)}$; a) h(t) = $e^{-t} - e^{-4t}$ 1/s; a) h(0.5 s) = 0.4712 1/s; a) h(1 s) = 0.3496 1/s; b) estable = sí: polos en −1 y −4, en el semiplano izquierdo

En cascada, H = H1·H2 (h = h1 ∗ h2) con H1 = 3/(s + 1) y H2 = 1/(s + 4); fracciones parciales.

??? example "Código del problema 16.54"

    === "Python"

        ```python title="problema_16_54.py"
        --8<-- "src/course/respuestas/cap16/problemas/problema_16_54.py"
        ```

    === "Octave"

        ```matlab title="problema_16_54.m"
        --8<-- "src/course/respuestas/cap16/problemas/problema_16_54.m"
        ```

</div>

<div class="problema" id="p16-55" markdown>

[![Figura 16.75 del libro](img/cap16/fig-16-75.png){ align=right width="160" loading="lazy" }](img/cap16/fig-16-75.png)

**16.55** — H(s) = $\frac{1}{s^{2}R^{2}C^{2}}$; estable = no: polo doble en s = 0; la respuesta al escalón crece como t²/(2R²C²)

Cada integrador inversor da −1/(sRC); en cascada, H = 1/(sRC)².

??? example "Código del problema 16.55"

    === "Python"

        ```python title="problema_16_55.py"
        --8<-- "src/course/respuestas/cap16/problemas/problema_16_55.py"
        ```

    === "Octave"

        ```matlab title="problema_16_55.m"
        --8<-- "src/course/respuestas/cap16/problemas/problema_16_55.m"
        ```

</div>

<div class="problema" id="p16-56" markdown>

[![Figura 16.76 del libro](img/cap16/fig-16-76.png){ align=right width="160" loading="lazy" }](img/cap16/fig-16-76.png)

**16.56** — L = 333.3 H; C = 500 µF

V2/V1 = (s/(RC))/(s² + s/(RC) + 1/(LC)); se igualan 1/(RC) = 2 y 1/(LC) = 6 con R = 1 kΩ.

??? example "Código del problema 16.56"

    === "Python"

        ```python title="problema_16_56.py"
        --8<-- "src/course/respuestas/cap16/problemas/problema_16_56.py"
        ```

    === "Octave"

        ```matlab title="problema_16_56.m"
        --8<-- "src/course/respuestas/cap16/problemas/problema_16_56.m"
        ```

</div>

<div class="problema" id="p16-57" markdown>

[![Figura 16.77 del libro](img/cap16/fig-16-77.png){ align=right width="160" loading="lazy" }](img/cap16/fig-16-77.png)

**16.57** — R1 = 100 Ω; R2 = 12.5 Ω; C2 = 20 µF

Vo/Vi = −Y1/Y2 = −(C1/C2)(s + 1/(R1C1))/(s + 1/(R2C2)); C1/C2 = 1/2, R1C1 = 1/1000 y R2C2 = 1/4000. *Nota: La figura rotula + la entrada del nodo de suma y − la de tierra; con el amplificador ideal la función de transferencia es la misma, pero el circuito tiene realimentación negativa sólo con los rótulos al revés (− en el nodo de suma), como es lo habitual.*

??? example "Código del problema 16.57"

    === "Python"

        ```python title="problema_16_57.py"
        --8<-- "src/course/respuestas/cap16/problemas/problema_16_57.py"
        ```

    === "Octave"

        ```matlab title="problema_16_57.m"
        --8<-- "src/course/respuestas/cap16/problemas/problema_16_57.m"
        ```

</div>

<div class="problema" id="p16-58" markdown>

[![Figura 16.78 del libro](img/cap16/fig-16-78.png){ align=right width="160" loading="lazy" }](img/cap16/fig-16-78.png)

**16.58** — C1 = 100 µF; C2 = 100 µF

Vo/Vs = −Y3/(Y1 + Y2) = −sC2/(sC1 + 1/R1) = −(C2/C1)·s/(s + 1/(R1C1)); C2 = C1 y R1C1 = 0.1 s.

??? example "Código del problema 16.58"

    === "Python"

        ```python title="problema_16_58.py"
        --8<-- "src/course/respuestas/cap16/problemas/problema_16_58.py"
        ```

    === "Octave"

        ```matlab title="problema_16_58.m"
        --8<-- "src/course/respuestas/cap16/problemas/problema_16_58.m"
        ```

</div>

<div class="problema" id="p16-59" markdown>

[![Figura 16.79 del libro](img/cap16/fig-16-79.png){ align=right width="160" loading="lazy" }](img/cap16/fig-16-79.png)

**16.59** — R2 = 1000 Ω; C1 = 50 nF; C2 = 20 µF

Vo/Vent = Y1Y2/(Y1Y2 + Y3(Y1 + Y2 + Y4)) = (1/(R1R2C1C2))/(s² + s(1/R1 + 1/R2)/C2 + 1/(R1R2C1C2)); se igualan 100 y 10⁶. *Nota: Hay dos ecuaciones para tres incógnitas: se eligió R2 = R1 = 1 kΩ; otras elecciones son válidas.*

??? example "Código del problema 16.59"

    === "Python"

        ```python title="problema_16_59.py"
        --8<-- "src/course/respuestas/cap16/problemas/problema_16_59.py"
        ```

    === "Octave"

        ```matlab title="problema_16_59.m"
        --8<-- "src/course/respuestas/cap16/problemas/problema_16_59.m"
        ```

</div>

## Mayor extensión

<div class="problema" id="p16-60" markdown>

[![Figura 16.80 del libro](img/cap16/fig-16-80.png){ align=right width="160" loading="lazy" }](img/cap16/fig-16-80.png)

**16.60** — a = −100 1/s; b = 400 1/s; c = $2\times 10^{4}$ 1/s²

Tierra virtual en la entrada −: Va = −sR·C2·Vo; nodo a: sC1(Vi − Va) = (Va − Vo)/R + Va/R. Vo/Vi = −(s/(RC2))/(s² + 2s/(RC1) + 1/(R²C1C2)). *Nota: La figura rotula «0.5 ΩF» el capacitor de entrada; se toma 0.5 µF (la Ω reemplaza a la µ). El coeficiente a es negativo porque el circuito invierte.*

??? example "Código del problema 16.60"

    === "Python"

        ```python title="problema_16_60.py"
        --8<-- "src/course/respuestas/cap16/problemas/problema_16_60.py"
        ```

    === "Octave"

        ```matlab title="problema_16_60.m"
        --8<-- "src/course/respuestas/cap16/problemas/problema_16_60.m"
        ```

</div>

<div class="problema" id="p16-61" markdown>

**16.61** — a) Y(s) = $\frac{0.25s + 0.25}{s + 3}$ S; b) i(t) = $0.6667 + 1.333e^{-3t}$ A; b) i(0.5 s) = 0.9642 A

Y = K(s + 1)/(s + 3) con K = Y(∞) = 0.25 S; I = Y·8/s y fracciones parciales. *Nota: i(0+) = 8 V·Y(∞) = 2 A e i(∞) = 8 V·Y(0) = 0.6667 A. Una red que la realiza: 4 Ω en serie con 8 Ω ∥ 1/8 F, porque 1/Y = 4 + 8/(s + 1).*

??? example "Código del problema 16.61"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap16/problemas/problema_16_61.cir"
        ```

    === "Python"

        ```python title="problema_16_61.py"
        --8<-- "src/course/respuestas/cap16/problemas/problema_16_61.py"
        ```

    === "Octave"

        ```matlab title="problema_16_61.m"
        --8<-- "src/course/respuestas/cap16/problemas/problema_16_61.m"
        ```

</div>

<div class="problema" id="p16-62" markdown>

[![Figura 16.81 del libro](img/cap16/fig-16-81.png){ align=right width="160" loading="lazy" }](img/cap16/fig-16-81.png)

**16.62** — Vi/Io = $sCR^{2}$ Ω; L = $CR^{2}$ H

El primer amplificador invierte (−Vi); el integrador da Vo = Vi/(sRC); Io = Vo/R = Vi/(sR²C), así que Vi/Io = sCR², la impedancia de un inductor L = CR².

??? example "Código del problema 16.62"

    === "Python"

        ```python title="problema_16_62.py"
        --8<-- "src/course/respuestas/cap16/problemas/problema_16_62.py"
        ```

    === "Octave"

        ```matlab title="problema_16_62.m"
        --8<-- "src/course/respuestas/cap16/problemas/problema_16_62.m"
        ```

</div>
