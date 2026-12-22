# Respuestas del capítulo 6: Capacitores e inductores

Respuestas de todos los problemas de fin de capítulo, calculadas con las soluciones de
`src/course/respuestas/cap06/soluciones_cap06.py` y verificadas por sus pruebas.
No provienen del apéndice de respuestas del libro.
Las magnitudes van en unidades del SI.
La caja «Código del problema» de cada problema trae su planteo en ngspice (si tiene un circuito), Python
y Octave: tres programas sueltos, que se pueden copiar y correr por separado, y que las pruebas comparan
con estas respuestas.
Los problemas desarrollados tienen además la caja «Desarrollo del problema», con el planteo, las
ecuaciones, la solución y su verificación.

## Sección 6.2

<div class="problema" id="p6-1" markdown>

**6.1** — i(t) = $10(1-3t)e^{-3t}$ A; p(t) = $20t(1-3t)e^{-6t}$ W

i = C dv/dt (regla del producto) y p = v·i.

??? note "Desarrollo del problema 6.1"

    --8<-- "src/course/respuestas/cap06/desarrollo/problema_6_1.md"

??? example "Código del problema 6.1"

    === "Python"

        ```python title="problema_6_1.py"
        --8<-- "src/course/respuestas/cap06/problemas/problema_6_1.py"
        ```

    === "Octave"

        ```matlab title="problema_6_1.m"
        --8<-- "src/course/respuestas/cap06/problemas/problema_6_1.m"
        ```

</div>

<div class="problema" id="p6-2" markdown>

**6.2** — v(t) = $1000\cos 377t$ V; i(t) = $-7.54\sin 377t$ A

v = √(2w/C) y luego i = C dv/dt. *Nota: La energía no fija el signo de v: con v = −1000 cos 377t V la corriente cambia de signo.*

??? note "Desarrollo del problema 6.2"

    --8<-- "src/course/respuestas/cap06/desarrollo/problema_6_2.md"

??? example "Código del problema 6.2"

    === "Python"

        ```python title="problema_6_2.py"
        --8<-- "src/course/respuestas/cap06/problemas/problema_6_2.py"
        ```

    === "Octave"

        ```matlab title="problema_6_2.m"
        --8<-- "src/course/respuestas/cap06/problemas/problema_6_2.m"
        ```

</div>

<div class="problema" id="p6-3" markdown>

**6.3** — i media = 0.48 A

i media = C·Δv/Δt.

??? note "Desarrollo del problema 6.3"

    --8<-- "src/course/respuestas/cap06/desarrollo/problema_6_3.md"

??? example "Código del problema 6.3"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap06/problemas/problema_6_3.cir"
        ```

    === "Python"

        ```python title="problema_6_3.py"
        --8<-- "src/course/respuestas/cap06/problemas/problema_6_3.py"
        ```

    === "Octave"

        ```matlab title="problema_6_3.m"
        --8<-- "src/course/respuestas/cap06/problemas/problema_6_3.m"
        ```

</div>

<div class="problema" id="p6-4" markdown>

**6.4** — v(t) = $1.75-0.75\cos 4t$ V

v(t) = v(0) + (1/C)∫₀ᵗ i dτ.

??? note "Desarrollo del problema 6.4"

    --8<-- "src/course/respuestas/cap06/desarrollo/problema_6_4.md"

??? example "Código del problema 6.4"

    === "Python"

        ```python title="problema_6_4.py"
        --8<-- "src/course/respuestas/cap06/problemas/problema_6_4.py"
        ```

    === "Octave"

        ```matlab title="problema_6_4.m"
        --8<-- "src/course/respuestas/cap06/problemas/problema_6_4.m"
        ```

</div>

<div class="problema" id="p6-5" markdown>

[![Figura 6.45 del libro](img/cap06/fig-6-45.png){ align=right width="160" loading="lazy" }](img/cap06/fig-6-45.png)

**6.5** — i(t) = 20 en 0 < t < 2 ms; −20 en 2 < t < 6 ms; 20 en 6 < t < 8 ms mA

i = C dv/dt con la pendiente de cada tramo.

??? note "Desarrollo del problema 6.5"

    --8<-- "src/course/respuestas/cap06/desarrollo/problema_6_5.md"

??? example "Código del problema 6.5"

    === "Python"

        ```python title="problema_6_5.py"
        --8<-- "src/course/respuestas/cap06/problemas/problema_6_5.py"
        ```

    === "Octave"

        ```matlab title="problema_6_5.m"
        --8<-- "src/course/respuestas/cap06/problemas/problema_6_5.m"
        ```

</div>

<div class="problema" id="p6-6" markdown>

[![Figura 6.46 del libro](img/cap06/fig-6-46.png){ align=right width="160" loading="lazy" }](img/cap06/fig-6-46.png)

**6.6** — i(t) = 150 en 0 < t < 2 ms; 0 en 2 < t < 4 ms; −150 en 4 < t < 8 ms; 0 en 8 < t < 10 ms; 150 en 10 < t < 12 ms mA

i = C dv/dt con la pendiente de cada tramo.

??? note "Desarrollo del problema 6.6"

    --8<-- "src/course/respuestas/cap06/desarrollo/problema_6_6.md"

??? example "Código del problema 6.6"

    === "Python"

        ```python title="problema_6_6.py"
        --8<-- "src/course/respuestas/cap06/problemas/problema_6_6.py"
        ```

    === "Octave"

        ```matlab title="problema_6_6.m"
        --8<-- "src/course/respuestas/cap06/problemas/problema_6_6.m"
        ```

</div>

<div class="problema" id="p6-7" markdown>

**6.7** — v(t) = $10+0.04t^2$ V

v(t) = v(0) + (1/C)∫₀ᵗ i dτ = 10 + 4×10⁻³ t²/(2·0.05).

??? note "Desarrollo del problema 6.7"

    --8<-- "src/course/respuestas/cap06/desarrollo/problema_6_7.md"

??? example "Código del problema 6.7"

    === "Python"

        ```python title="problema_6_7.py"
        --8<-- "src/course/respuestas/cap06/problemas/problema_6_7.py"
        ```

    === "Octave"

        ```matlab title="problema_6_7.m"
        --8<-- "src/course/respuestas/cap06/problemas/problema_6_7.m"
        ```

</div>

<div class="problema" id="p6-8" markdown>

**6.8** — a) A = 61 V; a) B = −11 V; b) w(0) = 5 J; c) i(t) = $-24.4e^{-100t}+26.4e^{-600t}$ A

Continuidad de v en t = 0 e i(0) = C dv/dt(0); w = Cv²/2; i = C dv/dt.

??? note "Desarrollo del problema 6.8"

    --8<-- "src/course/respuestas/cap06/desarrollo/problema_6_8.md"

??? example "Código del problema 6.8"

    === "Python"

        ```python title="problema_6_8.py"
        --8<-- "src/course/respuestas/cap06/problemas/problema_6_8.py"
        ```

    === "Octave"

        ```matlab title="problema_6_8.m"
        --8<-- "src/course/respuestas/cap06/problemas/problema_6_8.m"
        ```

</div>

<div class="problema" id="p6-9" markdown>

**6.9** — v(2 s) = 13.62 V; p(2 s) = 70.68 W

v = (1/C)∫₀ᵗ i dτ y p = v·i.

??? note "Desarrollo del problema 6.9"

    --8<-- "src/course/respuestas/cap06/desarrollo/problema_6_9.md"

??? example "Código del problema 6.9"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap06/problemas/problema_6_9.cir"
        ```

    === "Python"

        ```python title="problema_6_9.py"
        --8<-- "src/course/respuestas/cap06/problemas/problema_6_9.py"
        ```

    === "Octave"

        ```matlab title="problema_6_9.m"
        --8<-- "src/course/respuestas/cap06/problemas/problema_6_9.m"
        ```

</div>

<div class="problema" id="p6-10" markdown>

[![Figura 6.47 del libro](img/cap06/fig-6-47.png){ align=right width="160" loading="lazy" }](img/cap06/fig-6-47.png)

**6.10** — i(t) = 32 en 0 < t < 1 µs; 0 en 1 < t < 3 µs; −32 en 3 < t < 4 µs kA

i = C dv/dt con la pendiente de cada tramo (16 V/µs). *Nota: Las corrientes de 32 kA resultan de rampas de microsegundos sobre 2 mF; el dato es el impreso.*

??? note "Desarrollo del problema 6.10"

    --8<-- "src/course/respuestas/cap06/desarrollo/problema_6_10.md"

??? example "Código del problema 6.10"

    === "Python"

        ```python title="problema_6_10.py"
        --8<-- "src/course/respuestas/cap06/problemas/problema_6_10.py"
        ```

    === "Octave"

        ```matlab title="problema_6_10.m"
        --8<-- "src/course/respuestas/cap06/problemas/problema_6_10.m"
        ```

</div>

<div class="problema" id="p6-11" markdown>

[![Figura 6.48 del libro](img/cap06/fig-6-48.png){ align=right width="160" loading="lazy" }](img/cap06/fig-6-48.png)

**6.11** — v(t) = rectas entre v(0 s) = 10 V; v(2 s) = 17.5 V; v(4 s) = 12.5 V; v(6 s) = 12.5 V; v(8 s) = 17.5 V; constante después; pendientes = 3.75, −2.5, 0, 2.5 V/s

v(t) = v(0) + (1/C)∫₀ᵗ i dτ por tramos (pendiente i/C).

??? note "Desarrollo del problema 6.11"

    --8<-- "src/course/respuestas/cap06/desarrollo/problema_6_11.md"

??? example "Código del problema 6.11"

    === "Python"

        ```python title="problema_6_11.py"
        --8<-- "src/course/respuestas/cap06/problemas/problema_6_11.py"
        ```

    === "Octave"

        ```matlab title="problema_6_11.m"
        --8<-- "src/course/respuestas/cap06/problemas/problema_6_11.m"
        ```

</div>

<div class="problema" id="p6-12" markdown>

[![Esquema del problema 6.12](img/cap06/esquema-problema-6-12.png){ align=right width="160" loading="lazy" }](img/cap06/esquema-problema-6-12.png)

**6.12** — p(t) = $-7197e^{-4000t}$ W

p = v(C dv/dt + v/R). *Nota: Con 100 mF el capacitor domina y la combinación entrega energía (p < 0). Si el dato fuera 100 µF, p = −4.2e^(−4000t) W.*

??? note "Desarrollo del problema 6.12"

    --8<-- "src/course/respuestas/cap06/desarrollo/problema_6_12.md"

??? example "Código del problema 6.12"

    === "Python"

        ```python title="problema_6_12.py"
        --8<-- "src/course/respuestas/cap06/problemas/problema_6_12.py"
        ```

    === "Octave"

        ```matlab title="problema_6_12.m"
        --8<-- "src/course/respuestas/cap06/problemas/problema_6_12.m"
        ```

</div>

<div class="problema" id="p6-13" markdown>

[![Figura 6.49 del libro](img/cap06/fig-6-49.png){ align=right width="160" loading="lazy" }](img/cap06/fig-6-49.png)

**6.13** — v1 = 30 V; v2 = 40 V

Capacitores abiertos en cd: una sola malla de 60 Ω y divisor de tensión.

??? note "Desarrollo del problema 6.13"

    --8<-- "src/course/respuestas/cap06/desarrollo/problema_6_13.md"

??? example "Código del problema 6.13"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap06/problemas/problema_6_13.cir"
        ```

    === "Python"

        ```python title="problema_6_13.py"
        --8<-- "src/course/respuestas/cap06/problemas/problema_6_13.py"
        ```

    === "Octave"

        ```matlab title="problema_6_13.m"
        --8<-- "src/course/respuestas/cap06/problemas/problema_6_13.m"
        ```

</div>

## Sección 6.3

<div class="problema" id="p6-14" markdown>

[![Esquema del problema 6.14](img/cap06/esquema-problema-6-14.png){ align=right width="160" loading="lazy" }](img/cap06/esquema-problema-6-14.png)

**6.14** — Ceq = 36 pF

Cada rama serie (producto sobre suma) y luego las dos en paralelo (suma).

??? note "Desarrollo del problema 6.14"

    --8<-- "src/course/respuestas/cap06/desarrollo/problema_6_14.md"

??? example "Código del problema 6.14"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap06/problemas/problema_6_14.cir"
        ```

    === "Python"

        ```python title="problema_6_14.py"
        --8<-- "src/course/respuestas/cap06/problemas/problema_6_14.py"
        ```

    === "Octave"

        ```matlab title="problema_6_14.m"
        --8<-- "src/course/respuestas/cap06/problemas/problema_6_14.m"
        ```

</div>

<div class="problema" id="p6-15" markdown>

[![Esquema del problema 6.15](img/cap06/esquema-problema-6-15.png){ align=right width="160" loading="lazy" }](img/cap06/esquema-problema-6-15.png)

**6.15** — a) w 20 µF = 100 mJ; a) w 30 µF = 150 mJ; b) w 20 µF = 36 mJ; b) w 30 µF = 24 mJ

w = Cv²/2 en paralelo; en serie, carga común q = Ceq·V y w = q²/(2C).

??? note "Desarrollo del problema 6.15"

    --8<-- "src/course/respuestas/cap06/desarrollo/problema_6_15.md"

??? example "Código del problema 6.15"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap06/problemas/problema_6_15.cir"
        ```

    === "Python"

        ```python title="problema_6_15.py"
        --8<-- "src/course/respuestas/cap06/problemas/problema_6_15.py"
        ```

    === "Octave"

        ```matlab title="problema_6_15.m"
        --8<-- "src/course/respuestas/cap06/problemas/problema_6_15.m"
        ```

</div>

<div class="problema" id="p6-16" markdown>

[![Figura 6.50 del libro](img/cap06/fig-6-50.png){ align=right width="160" loading="lazy" }](img/cap06/fig-6-50.png)

**6.16** — C = 20 µF

Se despeja C de 14 + C·80/(C + 80) = 30.

??? note "Desarrollo del problema 6.16"

    --8<-- "src/course/respuestas/cap06/desarrollo/problema_6_16.md"

??? example "Código del problema 6.16"

    === "Python"

        ```python title="problema_6_16.py"
        --8<-- "src/course/respuestas/cap06/problemas/problema_6_16.py"
        ```

    === "Octave"

        ```matlab title="problema_6_16.m"
        --8<-- "src/course/respuestas/cap06/problemas/problema_6_16.m"
        ```

</div>

<div class="problema" id="p6-17" markdown>

[![Figura 6.51 del libro](img/cap06/fig-6-51.png){ align=right width="160" loading="lazy" }](img/cap06/fig-6-51.png)

**6.17** — a) Ceq = 3 F; b) Ceq = 8 F; c) Ceq = 1 F

Reducción serie-paralelo desde el extremo alejado de los terminales.

??? note "Desarrollo del problema 6.17"

    --8<-- "src/course/respuestas/cap06/desarrollo/problema_6_17.md"

??? example "Código del problema 6.17"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap06/problemas/problema_6_17.cir"
        ```

    === "Python"

        ```python title="problema_6_17.py"
        --8<-- "src/course/respuestas/cap06/problemas/problema_6_17.py"
        ```

    === "Octave"

        ```matlab title="problema_6_17.m"
        --8<-- "src/course/respuestas/cap06/problemas/problema_6_17.m"
        ```

</div>

<div class="problema" id="p6-18" markdown>

[![Figura 6.52 del libro](img/cap06/fig-6-52.png){ align=right width="160" loading="lazy" }](img/cap06/fig-6-52.png)

**6.18** — Ceq = 2.182 µF

Cada lado: C ∥ (C serie C) = 6 µF; el centro: C ∥ C = 8 µF; las tres partes en serie.

??? note "Desarrollo del problema 6.18"

    --8<-- "src/course/respuestas/cap06/desarrollo/problema_6_18.md"

??? example "Código del problema 6.18"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap06/problemas/problema_6_18.cir"
        ```

    === "Python"

        ```python title="problema_6_18.py"
        --8<-- "src/course/respuestas/cap06/problemas/problema_6_18.py"
        ```

    === "Octave"

        ```matlab title="problema_6_18.m"
        --8<-- "src/course/respuestas/cap06/problemas/problema_6_18.m"
        ```

</div>

<div class="problema" id="p6-19" markdown>

[![Figura 6.53 del libro](img/cap06/fig-6-53.png){ align=right width="160" loading="lazy" }](img/cap06/fig-6-53.png)

**6.19** — Ceq = 10 µF

Reducción serie-paralelo desde el lado derecho.

??? note "Desarrollo del problema 6.19"

    --8<-- "src/course/respuestas/cap06/desarrollo/problema_6_19.md"

??? example "Código del problema 6.19"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap06/problemas/problema_6_19.cir"
        ```

    === "Python"

        ```python title="problema_6_19.py"
        --8<-- "src/course/respuestas/cap06/problemas/problema_6_19.py"
        ```

    === "Octave"

        ```matlab title="problema_6_19.m"
        --8<-- "src/course/respuestas/cap06/problemas/problema_6_19.m"
        ```

</div>

<div class="problema" id="p6-20" markdown>

[![Figura 6.54 del libro](img/cap06/fig-6-54.png){ align=right width="160" loading="lazy" }](img/cap06/fig-6-54.png)

**6.20** — Ceq = 1.333 µF

Cada grupo en paralelo (2, 6 y 12 µF) y los tres en serie.

??? note "Desarrollo del problema 6.20"

    --8<-- "src/course/respuestas/cap06/desarrollo/problema_6_20.md"

??? example "Código del problema 6.20"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap06/problemas/problema_6_20.cir"
        ```

    === "Python"

        ```python title="problema_6_20.py"
        --8<-- "src/course/respuestas/cap06/problemas/problema_6_20.py"
        ```

    === "Octave"

        ```matlab title="problema_6_20.m"
        --8<-- "src/course/respuestas/cap06/problemas/problema_6_20.m"
        ```

</div>

<div class="problema" id="p6-21" markdown>

[![Figura 6.55 del libro](img/cap06/fig-6-55.png){ align=right width="160" loading="lazy" }](img/cap06/fig-6-55.png)

**6.21** — Ceq = 2.5 µF

Reducción de la escalera desde el extremo: 3, 6, 3, 5 y 2.5 µF.

??? note "Desarrollo del problema 6.21"

    --8<-- "src/course/respuestas/cap06/desarrollo/problema_6_21.md"

??? example "Código del problema 6.21"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap06/problemas/problema_6_21.cir"
        ```

    === "Python"

        ```python title="problema_6_21.py"
        --8<-- "src/course/respuestas/cap06/problemas/problema_6_21.py"
        ```

    === "Octave"

        ```matlab title="problema_6_21.m"
        --8<-- "src/course/respuestas/cap06/problemas/problema_6_21.m"
        ```

</div>

<div class="problema" id="p6-22" markdown>

[![Figura 6.56 del libro](img/cap06/fig-6-56.png){ align=right width="160" loading="lazy" }](img/cap06/fig-6-56.png)

**6.22** — Ceq = 50 µF

Los cables oblicuos unen los vértices con los terminales; quedan grupos en paralelo y en serie. *Nota: Se leen los lados oblicuos de la figura como cables sin elementos.*

??? note "Desarrollo del problema 6.22"

    --8<-- "src/course/respuestas/cap06/desarrollo/problema_6_22.md"

??? example "Código del problema 6.22"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap06/problemas/problema_6_22.cir"
        ```

    === "Python"

        ```python title="problema_6_22.py"
        --8<-- "src/course/respuestas/cap06/problemas/problema_6_22.py"
        ```

    === "Octave"

        ```matlab title="problema_6_22.m"
        --8<-- "src/course/respuestas/cap06/problemas/problema_6_22.m"
        ```

</div>

<div class="problema" id="p6-23" markdown>

[![Figura 6.57 del libro](img/cap06/fig-6-57.png){ align=right width="160" loading="lazy" }](img/cap06/fig-6-57.png)

**6.23** — a) v 4 µF = 60 V; a) v 2 µF = 60 V; a) v 6 µF = 20 V; a) v 3 µF = 40 V; b) w 4 µF = 7.2 mJ; b) w 2 µF = 3.6 mJ; b) w 6 µF = 1.2 mJ; b) w 3 µF = 2.4 mJ

Ceq y carga total; la carga se reparte en serie igual y en paralelo según C; w = Cv²/2.

??? note "Desarrollo del problema 6.23"

    --8<-- "src/course/respuestas/cap06/desarrollo/problema_6_23.md"

??? example "Código del problema 6.23"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap06/problemas/problema_6_23.cir"
        ```

    === "Python"

        ```python title="problema_6_23.py"
        --8<-- "src/course/respuestas/cap06/problemas/problema_6_23.py"
        ```

    === "Octave"

        ```matlab title="problema_6_23.m"
        --8<-- "src/course/respuestas/cap06/problemas/problema_6_23.m"
        ```

</div>

<div class="problema" id="p6-24" markdown>

[![Figura 6.58 del libro](img/cap06/fig-6-58.png){ align=right width="160" loading="lazy" }](img/cap06/fig-6-58.png)

**6.24** — a) v 30 µF = 90 V; a) v 60 µF = 30 V; a) v 14 µF = 60 V; a) v 20 µF = 48 V; a) v 80 µF = 12 V; b) w 30 µF = 121.5 mJ; b) w 60 µF = 27 mJ; b) w 14 µF = 25.2 mJ; b) w 20 µF = 23.04 mJ; b) w 80 µF = 5.76 mJ

Reducción a 20 µF tras el de 30 µF; carga común en serie y divisor capacitivo; w = Cv²/2.

??? note "Desarrollo del problema 6.24"

    --8<-- "src/course/respuestas/cap06/desarrollo/problema_6_24.md"

??? example "Código del problema 6.24"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap06/problemas/problema_6_24.cir"
        ```

    === "Python"

        ```python title="problema_6_24.py"
        --8<-- "src/course/respuestas/cap06/problemas/problema_6_24.py"
        ```

    === "Octave"

        ```matlab title="problema_6_24.m"
        --8<-- "src/course/respuestas/cap06/problemas/problema_6_24.m"
        ```

</div>

<div class="problema" id="p6-25" markdown>

[![Figura 6.59 del libro](img/cap06/fig-6-59.png){ align=right width="160" loading="lazy" }](img/cap06/fig-6-59.png)

**6.25** — a) v1 = $v_1=\dfrac{C_2}{C_1+C_2}v_s$; a) v2 = $v_2=\dfrac{C_1}{C_1+C_2}v_s$; b) i1 = $i_1=\dfrac{C_1}{C_1+C_2}i_s$; b) i2 = $i_2=\dfrac{C_2}{C_1+C_2}i_s$

a) Carga común q = Ceq vs y v = q/C. b) Tensión común: i = C dv/dt con dv/dt = is/(C1 + C2).

??? note "Desarrollo del problema 6.25"

    --8<-- "src/course/respuestas/cap06/desarrollo/problema_6_25.md"

??? example "Código del problema 6.25"

    === "Python"

        ```python title="problema_6_25.py"
        --8<-- "src/course/respuestas/cap06/problemas/problema_6_25.py"
        ```

    === "Octave"

        ```matlab title="problema_6_25.m"
        --8<-- "src/course/respuestas/cap06/problemas/problema_6_25.m"
        ```

</div>

<div class="problema" id="p6-26" markdown>

[![Esquema del problema 6.26](img/cap06/esquema-problema-6-26.png){ align=right width="160" loading="lazy" }](img/cap06/esquema-problema-6-26.png)

**6.26** — a) C total = 35 µF; b) q 5 µF = 0.75 mC; b) q 10 µF = 1.5 mC; b) q 20 µF = 3 mC; c) w = 0.3938 J

C total = ΣC; q = Cv con 150 V en cada uno; w = C total·v²/2.

??? note "Desarrollo del problema 6.26"

    --8<-- "src/course/respuestas/cap06/desarrollo/problema_6_26.md"

??? example "Código del problema 6.26"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap06/problemas/problema_6_26.cir"
        ```

    === "Python"

        ```python title="problema_6_26.py"
        --8<-- "src/course/respuestas/cap06/problemas/problema_6_26.py"
        ```

    === "Octave"

        ```matlab title="problema_6_26.m"
        --8<-- "src/course/respuestas/cap06/problemas/problema_6_26.m"
        ```

</div>

<div class="problema" id="p6-27" markdown>

**6.27** — mínimo = 1 µF; máximo = 16 µF

La serie de los cuatro da la mínima (C/4); el paralelo, la máxima (4C).

??? note "Desarrollo del problema 6.27"

    --8<-- "src/course/respuestas/cap06/desarrollo/problema_6_27.md"

??? example "Código del problema 6.27"

    === "Python"

        ```python title="problema_6_27.py"
        --8<-- "src/course/respuestas/cap06/problemas/problema_6_27.py"
        ```

    === "Octave"

        ```matlab title="problema_6_27.m"
        --8<-- "src/course/respuestas/cap06/problemas/problema_6_27.m"
        ```

</div>

<div class="problema" id="p6-28" markdown>

[![Figura 6.60 del libro](img/cap06/fig-6-60.png){ align=right width="160" loading="lazy" }](img/cap06/fig-6-60.png)

**6.28** — Ceq = 22.39 µF

Análisis nodal con admitancias proporcionales a C (equivale a una transformación Δ-Y).

??? note "Desarrollo del problema 6.28"

    --8<-- "src/course/respuestas/cap06/desarrollo/problema_6_28.md"

??? example "Código del problema 6.28"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap06/problemas/problema_6_28.cir"
        ```

    === "Python"

        ```python title="problema_6_28.py"
        --8<-- "src/course/respuestas/cap06/problemas/problema_6_28.py"
        ```

    === "Octave"

        ```matlab title="problema_6_28.m"
        --8<-- "src/course/respuestas/cap06/problemas/problema_6_28.m"
        ```

</div>

<div class="problema" id="p6-29" markdown>

[![Figura 6.61 del libro](img/cap06/fig-6-61.png){ align=right width="160" loading="lazy" }](img/cap06/fig-6-61.png)

**6.29** — a) Ceq/C = 1.6; b) Ceq/C = 1

Reducción serie-paralelo; en b el cable horizontal pone en paralelo los capacitores de cada mitad.

??? note "Desarrollo del problema 6.29"

    --8<-- "src/course/respuestas/cap06/desarrollo/problema_6_29.md"

??? example "Código del problema 6.29"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap06/problemas/problema_6_29.cir"
        ```

    === "Python"

        ```python title="problema_6_29.py"
        --8<-- "src/course/respuestas/cap06/problemas/problema_6_29.py"
        ```

    === "Octave"

        ```matlab title="problema_6_29.m"
        --8<-- "src/course/respuestas/cap06/problemas/problema_6_29.m"
        ```

</div>

<div class="problema" id="p6-30" markdown>

[![Figura 6.62 del libro](img/cap06/fig-6-62.png){ align=right width="160" loading="lazy" }](img/cap06/fig-6-62.png)

**6.30** — vo(t) = $10t^2$ en 0 < t < 1 s; $10(4t-t^2-2)$ en 1 < t < 2 s; 20 en t > 2 s kV

vo = (1/C)∫₀ᵗ is dτ por tramos sobre el capacitor de 3 µF (la serie lleva la misma corriente).

??? note "Desarrollo del problema 6.30"

    --8<-- "src/course/respuestas/cap06/desarrollo/problema_6_30.md"

??? example "Código del problema 6.30"

    === "Python"

        ```python title="problema_6_30.py"
        --8<-- "src/course/respuestas/cap06/problemas/problema_6_30.py"
        ```

    === "Octave"

        ```matlab title="problema_6_30.m"
        --8<-- "src/course/respuestas/cap06/problemas/problema_6_30.m"
        ```

</div>

<div class="problema" id="p6-31" markdown>

[![Figura 6.63 del libro](img/cap06/fig-6-63.png){ align=right width="160" loading="lazy" }](img/cap06/fig-6-63.png)

**6.31** — v(t) = $t^2$ en 0 < t < 1 s; $2t-1$ en 1 < t < 3 s; $0.5t^2-5t+15.5$ en 3 < t < 5 s; 3 en t > 5 s kV; i1(t) = $12t$ en 0 < t < 1 s; 12 en 1 < t < 3 s; $6t-30$ en 3 < t < 5 s; 0 después mA; i2(t) = $8t$ en 0 < t < 1 s; 8 en 1 < t < 3 s; $4t-20$ en 3 < t < 5 s; 0 después mA

Ceq = 10 µF, v = (1/Ceq)∫ is dτ por tramos, y cada corriente es (C/Ceq)·is.

??? note "Desarrollo del problema 6.31"

    --8<-- "src/course/respuestas/cap06/desarrollo/problema_6_31.md"

??? example "Código del problema 6.31"

    === "Python"

        ```python title="problema_6_31.py"
        --8<-- "src/course/respuestas/cap06/problemas/problema_6_31.py"
        ```

    === "Octave"

        ```matlab title="problema_6_31.m"
        --8<-- "src/course/respuestas/cap06/problemas/problema_6_31.m"
        ```

</div>

<div class="problema" id="p6-32" markdown>

[![Figura 6.64 del libro](img/cap06/fig-6-64.png){ align=right width="160" loading="lazy" }](img/cap06/fig-6-64.png)

**6.32** — a) v1(t) = $1300-1250e^{-2t}$ V; a) v2(t) = $270-250e^{-2t}$ V; b) w 12 µF = 4.235 J; b) w 20 µF = 0.3169 J; b) w 40 µF = 0.6339 J

v(t) = v(0) + (1/C)∫₀ᵗ i dτ; el par en paralelo integra con 60 µF; w = Cv²/2 en t = 0.5 s.

??? note "Desarrollo del problema 6.32"

    --8<-- "src/course/respuestas/cap06/desarrollo/problema_6_32.md"

??? example "Código del problema 6.32"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap06/problemas/problema_6_32.cir"
        ```

    === "Python"

        ```python title="problema_6_32.py"
        --8<-- "src/course/respuestas/cap06/problemas/problema_6_32.py"
        ```

    === "Octave"

        ```matlab title="problema_6_32.m"
        --8<-- "src/course/respuestas/cap06/problemas/problema_6_32.m"
        ```

</div>

<div class="problema" id="p6-33" markdown>

[![Figura 6.65 del libro](img/cap06/fig-6-65.png){ align=right width="160" loading="lazy" }](img/cap06/fig-6-65.png)

**6.33** — VTh = 7.5 V; CTh = 10 F

Divisor capacitivo en vacío; capacitancia vista con la fuente anulada. *Nota: El equivalente es la fuente de 7.5 V en serie con un capacitor de 10 F (con cargas iniciales nulas).*

??? note "Desarrollo del problema 6.33"

    --8<-- "src/course/respuestas/cap06/desarrollo/problema_6_33.md"

??? example "Código del problema 6.33"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap06/problemas/problema_6_33.cir"
        ```

    === "Python"

        ```python title="problema_6_33.py"
        --8<-- "src/course/respuestas/cap06/problemas/problema_6_33.py"
        ```

    === "Octave"

        ```matlab title="problema_6_33.m"
        --8<-- "src/course/respuestas/cap06/problemas/problema_6_33.m"
        ```

</div>

## Sección 6.4

<div class="problema" id="p6-34" markdown>

**6.34** — v(3 s) = −6.694 mV; p(3 s) = −8.962 mW

v = L di/dt y p = v·i.

??? note "Desarrollo del problema 6.34"

    --8<-- "src/course/respuestas/cap06/desarrollo/problema_6_34.md"

??? example "Código del problema 6.34"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap06/problemas/problema_6_34.cir"
        ```

    === "Python"

        ```python title="problema_6_34.py"
        --8<-- "src/course/respuestas/cap06/problemas/problema_6_34.py"
        ```

    === "Octave"

        ```matlab title="problema_6_34.m"
        --8<-- "src/course/respuestas/cap06/problemas/problema_6_34.m"
        ```

</div>

<div class="problema" id="p6-35" markdown>

**6.35** — L = 6.4 mH

L = v·Δt/Δi con di/dt constante.

??? note "Desarrollo del problema 6.35"

    --8<-- "src/course/respuestas/cap06/desarrollo/problema_6_35.md"

??? example "Código del problema 6.35"

    === "Python"

        ```python title="problema_6_35.py"
        --8<-- "src/course/respuestas/cap06/problemas/problema_6_35.py"
        ```

    === "Octave"

        ```matlab title="problema_6_35.m"
        --8<-- "src/course/respuestas/cap06/problemas/problema_6_35.m"
        ```

</div>

<div class="problema" id="p6-36" markdown>

**6.36** — a) v(t) = $0.36(1-2t)e^{-2t}$ V; b) p(1 s) = −0.1978 W; c) w(1 s) = 0.0989 J

v = L di/dt, p = v·i, w = Li²/2.

??? note "Desarrollo del problema 6.36"

    --8<-- "src/course/respuestas/cap06/desarrollo/problema_6_36.md"

??? example "Código del problema 6.36"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap06/problemas/problema_6_36.cir"
        ```

    === "Python"

        ```python title="problema_6_36.py"
        --8<-- "src/course/respuestas/cap06/problemas/problema_6_36.py"
        ```

    === "Octave"

        ```matlab title="problema_6_36.m"
        --8<-- "src/course/respuestas/cap06/problemas/problema_6_36.m"
        ```

</div>

<div class="problema" id="p6-37" markdown>

**6.37** — v(t) = $4.8\cos 100t$ V; w(π/200 s) = 0.096 J

v = L di/dt; en t = π/200 s la corriente es máxima (4 A) y w = Li²/2.

??? note "Desarrollo del problema 6.37"

    --8<-- "src/course/respuestas/cap06/desarrollo/problema_6_37.md"

??? example "Código del problema 6.37"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap06/problemas/problema_6_37.cir"
        ```

    === "Python"

        ```python title="problema_6_37.py"
        --8<-- "src/course/respuestas/cap06/problemas/problema_6_37.py"
        ```

    === "Octave"

        ```matlab title="problema_6_37.m"
        --8<-- "src/course/respuestas/cap06/problemas/problema_6_37.m"
        ```

</div>

<div class="problema" id="p6-38" markdown>

**6.38** — v(t) = 0 para t < 0; $40(1-2t)e^{-2t}$ para t > 0 mV

v = L di/dt por tramos (regla del producto).

??? note "Desarrollo del problema 6.38"

    --8<-- "src/course/respuestas/cap06/desarrollo/problema_6_38.md"

??? example "Código del problema 6.38"

    === "Python"

        ```python title="problema_6_38.py"
        --8<-- "src/course/respuestas/cap06/problemas/problema_6_38.py"
        ```

    === "Octave"

        ```matlab title="problema_6_38.m"
        --8<-- "src/course/respuestas/cap06/problemas/problema_6_38.m"
        ```

</div>

<div class="problema" id="p6-39" markdown>

**6.39** — i(t) = $5t^3+5t^2+20t+1$ A

i(t) = i(0) + (1/L)∫₀ᵗ v dτ.

??? note "Desarrollo del problema 6.39"

    --8<-- "src/course/respuestas/cap06/desarrollo/problema_6_39.md"

??? example "Código del problema 6.39"

    === "Python"

        ```python title="problema_6_39.py"
        --8<-- "src/course/respuestas/cap06/problemas/problema_6_39.py"
        ```

    === "Octave"

        ```matlab title="problema_6_39.m"
        --8<-- "src/course/respuestas/cap06/problemas/problema_6_39.m"
        ```

</div>

<div class="problema" id="p6-40" markdown>

[![Figura 6.66 del libro](img/cap06/fig-6-66.png){ align=right width="160" loading="lazy" }](img/cap06/fig-6-66.png)

**6.40** — v(1 ms) = 25 V; v(3 ms) = 0 V; v(5 ms) = −25 V

v = L di/dt con la pendiente del tramo de cada instante (±5 A/ms).

??? note "Desarrollo del problema 6.40"

    --8<-- "src/course/respuestas/cap06/desarrollo/problema_6_40.md"

??? example "Código del problema 6.40"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap06/problemas/problema_6_40.cir"
        ```

    === "Python"

        ```python title="problema_6_40.py"
        --8<-- "src/course/respuestas/cap06/problemas/problema_6_40.py"
        ```

    === "Octave"

        ```matlab title="problema_6_40.m"
        --8<-- "src/course/respuestas/cap06/problemas/problema_6_40.m"
        ```

</div>

<div class="problema" id="p6-41" markdown>

**6.41** — i(1 s) = 5.977 A; w(1 s) = 35.72 J

i(t) = i(0) + (1/L)∫₀ᵗ v dτ = 10t − 4.7 + 5e^(−2t); w = Li²/2.

??? note "Desarrollo del problema 6.41"

    --8<-- "src/course/respuestas/cap06/desarrollo/problema_6_41.md"

??? example "Código del problema 6.41"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap06/problemas/problema_6_41.cir"
        ```

    === "Python"

        ```python title="problema_6_41.py"
        --8<-- "src/course/respuestas/cap06/problemas/problema_6_41.py"
        ```

    === "Octave"

        ```matlab title="problema_6_41.m"
        --8<-- "src/course/respuestas/cap06/problemas/problema_6_41.m"
        ```

</div>

<div class="problema" id="p6-42" markdown>

[![Figura 6.67 del libro](img/cap06/fig-6-67.png){ align=right width="160" loading="lazy" }](img/cap06/fig-6-67.png)

**6.42** — i(t) = rampas de 2 A/s durante los pulsos y constante entre ellos: i(0 s) = −1 A; i(1 s) = 1 A; i(2 s) = 1 A; i(3 s) = 3 A; i(4 s) = 3 A; i(5 s) = 5 A; 5 A después

i(t) = i(0) + (1/L)∫₀ᵗ v dτ por tramos. *Nota: Se toma v = 0 después de t = 5 s, donde termina la figura.*

??? note "Desarrollo del problema 6.42"

    --8<-- "src/course/respuestas/cap06/desarrollo/problema_6_42.md"

??? example "Código del problema 6.42"

    === "Python"

        ```python title="problema_6_42.py"
        --8<-- "src/course/respuestas/cap06/problemas/problema_6_42.py"
        ```

    === "Octave"

        ```matlab title="problema_6_42.m"
        --8<-- "src/course/respuestas/cap06/problemas/problema_6_42.m"
        ```

</div>

<div class="problema" id="p6-43" markdown>

**6.43** — w = 0.144 mJ

w = Li²/2 (parte de energía nula).

??? note "Desarrollo del problema 6.43"

    --8<-- "src/course/respuestas/cap06/desarrollo/problema_6_43.md"

??? example "Código del problema 6.43"

    === "Python"

        ```python title="problema_6_43.py"
        --8<-- "src/course/respuestas/cap06/problemas/problema_6_43.py"
        ```

    === "Octave"

        ```matlab title="problema_6_43.m"
        --8<-- "src/course/respuestas/cap06/problemas/problema_6_43.m"
        ```

</div>

<div class="problema" id="p6-44" markdown>

[![Esquema del problema 6.44](img/cap06/esquema-problema-6-44.png){ align=right width="160" loading="lazy" }](img/cap06/esquema-problema-6-44.png)

**6.44** — a) vL(t) = $-2e^{-400t}$ V; b) vR(t) = $-2e^{-400t}$ V; c) ¿vR + vL = 0? = no: vale −4e^(−400t) V; lo que se anula es vL − vR (LTK en el lazo); d) w(0) = 125 µJ

vL = L di/dt; elementos en paralelo tienen la misma tensión; w = Li²/2. *Nota: Con vR = −2e^(−400t) V el resistor lleva −1e^(−400t) mA, que no anula la corriente del reactor: para que el par sea un lazo aislado se necesita otro elemento; el problema sólo pide tensiones.*

??? note "Desarrollo del problema 6.44"

    --8<-- "src/course/respuestas/cap06/desarrollo/problema_6_44.md"

??? example "Código del problema 6.44"

    === "Python"

        ```python title="problema_6_44.py"
        --8<-- "src/course/respuestas/cap06/problemas/problema_6_44.py"
        ```

    === "Octave"

        ```matlab title="problema_6_44.m"
        --8<-- "src/course/respuestas/cap06/problemas/problema_6_44.m"
        ```

</div>

<div class="problema" id="p6-45" markdown>

[![Figura 6.68 del libro](img/cap06/fig-6-68.png){ align=right width="160" loading="lazy" }](img/cap06/fig-6-68.png)

**6.45** — i(t) = $250t^2$ en 0 < t < 1; $250t^2-1000t+1000$ en 1 < t < 2; 0 en t > 2 A

i(t) = (1/L)∫₀ᵗ v dτ por tramos. *Nota: La figura no da unidades: se toma t en segundos y v en volts.*

??? note "Desarrollo del problema 6.45"

    --8<-- "src/course/respuestas/cap06/desarrollo/problema_6_45.md"

??? example "Código del problema 6.45"

    === "Python"

        ```python title="problema_6_45.py"
        --8<-- "src/course/respuestas/cap06/problemas/problema_6_45.py"
        ```

    === "Octave"

        ```matlab title="problema_6_45.m"
        --8<-- "src/course/respuestas/cap06/problemas/problema_6_45.m"
        ```

</div>

<div class="problema" id="p6-46" markdown>

[![Figura 6.69 del libro](img/cap06/fig-6-69.png){ align=right width="160" loading="lazy" }](img/cap06/fig-6-69.png)

**6.46** — vC = 0 V; iL = 2 A; wC = 0 J; wL = 1 J

En cd: reactor en corto y capacitor abierto; divisor de corriente entre 4 Ω y 2 Ω.

??? note "Desarrollo del problema 6.46"

    --8<-- "src/course/respuestas/cap06/desarrollo/problema_6_46.md"

??? example "Código del problema 6.46"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap06/problemas/problema_6_46.cir"
        ```

    === "Python"

        ```python title="problema_6_46.py"
        --8<-- "src/course/respuestas/cap06/problemas/problema_6_46.py"
        ```

    === "Octave"

        ```matlab title="problema_6_46.m"
        --8<-- "src/course/respuestas/cap06/problemas/problema_6_46.m"
        ```

</div>

<div class="problema" id="p6-47" markdown>

[![Figura 6.70 del libro](img/cap06/fig-6-70.png){ align=right width="160" loading="lazy" }](img/cap06/fig-6-70.png)

**6.47** — R = 5 Ω

En cd vC = R·iL; C(R iL)² = L iL² da R = √(L/C).

??? note "Desarrollo del problema 6.47"

    --8<-- "src/course/respuestas/cap06/desarrollo/problema_6_47.md"

??? example "Código del problema 6.47"

    === "Python"

        ```python title="problema_6_47.py"
        --8<-- "src/course/respuestas/cap06/problemas/problema_6_47.py"
        ```

    === "Octave"

        ```matlab title="problema_6_47.m"
        --8<-- "src/course/respuestas/cap06/problemas/problema_6_47.m"
        ```

</div>

<div class="problema" id="p6-48" markdown>

[![Figura 6.71 del libro](img/cap06/fig-6-71.png){ align=right width="160" loading="lazy" }](img/cap06/fig-6-71.png)

**6.48** — i = 3 mA; v = 60 V

Reactor en corto y capacitor abierto: 5 mA sobre 30 kΩ ∥ 20 kΩ; i es la corriente del 20 kΩ.

??? note "Desarrollo del problema 6.48"

    --8<-- "src/course/respuestas/cap06/desarrollo/problema_6_48.md"

??? example "Código del problema 6.48"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap06/problemas/problema_6_48.cir"
        ```

    === "Python"

        ```python title="problema_6_48.py"
        --8<-- "src/course/respuestas/cap06/problemas/problema_6_48.py"
        ```

    === "Octave"

        ```matlab title="problema_6_48.m"
        --8<-- "src/course/respuestas/cap06/problemas/problema_6_48.m"
        ```

</div>

## Sección 6.5

<div class="problema" id="p6-49" markdown>

[![Figura 6.72 del libro](img/cap06/fig-6-72.png){ align=right width="160" loading="lazy" }](img/cap06/fig-6-72.png)

**6.49** — Leq = 3.75 mH

Reducción serie-paralelo: 5 + 10 = 15 mH, en paralelo con 10 y 10 mH.

??? note "Desarrollo del problema 6.49"

    --8<-- "src/course/respuestas/cap06/desarrollo/problema_6_49.md"

??? example "Código del problema 6.49"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap06/problemas/problema_6_49.cir"
        ```

    === "Python"

        ```python title="problema_6_49.py"
        --8<-- "src/course/respuestas/cap06/problemas/problema_6_49.py"
        ```

    === "Octave"

        ```matlab title="problema_6_49.m"
        --8<-- "src/course/respuestas/cap06/problemas/problema_6_49.m"
        ```

</div>

<div class="problema" id="p6-50" markdown>

[![Esquema del problema 6.50](img/cap06/esquema-problema-6-50.png){ align=right width="160" loading="lazy" }](img/cap06/esquema-problema-6-50.png)

**6.50** — Leq = 20 mH

Ramas serie (suma) y luego en paralelo (producto sobre suma).

??? note "Desarrollo del problema 6.50"

    --8<-- "src/course/respuestas/cap06/desarrollo/problema_6_50.md"

??? example "Código del problema 6.50"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap06/problemas/problema_6_50.cir"
        ```

    === "Python"

        ```python title="problema_6_50.py"
        --8<-- "src/course/respuestas/cap06/problemas/problema_6_50.py"
        ```

    === "Octave"

        ```matlab title="problema_6_50.m"
        --8<-- "src/course/respuestas/cap06/problemas/problema_6_50.m"
        ```

</div>

<div class="problema" id="p6-51" markdown>

[![Figura 6.73 del libro](img/cap06/fig-6-73.png){ align=right width="160" loading="lazy" }](img/cap06/fig-6-73.png)

**6.51** — Leq = 7.778 mH

El grupo en paralelo vale 10 mH; 25 + 10 = 35 mH en paralelo con 10 mH.

??? note "Desarrollo del problema 6.51"

    --8<-- "src/course/respuestas/cap06/desarrollo/problema_6_51.md"

??? example "Código del problema 6.51"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap06/problemas/problema_6_51.cir"
        ```

    === "Python"

        ```python title="problema_6_51.py"
        --8<-- "src/course/respuestas/cap06/problemas/problema_6_51.py"
        ```

    === "Octave"

        ```matlab title="problema_6_51.m"
        --8<-- "src/course/respuestas/cap06/problemas/problema_6_51.m"
        ```

</div>

<div class="problema" id="p6-52" markdown>

[![Figura 6.74 del libro](img/cap06/fig-6-74.png){ align=right width="160" loading="lazy" }](img/cap06/fig-6-74.png)

**6.52** — Leq = 3.75 H

Reducción serie-paralelo: 5 + 10 = 15 H en paralelo con 5 H.

??? note "Desarrollo del problema 6.52"

    --8<-- "src/course/respuestas/cap06/desarrollo/problema_6_52.md"

??? example "Código del problema 6.52"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap06/problemas/problema_6_52.cir"
        ```

    === "Python"

        ```python title="problema_6_52.py"
        --8<-- "src/course/respuestas/cap06/problemas/problema_6_52.py"
        ```

    === "Octave"

        ```matlab title="problema_6_52.m"
        --8<-- "src/course/respuestas/cap06/problemas/problema_6_52.m"
        ```

</div>

<div class="problema" id="p6-53" markdown>

[![Figura 6.75 del libro](img/cap06/fig-6-75.png){ align=right width="160" loading="lazy" }](img/cap06/fig-6-75.png)

**6.53** — Leq = 20 mH

Reducción serie-paralelo de los triángulos interiores.

??? note "Desarrollo del problema 6.53"

    --8<-- "src/course/respuestas/cap06/desarrollo/problema_6_53.md"

??? example "Código del problema 6.53"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap06/problemas/problema_6_53.cir"
        ```

    === "Python"

        ```python title="problema_6_53.py"
        --8<-- "src/course/respuestas/cap06/problemas/problema_6_53.py"
        ```

    === "Octave"

        ```matlab title="problema_6_53.m"
        --8<-- "src/course/respuestas/cap06/problemas/problema_6_53.m"
        ```

</div>

<div class="problema" id="p6-54" markdown>

[![Figura 6.76 del libro](img/cap06/fig-6-76.png){ align=right width="160" loading="lazy" }](img/cap06/fig-6-76.png)

**6.54** — Leq = 7 H

El 10 H está en corto por el cable paralelo; el resto, serie-paralelo. *Nota: El cable horizontal bajo el 10 H une sus dos extremos, así que no lleva corriente.*

??? note "Desarrollo del problema 6.54"

    --8<-- "src/course/respuestas/cap06/desarrollo/problema_6_54.md"

??? example "Código del problema 6.54"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap06/problemas/problema_6_54.cir"
        ```

    === "Python"

        ```python title="problema_6_54.py"
        --8<-- "src/course/respuestas/cap06/problemas/problema_6_54.py"
        ```

    === "Octave"

        ```matlab title="problema_6_54.m"
        --8<-- "src/course/respuestas/cap06/problemas/problema_6_54.m"
        ```

</div>

<div class="problema" id="p6-55" markdown>

[![Figura 6.77 del libro](img/cap06/fig-6-77.png){ align=right width="160" loading="lazy" }](img/cap06/fig-6-77.png)

**6.55** — a) Leq/L = 1.4; b) Leq/L = 0.5

a) 2L ∥ L/2 = 0.4L, más L. b) L/2 + L/2 por el marco, en paralelo con la L central.

??? note "Desarrollo del problema 6.55"

    --8<-- "src/course/respuestas/cap06/desarrollo/problema_6_55.md"

??? example "Código del problema 6.55"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap06/problemas/problema_6_55.cir"
        ```

    === "Python"

        ```python title="problema_6_55.py"
        --8<-- "src/course/respuestas/cap06/problemas/problema_6_55.py"
        ```

    === "Octave"

        ```matlab title="problema_6_55.m"
        --8<-- "src/course/respuestas/cap06/problemas/problema_6_55.m"
        ```

</div>

<div class="problema" id="p6-56" markdown>

[![Figura 6.78 del libro](img/cap06/fig-6-78.png){ align=right width="160" loading="lazy" }](img/cap06/fig-6-78.png)

**6.56** — Leq/L = 0.625

Los arcos son cables: cada nodo interior queda unido a su terminal por tres L en paralelo.

??? note "Desarrollo del problema 6.56"

    --8<-- "src/course/respuestas/cap06/desarrollo/problema_6_56.md"

??? example "Código del problema 6.56"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap06/problemas/problema_6_56.cir"
        ```

    === "Python"

        ```python title="problema_6_56.py"
        --8<-- "src/course/respuestas/cap06/problemas/problema_6_56.py"
        ```

    === "Octave"

        ```matlab title="problema_6_56.m"
        --8<-- "src/course/respuestas/cap06/problemas/problema_6_56.m"
        ```

</div>

<div class="problema" id="p6-57" markdown>

[![Figura 6.79 del libro](img/cap06/fig-6-79.png){ align=right width="160" loading="lazy" }](img/cap06/fig-6-79.png)

**6.57** — Leq = 6.625 H

LCK y LTK en derivadas de corriente con di/dt = 1 A/s: Leq es la tensión entre a y b.

??? note "Desarrollo del problema 6.57"

    --8<-- "src/course/respuestas/cap06/desarrollo/problema_6_57.md"

??? example "Código del problema 6.57"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap06/problemas/problema_6_57.cir"
        ```

    === "Python"

        ```python title="problema_6_57.py"
        --8<-- "src/course/respuestas/cap06/problemas/problema_6_57.py"
        ```

    === "Octave"

        ```matlab title="problema_6_57.m"
        --8<-- "src/course/respuestas/cap06/problemas/problema_6_57.m"
        ```

</div>

<div class="problema" id="p6-58" markdown>

[![Figura 6.80 del libro](img/cap06/fig-6-80.png){ align=right width="160" loading="lazy" }](img/cap06/fig-6-80.png)

**6.58** — v(t) = 6 en 0 < t < 1 s; −6 en 1 < t < 2 s; 6 en 2 < t < 3 s; −6 en 3 < t < 4 s; 6 en 4 < t < 5 s; −6 en 5 < t < 6 s V

v = L di/dt con la pendiente de cada tramo.

??? note "Desarrollo del problema 6.58"

    --8<-- "src/course/respuestas/cap06/desarrollo/problema_6_58.md"

??? example "Código del problema 6.58"

    === "Python"

        ```python title="problema_6_58.py"
        --8<-- "src/course/respuestas/cap06/problemas/problema_6_58.py"
        ```

    === "Octave"

        ```matlab title="problema_6_58.m"
        --8<-- "src/course/respuestas/cap06/problemas/problema_6_58.m"
        ```

</div>

<div class="problema" id="p6-59" markdown>

[![Figura 6.81 del libro](img/cap06/fig-6-81.png){ align=right width="160" loading="lazy" }](img/cap06/fig-6-81.png)

**6.59** — a) v1 = $v_1=\dfrac{L_1}{L_1+L_2}v_s$; a) v2 = $v_2=\dfrac{L_2}{L_1+L_2}v_s$; b) i1 = $i_1=\dfrac{L_2}{L_1+L_2}i_s$; b) i2 = $i_2=\dfrac{L_1}{L_1+L_2}i_s$

a) di/dt común. b) Flujo ∫v dτ común: i = (1/L)∫v dτ.

??? note "Desarrollo del problema 6.59"

    --8<-- "src/course/respuestas/cap06/desarrollo/problema_6_59.md"

??? example "Código del problema 6.59"

    === "Python"

        ```python title="problema_6_59.py"
        --8<-- "src/course/respuestas/cap06/problemas/problema_6_59.py"
        ```

    === "Octave"

        ```matlab title="problema_6_59.m"
        --8<-- "src/course/respuestas/cap06/problemas/problema_6_59.m"
        ```

</div>

<div class="problema" id="p6-60" markdown>

[![Figura 6.82 del libro](img/cap06/fig-6-82.png){ align=right width="160" loading="lazy" }](img/cap06/fig-6-82.png)

**6.60** — vo(t) = $4e^{-2t}$ V; io(t) = $2.4-0.4e^{-2t}$ A

Tensión impuesta por la fuente; io(t) = io(0) + (1/L)∫₀ᵗ v dτ. *Nota: La figura dibuja el símbolo de fuente de corriente con un valor en volts; se la toma como fuente de tensión, que es lo que indica su valor (con una fuente de corriente faltaría la corriente inicial del 3 H).*

??? note "Desarrollo del problema 6.60"

    --8<-- "src/course/respuestas/cap06/desarrollo/problema_6_60.md"

??? example "Código del problema 6.60"

    === "Python"

        ```python title="problema_6_60.py"
        --8<-- "src/course/respuestas/cap06/problemas/problema_6_60.py"
        ```

    === "Octave"

        ```matlab title="problema_6_60.m"
        --8<-- "src/course/respuestas/cap06/problemas/problema_6_60.m"
        ```

</div>

<div class="problema" id="p6-61" markdown>

[![Figura 6.83 del libro](img/cap06/fig-6-83.png){ align=right width="160" loading="lazy" }](img/cap06/fig-6-83.png)

**6.61** — a) Leq = 6.667 mH; a) i1(t) = $e^{-t}$ mA; a) i2(t) = $2e^{-t}$ mA; b) vo(t) = $-20e^{-t}$ µV; c) w 20 mH (1 s) = 1.353 nJ

Leq en paralelo, divisor de corriente i1 = is·10/30, vo = Leq dis/dt, w = Li²/2. *Nota: El divisor supone que las corrientes iniciales siguen la misma proporción (1 mA y 2 mA).*

??? note "Desarrollo del problema 6.61"

    --8<-- "src/course/respuestas/cap06/desarrollo/problema_6_61.md"

??? example "Código del problema 6.61"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap06/problemas/problema_6_61.cir"
        ```

    === "Python"

        ```python title="problema_6_61.py"
        --8<-- "src/course/respuestas/cap06/problemas/problema_6_61.py"
        ```

    === "Octave"

        ```matlab title="problema_6_61.m"
        --8<-- "src/course/respuestas/cap06/problemas/problema_6_61.m"
        ```

</div>

<div class="problema" id="p6-62" markdown>

[![Figura 6.84 del libro](img/cap06/fig-6-84.png){ align=right width="160" loading="lazy" }](img/cap06/fig-6-84.png)

**6.62** — a) i2(0) = −90 mA; b) i1(t) = $65-75e^{-3t}$ mA; b) i2(t) = $-65-25e^{-3t}$ mA

Divisor inductivo de tensión (15/40) e integración en cada reactor. *Nota: Los datos no fijan i2(0) (i1(0) = −10 mA es el único inicial dado): se supone que la corriente total no tiene parte constante, i(t) = −100e^(−3t) mA.*

??? note "Desarrollo del problema 6.62"

    --8<-- "src/course/respuestas/cap06/desarrollo/problema_6_62.md"

??? example "Código del problema 6.62"

    === "Python"

        ```python title="problema_6_62.py"
        --8<-- "src/course/respuestas/cap06/problemas/problema_6_62.py"
        ```

    === "Octave"

        ```matlab title="problema_6_62.m"
        --8<-- "src/course/respuestas/cap06/problemas/problema_6_62.m"
        ```

</div>

<div class="problema" id="p6-63" markdown>

[![Figura 6.85 del libro](img/cap06/fig-6-85.png){ align=right width="160" loading="lazy" }](img/cap06/fig-6-85.png)

**6.63** — vo(t) = 6 en 0 < t < 2 s; 2 en 2 < t < 3 s; −2 en 3 < t < 4 s; −6 en 4 < t < 6 s V; impulsos = −8 en t = 2 s; +8 en t = 4 s V·s

vo = L d(i1 + i2)/dt por tramos; los saltos de 4 A dan impulsos de L·Δi = 8 V·s.

??? note "Desarrollo del problema 6.63"

    --8<-- "src/course/respuestas/cap06/desarrollo/problema_6_63.md"

??? example "Código del problema 6.63"

    === "Python"

        ```python title="problema_6_63.py"
        --8<-- "src/course/respuestas/cap06/problemas/problema_6_63.py"
        ```

    === "Octave"

        ```matlab title="problema_6_63.m"
        --8<-- "src/course/respuestas/cap06/problemas/problema_6_63.m"
        ```

</div>

<div class="problema" id="p6-64" markdown>

[![Figura 6.86 del libro](img/cap06/fig-6-86.png){ align=right width="160" loading="lazy" }](img/cap06/fig-6-86.png)

**6.64** — a) i = −6 A; b) v(0⁺) = 36 V; c) v(∞) = 0 V

Reactor en corto en cd; continuidad de su corriente; LTK 12 = 4i + v.

??? note "Desarrollo del problema 6.64"

    --8<-- "src/course/respuestas/cap06/desarrollo/problema_6_64.md"

??? example "Código del problema 6.64"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap06/problemas/problema_6_64.cir"
        ```

    === "Python"

        ```python title="problema_6_64.py"
        --8<-- "src/course/respuestas/cap06/problemas/problema_6_64.py"
        ```

    === "Octave"

        ```matlab title="problema_6_64.m"
        --8<-- "src/course/respuestas/cap06/problemas/problema_6_64.m"
        ```

</div>

<div class="problema" id="p6-65" markdown>

[![Figura 6.87 del libro](img/cap06/fig-6-87.png){ align=right width="160" loading="lazy" }](img/cap06/fig-6-87.png)

**6.65** — a) w 5 H = 40 J; a) w 20 H = 40 J; b) w caja = 0.5 mJ; c) i1(t) = $3.99995+5\times 10^{-5}e^{-200t}$ A; c) i2(t) = $-2.0000125+1.25\times 10^{-5}e^{-200t}$ A; d) i(t) = $1.9999375+6.25\times 10^{-5}e^{-200t}$ A

w = Li²/2; i(t) = i(0) − (1/L)∫₀ᵗ v dτ en cada reactor; energía a la caja = ∫₀^∞ v·i dt. *Nota: La caja recibe sólo unos 0.5 mJ de los 80 J almacenados: la tensión es de milivolts.*

??? note "Desarrollo del problema 6.65"

    --8<-- "src/course/respuestas/cap06/desarrollo/problema_6_65.md"

??? example "Código del problema 6.65"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap06/problemas/problema_6_65.cir"
        ```

    === "Python"

        ```python title="problema_6_65.py"
        --8<-- "src/course/respuestas/cap06/problemas/problema_6_65.py"
        ```

    === "Octave"

        ```matlab title="problema_6_65.m"
        --8<-- "src/course/respuestas/cap06/problemas/problema_6_65.m"
        ```

</div>

<div class="problema" id="p6-66" markdown>

**6.66** — i(t) = $2e^{-50t}$ A

Ecuación L di/dt = −i, de primer orden: i = i(0)e^(−t/L). *Nota: La otra elección de signo (v = i) da i = 2e^(50t) A, que crece sin límite.*

??? note "Desarrollo del problema 6.66"

    --8<-- "src/course/respuestas/cap06/desarrollo/problema_6_66.md"

??? example "Código del problema 6.66"

    === "Python"

        ```python title="problema_6_66.py"
        --8<-- "src/course/respuestas/cap06/problemas/problema_6_66.py"
        ```

    === "Octave"

        ```matlab title="problema_6_66.m"
        --8<-- "src/course/respuestas/cap06/problemas/problema_6_66.m"
        ```

</div>

## Sección 6.6

<div class="problema" id="p6-67" markdown>

[![Esquema del problema 6.67](img/cap06/esquema-problema-6-67.png){ align=right width="160" loading="lazy" }](img/cap06/esquema-problema-6-67.png)

**6.67** — vo(t) = $-100(1-\cos 50t)$ mV; vo(t) con vo(0) = 100 mV = $100\cos 50t$ mV

vo = −(1/RC)∫₀ᵗ vi dτ, con 1/RC = 500 s⁻¹. *Nota: El enunciado no da vo(0). Con vo(0) = 0 aparece el término constante −100 mV; si el capacitor comienza con vo(0) = 100 mV, queda sólo la parte alterna, 100 cos 50t mV.*

??? note "Desarrollo del problema 6.67"

    --8<-- "src/course/respuestas/cap06/desarrollo/problema_6_67.md"

??? example "Código del problema 6.67"

    === "Python"

        ```python title="problema_6_67.py"
        --8<-- "src/course/respuestas/cap06/problemas/problema_6_67.py"
        ```

    === "Octave"

        ```matlab title="problema_6_67.m"
        --8<-- "src/course/respuestas/cap06/problemas/problema_6_67.m"
        ```

</div>

<div class="problema" id="p6-68" markdown>

[![Esquema del problema 6.68](img/cap06/esquema-problema-6-68.png){ align=right width="160" loading="lazy" }](img/cap06/esquema-problema-6-68.png)

**6.68** — t saturación = 6 s

vo = −(1/RC)·10·t = −2t V llega a −12 V.

??? note "Desarrollo del problema 6.68"

    --8<-- "src/course/respuestas/cap06/desarrollo/problema_6_68.md"

??? example "Código del problema 6.68"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap06/problemas/problema_6_68.cir"
        ```

    === "Python"

        ```python title="problema_6_68.py"
        --8<-- "src/course/respuestas/cap06/problemas/problema_6_68.py"
        ```

    === "Octave"

        ```matlab title="problema_6_68.m"
        --8<-- "src/course/respuestas/cap06/problemas/problema_6_68.m"
        ```

</div>

<div class="problema" id="p6-69" markdown>

[![Figura 6.88 del libro](img/cap06/fig-6-88.png){ align=right width="160" loading="lazy" }](img/cap06/fig-6-88.png) [![Esquema del problema 6.69](img/cap06/esquema-problema-6-69.png){ align=right width="160" loading="lazy" }](img/cap06/esquema-problema-6-69.png)

**6.69** — vo(t) = rectas que unen 0 en 0 ms; −5 en 1 ms; −7.5 en 2 ms; 2.5 en 4 ms; 5 en 5 ms; 0 en 6 ms; 0 después µV

vo = −(1/RC)∫₀ᵗ vi dτ por tramos, RC = 4 s.

??? note "Desarrollo del problema 6.69"

    --8<-- "src/course/respuestas/cap06/desarrollo/problema_6_69.md"

??? example "Código del problema 6.69"

    === "Python"

        ```python title="problema_6_69.py"
        --8<-- "src/course/respuestas/cap06/problemas/problema_6_69.py"
        ```

    === "Octave"

        ```matlab title="problema_6_69.m"
        --8<-- "src/course/respuestas/cap06/problemas/problema_6_69.m"
        ```

</div>

<div class="problema" id="p6-70" markdown>

[![Esquema del problema 6.70](img/cap06/esquema-problema-6-70.png){ align=right width="160" loading="lazy" }](img/cap06/esquema-problema-6-70.png)

**6.70** — R = 100 kΩ; C = 0.2 µF

Integrador inversor (R en la entrada, C de la salida a la entrada inversora) con RC = 20 ms. *Nota: Diseño posible, comprobado en la prueba con la netlist problema-6-70.cir; hay otros.*

??? note "Desarrollo del problema 6.70"

    --8<-- "src/course/respuestas/cap06/desarrollo/problema_6_70.md"

??? example "Código del problema 6.70"

    === "Python"

        ```python title="problema_6_70.py"
        --8<-- "src/course/respuestas/cap06/problemas/problema_6_70.py"
        ```

    === "Octave"

        ```matlab title="problema_6_70.m"
        --8<-- "src/course/respuestas/cap06/problemas/problema_6_70.m"
        ```

</div>

<div class="problema" id="p6-71" markdown>

[![Esquema del problema 6.71](img/cap06/esquema-problema-6-71.png){ align=right width="160" loading="lazy" }](img/cap06/esquema-problema-6-71.png)

**6.71** — R1 = 500 kΩ; R2 = 125 kΩ; R3 = 50 kΩ

Integrador sumador: cada entrada por su resistor a la entrada inversora y C de realimentación. *Nota: Diseño posible, comprobado en la prueba con la netlist problema-6-71.cir; hay otros.*

??? note "Desarrollo del problema 6.71"

    --8<-- "src/course/respuestas/cap06/desarrollo/problema_6_71.md"

??? example "Código del problema 6.71"

    === "Python"

        ```python title="problema_6_71.py"
        --8<-- "src/course/respuestas/cap06/problemas/problema_6_71.py"
        ```

    === "Octave"

        ```matlab title="problema_6_71.m"
        --8<-- "src/course/respuestas/cap06/problemas/problema_6_71.m"
        ```

</div>

<div class="problema" id="p6-72" markdown>

[![Figura 6.89 del libro](img/cap06/fig-6-89.png){ align=right width="160" loading="lazy" }](img/cap06/fig-6-89.png)

**6.72** — vo(1.5 ms) = 5.625 mV

Dos integradores inversores: el primero da una rampa y el segundo una parábola.

??? note "Desarrollo del problema 6.72"

    --8<-- "src/course/respuestas/cap06/desarrollo/problema_6_72.md"

??? example "Código del problema 6.72"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap06/problemas/problema_6_72.cir"
        ```

    === "Python"

        ```python title="problema_6_72.py"
        --8<-- "src/course/respuestas/cap06/problemas/problema_6_72.py"
        ```

    === "Octave"

        ```matlab title="problema_6_72.m"
        --8<-- "src/course/respuestas/cap06/problemas/problema_6_72.m"
        ```

</div>

<div class="problema" id="p6-73" markdown>

[![Figura 6.90 del libro](img/cap06/fig-6-90.png){ align=right width="160" loading="lazy" }](img/cap06/fig-6-90.png)

**6.73** — vo(t) = $v_o=\dfrac{2}{RC}\displaystyle\int_0^t v_i\,dt$

Ganancia 2 del no inversor y LCK en la entrada no inversora: la corriente de C es vi/R.

??? note "Desarrollo del problema 6.73"

    --8<-- "src/course/respuestas/cap06/desarrollo/problema_6_73.md"

??? example "Código del problema 6.73"

    === "Python"

        ```python title="problema_6_73.py"
        --8<-- "src/course/respuestas/cap06/problemas/problema_6_73.py"
        ```

    === "Octave"

        ```matlab title="problema_6_73.m"
        --8<-- "src/course/respuestas/cap06/problemas/problema_6_73.m"
        ```

</div>

<div class="problema" id="p6-74" markdown>

[![Figura 6.91 del libro](img/cap06/fig-6-91.png){ align=right width="160" loading="lazy" }](img/cap06/fig-6-91.png)

**6.74** — vo(t) = −2 en 0 < t < 1 s; 2 en 1 < t < 3 s; −2 en 3 < t < 4 s mV

vo = −RC dvi/dt, con RC = 0.2 ms y pendientes de ±10 V/s.

??? note "Desarrollo del problema 6.74"

    --8<-- "src/course/respuestas/cap06/desarrollo/problema_6_74.md"

??? example "Código del problema 6.74"

    === "Python"

        ```python title="problema_6_74.py"
        --8<-- "src/course/respuestas/cap06/problemas/problema_6_74.py"
        ```

    === "Octave"

        ```matlab title="problema_6_74.m"
        --8<-- "src/course/respuestas/cap06/problemas/problema_6_74.m"
        ```

</div>

<div class="problema" id="p6-75" markdown>

[![Esquema del problema 6.75](img/cap06/esquema-problema-6-75.png){ align=right width="160" loading="lazy" }](img/cap06/esquema-problema-6-75.png)

**6.75** — vo = −30 mV

vo = −RC dvi/dt, con RC = 2.5 s.

??? note "Desarrollo del problema 6.75"

    --8<-- "src/course/respuestas/cap06/desarrollo/problema_6_75.md"

??? example "Código del problema 6.75"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap06/problemas/problema_6_75.cir"
        ```

    === "Python"

        ```python title="problema_6_75.py"
        --8<-- "src/course/respuestas/cap06/problemas/problema_6_75.py"
        ```

    === "Octave"

        ```matlab title="problema_6_75.m"
        --8<-- "src/course/respuestas/cap06/problemas/problema_6_75.m"
        ```

</div>

<div class="problema" id="p6-76" markdown>

[![Esquema del problema 6.76](img/cap06/esquema-problema-6-76.png){ align=right width="160" loading="lazy" }](img/cap06/esquema-problema-6-76.png)

**6.76** — vo(t) = −10 en 0 < t < 5 ms; 5 en 5 < t < 15 ms V

vo = −RC dvi/dt, con RC = 0.5 s.

??? note "Desarrollo del problema 6.76"

    --8<-- "src/course/respuestas/cap06/desarrollo/problema_6_76.md"

??? example "Código del problema 6.76"

    === "Python"

        ```python title="problema_6_76.py"
        --8<-- "src/course/respuestas/cap06/problemas/problema_6_76.py"
        ```

    === "Octave"

        ```matlab title="problema_6_76.m"
        --8<-- "src/course/respuestas/cap06/problemas/problema_6_76.m"
        ```

</div>

<div class="problema" id="p6-77" markdown>

[![Figura 6.92 del libro](img/cap06/fig-6-92.png){ align=right width="160" loading="lazy" }](img/cap06/fig-6-92.png)

**6.77** — vi(t) = $-4-4t$ en 0 < t < 1 s; $4t-4$ en 1 < t < 3 s; $12-4t$ en 3 < t < 4 s V

vi = −(Ri/Rf)vo − RiC dvo/dt por tramos; hay saltos de 8 V en t = 1 s y t = 3 s.

??? note "Desarrollo del problema 6.77"

    --8<-- "src/course/respuestas/cap06/desarrollo/problema_6_77.md"

??? example "Código del problema 6.77"

    === "Python"

        ```python title="problema_6_77.py"
        --8<-- "src/course/respuestas/cap06/problemas/problema_6_77.py"
        ```

    === "Octave"

        ```matlab title="problema_6_77.m"
        --8<-- "src/course/respuestas/cap06/problemas/problema_6_77.m"
        ```

</div>

<div class="problema" id="p6-78" markdown>

[![Esquema del problema 6.78](img/cap06/esquema-problema-6-78.png){ align=right width="160" loading="lazy" }](img/cap06/esquema-problema-6-78.png)

**6.78** — integrador A = entradas 10 sen 2t por 1 MΩ, x por 500 kΩ y −v por 1 MΩ; C = 1 µF; x(0) = 0; integrador B = entrada x por 1 MΩ; C = 1 µF; salida v con v(0) = 2 V; inversor = 1 MΩ y 1 MΩ: da −v

Se despeja la derivada mayor y se integra dos veces; la realimentación de x da el término 2v'. *Nota: El enunciado da la segunda condición inicial como vo(0) = 0; se la toma como v'o(0) = 0. Diseño posible, comprobado en la prueba con la netlist problema-6-78.cir; hay otros.*

??? note "Desarrollo del problema 6.78"

    --8<-- "src/course/respuestas/cap06/desarrollo/problema_6_78.md"

??? example "Código del problema 6.78"

    === "Python"

        ```python title="problema_6_78.py"
        --8<-- "src/course/respuestas/cap06/problemas/problema_6_78.py"
        ```

    === "Octave"

        ```matlab title="problema_6_78.m"
        --8<-- "src/course/respuestas/cap06/problemas/problema_6_78.m"
        ```

</div>

<div class="problema" id="p6-79" markdown>

[![Esquema del problema 6.79](img/cap06/esquema-problema-6-79.png){ align=right width="160" loading="lazy" }](img/cap06/esquema-problema-6-79.png)

**6.79** — integrador = f por 1 MΩ y w por 250 kΩ; C = 1 µF; w(0) = −1 V; inversor = 1 MΩ y 1 MΩ: y = −w

y' = f − 4y integrado con realimentación de la salida (peso 4). *Nota: El enunciado da la condición inicial como v(0); se la toma como y(0). Diseño posible, comprobado en la prueba con la netlist problema-6-79.cir; hay otros.*

??? note "Desarrollo del problema 6.79"

    --8<-- "src/course/respuestas/cap06/desarrollo/problema_6_79.md"

??? example "Código del problema 6.79"

    === "Python"

        ```python title="problema_6_79.py"
        --8<-- "src/course/respuestas/cap06/problemas/problema_6_79.py"
        ```

    === "Octave"

        ```matlab title="problema_6_79.m"
        --8<-- "src/course/respuestas/cap06/problemas/problema_6_79.m"
        ```

</div>

<div class="problema" id="p6-80" markdown>

[![Figura 6.93 del libro](img/cap06/fig-6-93.png){ align=right width="160" loading="lazy" }](img/cap06/fig-6-93.png)

**6.80** — ecuación = $\dfrac{d^2v_o}{dt^2}+5\dfrac{dv_o}{dt}+2v_o=f(t)$

Se sigue la señal: cada integrador con RC = 1 s cambia el signo e integra; el sumador pondera. *Nota: La figura une el terminal −f(t) al nodo de suma sin resistor; se lo toma como entrada de peso 1 (1 MΩ, igual que Rf).*

??? note "Desarrollo del problema 6.80"

    --8<-- "src/course/respuestas/cap06/desarrollo/problema_6_80.md"

??? example "Código del problema 6.80"

    === "Python"

        ```python title="problema_6_80.py"
        --8<-- "src/course/respuestas/cap06/problemas/problema_6_80.py"
        ```

    === "Octave"

        ```matlab title="problema_6_80.m"
        --8<-- "src/course/respuestas/cap06/problemas/problema_6_80.m"
        ```

</div>

<div class="problema" id="p6-81" markdown>

[![Esquema del problema 6.81](img/cap06/esquema-problema-6-81.png){ align=right width="160" loading="lazy" }](img/cap06/esquema-problema-6-81.png)

**6.81** — integrador A = f por 500 kΩ y v por 200 kΩ; C = 1 µF: da v'; integrador B = v' por 1 MΩ; C = 1 µF: da −v; inversor = 1 MΩ y 1 MΩ: da v

v'' = −2f − 5v integrado dos veces; los pesos 2 y 5 resultan de R = 1/(peso·C). *Nota: Sin condiciones iniciales dadas, los capacitores parten descargados. Diseño posible, comprobado en la prueba con la netlist problema-6-81.cir; hay otros.*

??? note "Desarrollo del problema 6.81"

    --8<-- "src/course/respuestas/cap06/desarrollo/problema_6_81.md"

??? example "Código del problema 6.81"

    === "Python"

        ```python title="problema_6_81.py"
        --8<-- "src/course/respuestas/cap06/problemas/problema_6_81.py"
        ```

    === "Octave"

        ```matlab title="problema_6_81.m"
        --8<-- "src/course/respuestas/cap06/problemas/problema_6_81.m"
        ```

</div>

<div class="problema" id="p6-82" markdown>

[![Esquema del problema 6.82](img/cap06/esquema-problema-6-82.png){ align=right width="160" loading="lazy" }](img/cap06/esquema-problema-6-82.png)

**6.82** — Ri = 100 kΩ; Rf = 900 kΩ; C = 5 µF

No inversor con impedancia de realimentación Rf + 1/(sC): 1 + Rf/Ri = 10 y 1/(RiC) = 2. *Nota: Diseño posible, comprobado en la prueba con la netlist problema-6-82.cir; hay otros.*

??? note "Desarrollo del problema 6.82"

    --8<-- "src/course/respuestas/cap06/desarrollo/problema_6_82.md"

??? example "Código del problema 6.82"

    === "Python"

        ```python title="problema_6_82.py"
        --8<-- "src/course/respuestas/cap06/problemas/problema_6_82.py"
        ```

    === "Octave"

        ```matlab title="problema_6_82.m"
        --8<-- "src/course/respuestas/cap06/problemas/problema_6_82.m"
        ```

</div>

## Mayor extensión

<div class="problema" id="p6-83" markdown>

**6.83** — capacitores = 16; C banco = 40 µF; conexión = 8 ramas en paralelo, cada una con 2 capacitores en serie

La serie reparte la tensión (300 V cada uno) y el paralelo suma la capacitancia.

??? note "Desarrollo del problema 6.83"

    --8<-- "src/course/respuestas/cap06/desarrollo/problema_6_83.md"

??? example "Código del problema 6.83"

    === "Python"

        ```python title="problema_6_83.py"
        --8<-- "src/course/respuestas/cap06/problemas/problema_6_83.py"
        ```

    === "Octave"

        ```matlab title="problema_6_83.m"
        --8<-- "src/course/respuestas/cap06/problemas/problema_6_83.m"
        ```

</div>

<div class="problema" id="p6-84" markdown>

**6.84** — p(t) = $0.2\pi\sin(2\pi t)\sin^2(\pi t)$ µW; p(0.5 s) = 0 W; w(0.5 s) = 100 nJ

v = L di/dt, p = v·i, w = Li²/2; en t = 0.5 s la corriente es máxima y di/dt = 0.

??? note "Desarrollo del problema 6.84"

    --8<-- "src/course/respuestas/cap06/desarrollo/problema_6_84.md"

??? example "Código del problema 6.84"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap06/problemas/problema_6_84.cir"
        ```

    === "Python"

        ```python title="problema_6_84.py"
        --8<-- "src/course/respuestas/cap06/problemas/problema_6_84.py"
        ```

    === "Octave"

        ```matlab title="problema_6_84.m"
        --8<-- "src/course/respuestas/cap06/problemas/problema_6_84.m"
        ```

</div>

<div class="problema" id="p6-85" markdown>

[![Figura 6.94 del libro](img/cap06/fig-6-94.png){ align=right width="160" loading="lazy" }](img/cap06/fig-6-94.png)

**6.85** — componente = reactor (inductor); L = 1.25 mH

v = L di/dt: L = 5 V/(4 A/1 ms).

??? note "Desarrollo del problema 6.85"

    --8<-- "src/course/respuestas/cap06/desarrollo/problema_6_85.md"

??? example "Código del problema 6.85"

    === "Python"

        ```python title="problema_6_85.py"
        --8<-- "src/course/respuestas/cap06/problemas/problema_6_85.py"
        ```

    === "Octave"

        ```matlab title="problema_6_85.m"
        --8<-- "src/course/respuestas/cap06/problemas/problema_6_85.m"
        ```

</div>

<div class="problema" id="p6-86" markdown>

[![Esquema del problema 6.86](img/cap06/esquema-problema-6-86.png){ align=right width="160" loading="lazy" }](img/cap06/esquema-problema-6-86.png)

**6.86** — v(t) = $(0.4+20t)e^{-10t}$ V

v = Ri + L di/dt = 24te^(−10t) + 0.4(1 − 10t)e^(−10t).

??? note "Desarrollo del problema 6.86"

    --8<-- "src/course/respuestas/cap06/desarrollo/problema_6_86.md"

??? example "Código del problema 6.86"

    === "Python"

        ```python title="problema_6_86.py"
        --8<-- "src/course/respuestas/cap06/problemas/problema_6_86.py"
        ```

    === "Octave"

        ```matlab title="problema_6_86.m"
        --8<-- "src/course/respuestas/cap06/problemas/problema_6_86.m"
        ```

</div>
