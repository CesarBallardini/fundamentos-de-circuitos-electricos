# Respuestas del capítulo 14: Respuestas en frecuencia

Respuestas de todos los problemas de fin de capítulo, calculadas con las soluciones de
`src/course/respuestas/cap14/soluciones_cap14.py` y verificadas por sus pruebas.
No provienen del apéndice de respuestas del libro.
Las magnitudes van en unidades del SI y los fasores en forma polar (módulo∠ángulo).
La caja «Código del problema» de cada problema trae su planteo en ngspice (si tiene un circuito), Python
y Octave: tres programas sueltos, que se pueden copiar y correr por separado, y que las pruebas comparan
con estas respuestas.
Los problemas desarrollados tienen además la caja «Desarrollo del problema», con el planteo, las
ecuaciones, la solución y su verificación.

## Sección 14.2

<div class="problema" id="p14-1" markdown>

[![Figura 14.68 del libro](img/cap14/fig-14-68.png){ align=right width="160" loading="lazy" }](img/cap14/fig-14-68.png)

**14.1** — H(ω) = $\frac{j\omega/\omega_0}{1 + j\omega/\omega_0}$; H(0) = 0; H(∞) = 1

Divisor de tensión entre C y R; es un pasaaltas con esquina en ω0 = 1/RC.

??? note "Desarrollo del problema 14.1"

    --8<-- "src/course/respuestas/cap14/desarrollo/problema_14_1.md"

??? example "Código del problema 14.1"

    === "Python"

        ```python title="problema_14_1.py"
        --8<-- "src/course/respuestas/cap14/problemas/problema_14_1.py"
        ```

    === "Octave"

        ```matlab title="problema_14_1.m"
        --8<-- "src/course/respuestas/cap14/problemas/problema_14_1.m"
        ```

</div>

<div class="problema" id="p14-2" markdown>

[![Figura 14.69 del libro](img/cap14/fig-14-69.png){ align=right width="160" loading="lazy" }](img/cap14/fig-14-69.png)

**14.2** — H(s) = $\frac{0.1667s}{s + 0.6667}$; H(0) = 0; H(∞) = 0.1667

Divisor de tensión: Vo = 2·I con I = Vi/(12 + 8/s). *Nota: La figura rotula la fuente como Vo; se toma como la entrada Vi. Vo es la tensión del resistor de 2 Ω solo, como marcan sus signos.*

??? note "Desarrollo del problema 14.2"

    --8<-- "src/course/respuestas/cap14/desarrollo/problema_14_2.md"

??? example "Código del problema 14.2"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap14/problemas/problema_14_2.cir"
        ```

    === "Python"

        ```python title="problema_14_2.py"
        --8<-- "src/course/respuestas/cap14/problemas/problema_14_2.py"
        ```

    === "Octave"

        ```matlab title="problema_14_2.m"
        --8<-- "src/course/respuestas/cap14/problemas/problema_14_2.m"
        ```

</div>

<div class="problema" id="p14-3" markdown>

[![Figura 14.70 del libro](img/cap14/fig-14-70.png){ align=right width="160" loading="lazy" }](img/cap14/fig-14-70.png)

**14.3** — H(s) = $\frac{5s}{s^{2} + 8s + 5}$; H(0) = 0; H(∞) = 0

Análisis nodal en s (exacto).

??? note "Desarrollo del problema 14.3"

    --8<-- "src/course/respuestas/cap14/desarrollo/problema_14_3.md"

??? example "Código del problema 14.3"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap14/problemas/problema_14_3.cir"
        ```

    === "Python"

        ```python title="problema_14_3.py"
        --8<-- "src/course/respuestas/cap14/problemas/problema_14_3.py"
        ```

    === "Octave"

        ```matlab title="problema_14_3.m"
        --8<-- "src/course/respuestas/cap14/problemas/problema_14_3.m"
        ```

</div>

<div class="problema" id="p14-4" markdown>

[![Figura 14.71 del libro](img/cap14/fig-14-71.png){ align=right width="160" loading="lazy" }](img/cap14/fig-14-71.png)

**14.4** — a) H(ω) = $\frac{R}{R - \omega^2 RLC + j\omega L}$; b) H(ω) = $\frac{j\omega RC - \omega^2 LC}{1 - \omega^2 LC + j\omega RC}$

Divisores de tensión; a) es un pasabajas de segundo orden y b) un pasaaltas.

??? note "Desarrollo del problema 14.4"

    --8<-- "src/course/respuestas/cap14/desarrollo/problema_14_4.md"

??? example "Código del problema 14.4"

    === "Python"

        ```python title="problema_14_4.py"
        --8<-- "src/course/respuestas/cap14/problemas/problema_14_4.py"
        ```

    === "Octave"

        ```matlab title="problema_14_4.m"
        --8<-- "src/course/respuestas/cap14/problemas/problema_14_4.m"
        ```

</div>

<div class="problema" id="p14-5" markdown>

[![Figura 14.72 del libro](img/cap14/fig-14-72.png){ align=right width="160" loading="lazy" }](img/cap14/fig-14-72.png)

**14.5** — a) H(s) = $\frac{sRL}{R R_s + sL(R + R_s)}$; b) H(s) = $\frac{R}{s^2 RLC + sL + R}$

Divisores de tensión con las impedancias en s.

??? note "Desarrollo del problema 14.5"

    --8<-- "src/course/respuestas/cap14/desarrollo/problema_14_5.md"

??? example "Código del problema 14.5"

    === "Python"

        ```python title="problema_14_5.py"
        --8<-- "src/course/respuestas/cap14/problemas/problema_14_5.py"
        ```

    === "Octave"

        ```matlab title="problema_14_5.m"
        --8<-- "src/course/respuestas/cap14/problemas/problema_14_5.m"
        ```

</div>

<div class="problema" id="p14-6" markdown>

[![Figura 14.73 del libro](img/cap14/fig-14-73.png){ align=right width="160" loading="lazy" }](img/cap14/fig-14-73.png)

**14.6** — H(s) = $\frac{s}{s^{2} + 3s + 1}$; H(0) = 0; H(∞) = 0

Análisis nodal en s; Io = Vb/1 Ω.

??? note "Desarrollo del problema 14.6"

    --8<-- "src/course/respuestas/cap14/desarrollo/problema_14_6.md"

??? example "Código del problema 14.6"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap14/problemas/problema_14_6.cir"
        ```

    === "Python"

        ```python title="problema_14_6.py"
        --8<-- "src/course/respuestas/cap14/problemas/problema_14_6.py"
        ```

    === "Octave"

        ```matlab title="problema_14_6.m"
        --8<-- "src/course/respuestas/cap14/problemas/problema_14_6.m"
        ```

</div>

## Sección 14.3

<div class="problema" id="p14-7" markdown>

**14.7** — a) |H| = 1.006; b) |H| = 0.4898; c) |H| = $1.718\times 10^{5}$

Definición del decibel para tensiones: HdB = 20·log10|H|. *Nota: En c) se entiende 104.7 dB.*

??? note "Desarrollo del problema 14.7"

    --8<-- "src/course/respuestas/cap14/desarrollo/problema_14_7.md"

??? example "Código del problema 14.7"

    === "Python"

        ```python title="problema_14_7.py"
        --8<-- "src/course/respuestas/cap14/problemas/problema_14_7.py"
        ```

    === "Octave"

        ```matlab title="problema_14_7.m"
        --8<-- "src/course/respuestas/cap14/problemas/problema_14_7.m"
        ```

</div>

<div class="problema" id="p14-8" markdown>

**14.8** — a) HdB = −26.02 dB; a) fase = 0°; b) HdB = 41.94 dB; b) fase = 0°; c) HdB = 13.01 dB; c) fase = 63.43°; d) HdB = 13.52 dB; d) fase = −34.7°

Se evalúa cada H en jω = j y se toma 20·log10|H| y el ángulo.

??? note "Desarrollo del problema 14.8"

    --8<-- "src/course/respuestas/cap14/desarrollo/problema_14_8.md"

??? example "Código del problema 14.8"

    === "Python"

        ```python title="problema_14_8.py"
        --8<-- "src/course/respuestas/cap14/problemas/problema_14_8.py"
        ```

    === "Octave"

        ```matlab title="problema_14_8.m"
        --8<-- "src/course/respuestas/cap14/problemas/problema_14_8.m"
        ```

</div>

## Sección 14.4

<div class="problema" id="p14-9" markdown>

**14.9** — forma estándar = $\frac{1}{(1 + j\omega)(1 + j\omega/10)}$; esquinas = 1, 10 rad/s; pendientes de la asíntota = 0, −20, −40 dB/década; |H| en las esquinas = −3.054, −23.05 dB; fase en las esquinas = −50.71, −129.3°; fase en ω → 0 y en ω → ∞ = 0, −180°

Polos y ceros de H(s); cada uno da una esquina y cambia la pendiente en ±20 dB/década.

??? note "Desarrollo del problema 14.9"

    --8<-- "src/course/respuestas/cap14/desarrollo/problema_14_9.md"

??? example "Código del problema 14.9"

    === "Python"

        ```python title="problema_14_9.py"
        --8<-- "src/course/respuestas/cap14/problemas/problema_14_9.py"
        ```

    === "Octave"

        ```matlab title="problema_14_9.m"
        --8<-- "src/course/respuestas/cap14/problemas/problema_14_9.m"
        ```

</div>

<div class="problema" id="p14-10" markdown>

**14.10** — forma estándar = $\frac{10}{j\omega(1 + j\omega/5)}$; esquinas = 5 rad/s; pendientes de la asíntota = −20, −40 dB/década; |H| en las esquinas = 3.01 dB; fase en las esquinas = −135°; fase en ω → 0 y en ω → ∞ = −90, −180°

Polos y ceros de H(s); cada uno da una esquina y cambia la pendiente en ±20 dB/década.

??? note "Desarrollo del problema 14.10"

    --8<-- "src/course/respuestas/cap14/desarrollo/problema_14_10.md"

??? example "Código del problema 14.10"

    === "Python"

        ```python title="problema_14_10.py"
        --8<-- "src/course/respuestas/cap14/problemas/problema_14_10.py"
        ```

    === "Octave"

        ```matlab title="problema_14_10.m"
        --8<-- "src/course/respuestas/cap14/problemas/problema_14_10.m"
        ```

</div>

<div class="problema" id="p14-11" markdown>

**14.11** — forma estándar = $\frac{5(1 + j\omega/10)}{j\omega(1 + j\omega/2)}$; esquinas = 2, 10 rad/s; pendientes de la asíntota = −20, −40, −20 dB/década; |H| en las esquinas = 5.119, −17.16 dB; fase en las esquinas = −123.7, −123.7°; fase en ω → 0 y en ω → ∞ = −90, −90°

Polos y ceros de H(s); cada uno da una esquina y cambia la pendiente en ±20 dB/década.

??? note "Desarrollo del problema 14.11"

    --8<-- "src/course/respuestas/cap14/desarrollo/problema_14_11.md"

??? example "Código del problema 14.11"

    === "Python"

        ```python title="problema_14_11.py"
        --8<-- "src/course/respuestas/cap14/problemas/problema_14_11.py"
        ```

    === "Octave"

        ```matlab title="problema_14_11.m"
        --8<-- "src/course/respuestas/cap14/problemas/problema_14_11.m"
        ```

</div>

<div class="problema" id="p14-12" markdown>

**14.12** — forma estándar = $\frac{0.1(1 + j\omega)}{j\omega(1 + j\omega/10)}$; esquinas = 1, 10 rad/s; pendientes de la asíntota = −20, 0, −20 dB/década; |H| en las esquinas = −17.03, −22.97 dB; fase en las esquinas = −50.71, −50.71°; fase en ω → 0 y en ω → ∞ = −90, −90°

Polos y ceros de H(s); cada uno da una esquina y cambia la pendiente en ±20 dB/década.

??? note "Desarrollo del problema 14.12"

    --8<-- "src/course/respuestas/cap14/desarrollo/problema_14_12.md"

??? example "Código del problema 14.12"

    === "Python"

        ```python title="problema_14_12.py"
        --8<-- "src/course/respuestas/cap14/problemas/problema_14_12.py"
        ```

    === "Octave"

        ```matlab title="problema_14_12.m"
        --8<-- "src/course/respuestas/cap14/problemas/problema_14_12.m"
        ```

</div>

<div class="problema" id="p14-13" markdown>

**14.13** — forma estándar = $\frac{0.1(1 + j\omega)}{(j\omega)^{2}(1 + j\omega/10)}$; esquinas = 1, 10 rad/s; pendientes de la asíntota = −40, −20, −40 dB/década; |H| en las esquinas = −17.03, −42.97 dB; fase en las esquinas = −140.7, −140.7°; fase en ω → 0 y en ω → ∞ = −180, −180°

Polos y ceros de H(s); cada uno da una esquina y cambia la pendiente en ±20 dB/década.

??? note "Desarrollo del problema 14.13"

    --8<-- "src/course/respuestas/cap14/desarrollo/problema_14_13.md"

??? example "Código del problema 14.13"

    === "Python"

        ```python title="problema_14_13.py"
        --8<-- "src/course/respuestas/cap14/problemas/problema_14_13.py"
        ```

    === "Octave"

        ```matlab title="problema_14_13.m"
        --8<-- "src/course/respuestas/cap14/problemas/problema_14_13.m"
        ```

</div>

<div class="problema" id="p14-14" markdown>

**14.14** — forma estándar = $\frac{2(1 + j\omega)}{j\omega(1 + j\omega/5)^{2}}$; esquinas = 1, 5 rad/s; pendientes de la asíntota = −20, 0, −40 dB/década; |H| en las esquinas = 8.69, 0.1703 dB; fase en las esquinas = −67.62, −101.3°; fase en ω → 0 y en ω → ∞ = −90, −180°

Polos y ceros de H(s); cada uno da una esquina y cambia la pendiente en ±20 dB/década.

??? note "Desarrollo del problema 14.14"

    --8<-- "src/course/respuestas/cap14/desarrollo/problema_14_14.md"

??? example "Código del problema 14.14"

    === "Python"

        ```python title="problema_14_14.py"
        --8<-- "src/course/respuestas/cap14/problemas/problema_14_14.py"
        ```

    === "Octave"

        ```matlab title="problema_14_14.m"
        --8<-- "src/course/respuestas/cap14/problemas/problema_14_14.m"
        ```

</div>

<div class="problema" id="p14-15" markdown>

**14.15** — forma estándar = $\frac{2(1 + j\omega)}{(1 + j\omega/2)(1 + j\omega/10)}$; esquinas = 1, 2, 10 rad/s; pendientes de la asíntota = 0, 20, 0, −20 dB/década; |H| en las esquinas = 8.019, 9.83, 8.904 dB; fase en las esquinas = 12.72, 7.125, −39.4°; fase en ω → 0 y en ω → ∞ = 0, −90°

Polos y ceros de H(s); cada uno da una esquina y cambia la pendiente en ±20 dB/década.

??? note "Desarrollo del problema 14.15"

    --8<-- "src/course/respuestas/cap14/desarrollo/problema_14_15.md"

??? example "Código del problema 14.15"

    === "Python"

        ```python title="problema_14_15.py"
        --8<-- "src/course/respuestas/cap14/problemas/problema_14_15.py"
        ```

    === "Octave"

        ```matlab title="problema_14_15.m"
        --8<-- "src/course/respuestas/cap14/problemas/problema_14_15.m"
        ```

</div>

<div class="problema" id="p14-16" markdown>

**14.16** — forma estándar = $\frac{0.625}{j\omega\left[1 + j0.0625\omega + (j\omega/4)^{2}\right]}$; esquinas = 4 rad/s; pendientes de la asíntota = −20, −60 dB/década; |H| en las esquinas = −4.082 dB; fase en las esquinas = −180°; fase en ω → 0 y en ω → ∞ = −90, −270°

Polo en el origen y polo cuadrático (ωn = 4 rad/s, ζ = 0.125): −40 dB/década más desde ωn. *Nota: Con ζ = 0.125 la curva real tiene un pico de casi 12 dB sobre la asíntota cerca de 4 rad/s.*

??? note "Desarrollo del problema 14.16"

    --8<-- "src/course/respuestas/cap14/desarrollo/problema_14_16.md"

??? example "Código del problema 14.16"

    === "Python"

        ```python title="problema_14_16.py"
        --8<-- "src/course/respuestas/cap14/problemas/problema_14_16.py"
        ```

    === "Octave"

        ```matlab title="problema_14_16.m"
        --8<-- "src/course/respuestas/cap14/problemas/problema_14_16.m"
        ```

</div>

<div class="problema" id="p14-17" markdown>

**14.17** — forma estándar = $\frac{0.25j\omega}{(1 + j\omega)(1 + j\omega/2)^{2}}$; esquinas = 1, 2 rad/s; pendientes de la asíntota = 20, 0, −40 dB/década; |H| en las esquinas = −16.99, −19.03 dB; fase en las esquinas = −8.13, −63.43°; fase en ω → 0 y en ω → ∞ = 90, −180°

Polos y ceros de H(s); cada uno da una esquina y cambia la pendiente en ±20 dB/década.

??? note "Desarrollo del problema 14.17"

    --8<-- "src/course/respuestas/cap14/desarrollo/problema_14_17.md"

??? example "Código del problema 14.17"

    === "Python"

        ```python title="problema_14_17.py"
        --8<-- "src/course/respuestas/cap14/problemas/problema_14_17.py"
        ```

    === "Octave"

        ```matlab title="problema_14_17.m"
        --8<-- "src/course/respuestas/cap14/problemas/problema_14_17.m"
        ```

</div>

<div class="problema" id="p14-18" markdown>

**14.18** — H(0) = 0.8; ω = 0.5, 0.75, 1, 2, 5, 10 rad/s; |H| = −10.25, −22.55, −12.5, −2.893, −1.469, −4.519 dB; fase = −53.9, −1.923, 58.57, 31.77, −17.43, −48.07°; ω del mínimo de |H| = 0.7551 rad/s; |H| mínimo = −22.57 dB

Se evalúa H(jω) (en lugar de MATLAB, con Python); el mínimo, en una grilla fina.

??? note "Desarrollo del problema 14.18"

    --8<-- "src/course/respuestas/cap14/desarrollo/problema_14_18.md"

??? example "Código del problema 14.18"

    === "Python"

        ```python title="problema_14_18.py"
        --8<-- "src/course/respuestas/cap14/problemas/problema_14_18.py"
        ```

    === "Octave"

        ```matlab title="problema_14_18.m"
        --8<-- "src/course/respuestas/cap14/problemas/problema_14_18.m"
        ```

</div>

<div class="problema" id="p14-19" markdown>

**14.19** — forma estándar = $\frac{0.0125j\omega}{(1 + j\omega/10)(1 + j\omega/20)(1 + j\omega/40)}$; esquinas = 10, 20, 40 rad/s; pendientes de la asíntota = 20, 0, −20, −40 dB/década; |H| en las esquinas = −22.3, −23.01, −28.33 dB; fase en las esquinas = 4.399, −45, −94.4°; fase en ω → 0 y en ω → ∞ = 90, −180°

Polos y ceros de H(s); cada uno da una esquina y cambia la pendiente en ±20 dB/década.

??? note "Desarrollo del problema 14.19"

    --8<-- "src/course/respuestas/cap14/desarrollo/problema_14_19.md"

??? example "Código del problema 14.19"

    === "Python"

        ```python title="problema_14_19.py"
        --8<-- "src/course/respuestas/cap14/problemas/problema_14_19.py"
        ```

    === "Octave"

        ```matlab title="problema_14_19.m"
        --8<-- "src/course/respuestas/cap14/problemas/problema_14_19.m"
        ```

</div>

<div class="problema" id="p14-20" markdown>

**14.20** — forma estándar = $\frac{0.01j\omega}{(1 + j\omega)(1 + j\omega/5)^{2}(1 + j\omega/40)}$; esquinas = 1, 5, 40 rad/s; pendientes de la asíntota = 20, 0, −40, −60 dB/década; |H| en las esquinas = −43.35, −46.26, −79.27 dB; fase en las esquinas = 20.95, −85.82, −209.3°; fase en ω → 0 y en ω → ∞ = 90, −270°

Polos y ceros de H(s); cada uno da una esquina y cambia la pendiente en ±20 dB/década.

??? note "Desarrollo del problema 14.20"

    --8<-- "src/course/respuestas/cap14/desarrollo/problema_14_20.md"

??? example "Código del problema 14.20"

    === "Python"

        ```python title="problema_14_20.py"
        --8<-- "src/course/respuestas/cap14/problemas/problema_14_20.py"
        ```

    === "Octave"

        ```matlab title="problema_14_20.m"
        --8<-- "src/course/respuestas/cap14/problemas/problema_14_20.m"
        ```

</div>

<div class="problema" id="p14-21" markdown>

**14.21** — forma estándar = $\frac{0.05j\omega(1 + j\omega/20)}{(1 + j\omega)(1 + j\omega/7.639)(1 + j\omega/52.36)}$; esquinas = 1, 7.639, 20, 52.36 rad/s; pendientes de la asíntota = 20, 0, −20, 0, −20 dB/década; |H| en las esquinas = −29.1, −28.6, −32.56, −36.89 dB; fase en las esquinas = 39.31, −24.94, −42.14, −56.51°; fase en ω → 0 y en ω → ∞ = 90, −90°

Polos y ceros de H(s); cada uno da una esquina y cambia la pendiente en ±20 dB/década. *Nota: s² + 60s + 400 = (s + 7.639)(s + 52.36): con ζ = 1.5 se trata como dos polos reales.*

??? note "Desarrollo del problema 14.21"

    --8<-- "src/course/respuestas/cap14/desarrollo/problema_14_21.md"

??? example "Código del problema 14.21"

    === "Python"

        ```python title="problema_14_21.py"
        --8<-- "src/course/respuestas/cap14/problemas/problema_14_21.py"
        ```

    === "Octave"

        ```matlab title="problema_14_21.m"
        --8<-- "src/course/respuestas/cap14/problemas/problema_14_21.m"
        ```

</div>

<div class="problema" id="p14-22" markdown>

[![Figura 14.74 del libro](img/cap14/fig-14-74.png){ align=right width="160" loading="lazy" }](img/cap14/fig-14-74.png)

**14.22** — H(ω) = $\frac{10(1 + j\omega/2)}{(1 + j\omega/20)(1 + j\omega/100)}$

Cada cambio de pendiente es un cero (+20) o un polo (−20); el nivel de cd da K.

??? note "Desarrollo del problema 14.22"

    --8<-- "src/course/respuestas/cap14/desarrollo/problema_14_22.md"

??? example "Código del problema 14.22"

    === "Python"

        ```python title="problema_14_22.py"
        --8<-- "src/course/respuestas/cap14/problemas/problema_14_22.py"
        ```

    === "Octave"

        ```matlab title="problema_14_22.m"
        --8<-- "src/course/respuestas/cap14/problemas/problema_14_22.m"
        ```

</div>

<div class="problema" id="p14-23" markdown>

[![Figura 14.75 del libro](img/cap14/fig-14-75.png){ align=right width="160" loading="lazy" }](img/cap14/fig-14-75.png)

**14.23** — H(ω) = $\frac{j\omega}{(1 + j\omega)(1 + j\omega/10)^{2}}$

Pendiente inicial de +20: cero en el origen; −20 en 1 (polo) y −40 en 10 (polo doble). *Nota: La asíntota no distingue un polo doble real de un par complejo en 10 rad/s; se toma el polo doble.*

??? note "Desarrollo del problema 14.23"

    --8<-- "src/course/respuestas/cap14/desarrollo/problema_14_23.md"

??? example "Código del problema 14.23"

    === "Python"

        ```python title="problema_14_23.py"
        --8<-- "src/course/respuestas/cap14/problemas/problema_14_23.py"
        ```

    === "Octave"

        ```matlab title="problema_14_23.m"
        --8<-- "src/course/respuestas/cap14/problemas/problema_14_23.m"
        ```

</div>

<div class="problema" id="p14-24" markdown>

[![Figura 14.76 del libro](img/cap14/fig-14-76.png){ align=right width="160" loading="lazy" }](img/cap14/fig-14-76.png)

**14.24** — H(s) = $\frac{100(1 + s/500)}{(1 + s/50)(1 + s/2122)}$

Esquinas leídas del diagrama y pendientes según los rótulos (−20 dB/década). *Nota: La figura no es coherente: bajar de 40 a 0 dB entre 50 y 500 (una década) exige −40 dB/década, no 20. Con los rótulos (es la forma de un preamplificador de fonocaptor) el tramo medio queda en 20 dB; si se respetan los niveles, H = 100(1 + s/500)²/((1 + s/50)²(1 + s/2122)). La esquina impresa «2,122» se lee 2122.*

??? note "Desarrollo del problema 14.24"

    --8<-- "src/course/respuestas/cap14/desarrollo/problema_14_24.md"

??? example "Código del problema 14.24"

    === "Python"

        ```python title="problema_14_24.py"
        --8<-- "src/course/respuestas/cap14/problemas/problema_14_24.py"
        ```

    === "Octave"

        ```matlab title="problema_14_24.m"
        --8<-- "src/course/respuestas/cap14/problemas/problema_14_24.m"
        ```

</div>

## Sección 14.5

<div class="problema" id="p14-25" markdown>

[![Esquema del problema 14.25](img/cap14/esquema-problema-14-25.png){ align=right width="160" loading="lazy" }](img/cap14/esquema-problema-14-25.png)

**14.25** — ω0 = 5000 rad/s; Z en ω0/4, ω0/2, ω0, 2ω0, 4ω0 = 2136∠−20.56°, 2022∠−8.53°, 2000, 2022∠8.53°, 2136∠20.56° Ω

Z = R + j(ωL − 1/ωC) con ω0 = 1/√(LC) = 5000 rad/s.

??? note "Desarrollo del problema 14.25"

    --8<-- "src/course/respuestas/cap14/desarrollo/problema_14_25.md"

??? example "Código del problema 14.25"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap14/problemas/problema_14_25.cir"
        ```

    === "Python"

        ```python title="problema_14_25.py"
        --8<-- "src/course/respuestas/cap14/problemas/problema_14_25.py"
        ```

    === "Octave"

        ```matlab title="problema_14_25.m"
        --8<-- "src/course/respuestas/cap14/problemas/problema_14_25.m"
        ```

</div>

<div class="problema" id="p14-26" markdown>

[![Esquema del problema 14.26](img/cap14/esquema-problema-14-26.png){ align=right width="160" loading="lazy" }](img/cap14/esquema-problema-14-26.png)

**14.26** — ω0 = $4.472\times 10^{5}$ rad/s; Q = 4969; B = 90 rad/s

R total = 3 + 6 Ω; ω0 = 1/√(LC), Q = ω0L/R, B = R/L.

??? note "Desarrollo del problema 14.26"

    --8<-- "src/course/respuestas/cap14/desarrollo/problema_14_26.md"

??? example "Código del problema 14.26"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap14/problemas/problema_14_26.cir"
        ```

    === "Python"

        ```python title="problema_14_26.py"
        --8<-- "src/course/respuestas/cap14/problemas/problema_14_26.py"
        ```

    === "Octave"

        ```matlab title="problema_14_26.m"
        --8<-- "src/course/respuestas/cap14/problemas/problema_14_26.m"
        ```

</div>

<div class="problema" id="p14-27" markdown>

[![Esquema del problema 14.27](img/cap14/esquema-problema-14-27.png){ align=right width="160" loading="lazy" }](img/cap14/esquema-problema-14-27.png)

**14.27** — R = 10 Ω; L = 1 H; C = 0.000625 F; Q = 4

B = R/L da L con la R elegida; ω0 = 1/√(LC) da C. *Nota: Diseño posible con R = 10 Ω elegida; cualquier R sirve con L = R/10 y C = 1/(1600L).*

??? note "Desarrollo del problema 14.27"

    --8<-- "src/course/respuestas/cap14/desarrollo/problema_14_27.md"

??? example "Código del problema 14.27"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap14/problemas/problema_14_27.cir"
        ```

    === "Python"

        ```python title="problema_14_27.py"
        --8<-- "src/course/respuestas/cap14/problemas/problema_14_27.py"
        ```

    === "Octave"

        ```matlab title="problema_14_27.m"
        --8<-- "src/course/respuestas/cap14/problemas/problema_14_27.m"
        ```

</div>

<div class="problema" id="p14-28" markdown>

[![Esquema del problema 14.28](img/cap14/esquema-problema-14-28.png){ align=right width="160" loading="lazy" }](img/cap14/esquema-problema-14-28.png)

**14.28** — L = 0.5 H; C = $2\times 10^{-6}$ F; Q = 50

L = R/B, C = 1/(ω0²L), Q = ω0/B.

??? note "Desarrollo del problema 14.28"

    --8<-- "src/course/respuestas/cap14/desarrollo/problema_14_28.md"

??? example "Código del problema 14.28"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap14/problemas/problema_14_28.cir"
        ```

    === "Python"

        ```python title="problema_14_28.py"
        --8<-- "src/course/respuestas/cap14/problemas/problema_14_28.py"
        ```

    === "Octave"

        ```matlab title="problema_14_28.m"
        --8<-- "src/course/respuestas/cap14/problemas/problema_14_28.m"
        ```

</div>

<div class="problema" id="p14-29" markdown>

[![Figura 14.77 del libro](img/cap14/fig-14-77.png){ align=right width="160" loading="lazy" }](img/cap14/fig-14-77.png)

**14.29** — R equivalente = 9474 Ω; ω0 = 4082 rad/s; Q = 38.68; B = 105.6 rad/s

Thevenin de la fuente: RLC en paralelo con R = 12 k ∥ 45 k; ω0 = 1/√(LC), Q = ω0RC, B = 1/RC. *Nota: La pulsación a de la fuente no interviene: ω0, Q y B son propios del circuito.*

??? note "Desarrollo del problema 14.29"

    --8<-- "src/course/respuestas/cap14/desarrollo/problema_14_29.md"

??? example "Código del problema 14.29"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap14/problemas/problema_14_29.cir"
        ```

    === "Python"

        ```python title="problema_14_29.py"
        --8<-- "src/course/respuestas/cap14/problemas/problema_14_29.py"
        ```

    === "Octave"

        ```matlab title="problema_14_29.m"
        --8<-- "src/course/respuestas/cap14/problemas/problema_14_29.m"
        ```

</div>

<div class="problema" id="p14-30" markdown>

[![Esquema del problema 14.30](img/cap14/esquema-problema-14-30.png){ align=right width="160" loading="lazy" }](img/cap14/esquema-problema-14-30.png)

**14.30** — C = $1.126\times 10^{-8}$ F; I = 6 A eficaces; Q = 47.12

En resonancia las reactancias se anulan: I = V/R; C = 1/(ω0²L), Q = ω0L/R.

??? note "Desarrollo del problema 14.30"

    --8<-- "src/course/respuestas/cap14/desarrollo/problema_14_30.md"

??? example "Código del problema 14.30"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap14/problemas/problema_14_30.cir"
        ```

    === "Python"

        ```python title="problema_14_30.py"
        --8<-- "src/course/respuestas/cap14/problemas/problema_14_30.py"
        ```

    === "Octave"

        ```matlab title="problema_14_30.m"
        --8<-- "src/course/respuestas/cap14/problemas/problema_14_30.m"
        ```

</div>

## Sección 14.6

<div class="problema" id="p14-31" markdown>

[![Esquema del problema 14.31](img/cap14/esquema-problema-14-31.png){ align=right width="160" loading="lazy" }](img/cap14/esquema-problema-14-31.png)

**14.31** — C = 0.2 F; L = 0.05 H; B = 0.5 rad/s

Q = ω0RC da C; ω0 = 1/√(LC) da L; B = ω0/Q.

??? note "Desarrollo del problema 14.31"

    --8<-- "src/course/respuestas/cap14/desarrollo/problema_14_31.md"

??? example "Código del problema 14.31"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap14/problemas/problema_14_31.cir"
        ```

    === "Python"

        ```python title="problema_14_31.py"
        --8<-- "src/course/respuestas/cap14/problemas/problema_14_31.py"
        ```

    === "Octave"

        ```matlab title="problema_14_31.m"
        --8<-- "src/course/respuestas/cap14/problemas/problema_14_31.m"
        ```

</div>

<div class="problema" id="p14-32" markdown>

[![Esquema del problema 14.32](img/cap14/esquema-problema-14-32.png){ align=right width="160" loading="lazy" }](img/cap14/esquema-problema-14-32.png)

**14.32** — Q = 13.42; ω0 = 4472 rad/s; B = 333.3 rad/s

ω0 = 1/√(LC), Q = ω0RC, B = 1/RC.

??? note "Desarrollo del problema 14.32"

    --8<-- "src/course/respuestas/cap14/desarrollo/problema_14_32.md"

??? example "Código del problema 14.32"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap14/problemas/problema_14_32.cir"
        ```

    === "Python"

        ```python title="problema_14_32.py"
        --8<-- "src/course/respuestas/cap14/problemas/problema_14_32.py"
        ```

    === "Octave"

        ```matlab title="problema_14_32.m"
        --8<-- "src/course/respuestas/cap14/problemas/problema_14_32.m"
        ```

</div>

<div class="problema" id="p14-33" markdown>

**14.33** — B = $5\times 10^{4}$ rad/s; ω1 = $5.975\times 10^{6}$ rad/s; ω2 = $6.025\times 10^{6}$ rad/s

B = ω0/Q; ω1,2 = ∓B/2 + √(ω0² + (B/2)²).

??? note "Desarrollo del problema 14.33"

    --8<-- "src/course/respuestas/cap14/desarrollo/problema_14_33.md"

??? example "Código del problema 14.33"

    === "Python"

        ```python title="problema_14_33.py"
        --8<-- "src/course/respuestas/cap14/problemas/problema_14_33.py"
        ```

    === "Octave"

        ```matlab title="problema_14_33.m"
        --8<-- "src/course/respuestas/cap14/problemas/problema_14_33.m"
        ```

</div>

<div class="problema" id="p14-34" markdown>

[![Esquema del problema 14.34](img/cap14/esquema-problema-14-34.png){ align=right width="160" loading="lazy" }](img/cap14/esquema-problema-14-34.png)

**14.34** — L = $1.421\times 10^{-5}$ H; C = $5.684\times 10^{-11}$ F

Q = R/(ω0L) = ω0RC.

??? note "Desarrollo del problema 14.34"

    --8<-- "src/course/respuestas/cap14/desarrollo/problema_14_34.md"

??? example "Código del problema 14.34"

    === "Python"

        ```python title="problema_14_34.py"
        --8<-- "src/course/respuestas/cap14/problemas/problema_14_34.py"
        ```

    === "Octave"

        ```matlab title="problema_14_34.m"
        --8<-- "src/course/respuestas/cap14/problemas/problema_14_34.m"
        ```

</div>

<div class="problema" id="p14-35" markdown>

[![Esquema del problema 14.35](img/cap14/esquema-problema-14-35.png){ align=right width="160" loading="lazy" }](img/cap14/esquema-problema-14-35.png)

**14.35** — ω0 = 1443 rad/s; B = 3.333 rad/s; Q = 433

ω0 = 1/√(LC), B = 1/RC, Q = ω0/B.

??? note "Desarrollo del problema 14.35"

    --8<-- "src/course/respuestas/cap14/desarrollo/problema_14_35.md"

??? example "Código del problema 14.35"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap14/problemas/problema_14_35.cir"
        ```

    === "Python"

        ```python title="problema_14_35.py"
        --8<-- "src/course/respuestas/cap14/problemas/problema_14_35.py"
        ```

    === "Octave"

        ```matlab title="problema_14_35.m"
        --8<-- "src/course/respuestas/cap14/problemas/problema_14_35.m"
        ```

</div>

<div class="problema" id="p14-36" markdown>

[![Esquema del problema 14.36](img/cap14/esquema-problema-14-36.png){ align=right width="160" loading="lazy" }](img/cap14/esquema-problema-14-36.png)

**14.36** — R = 40 Ω; L = $2.5\times 10^{-6}$ H; C = $1\times 10^{-5}$ F; B = 2500 rad/s; ω1 = $1.988\times 10^{5}$ rad/s; ω2 = $2.013\times 10^{5}$ rad/s

En resonancia Y = 1/R; Q = ω0RC; L = 1/(ω0²C); B = ω0/Q. *Nota: Se entiende «la mitad de la banda» como la frecuencia de resonancia, donde Y es real.*

??? note "Desarrollo del problema 14.36"

    --8<-- "src/course/respuestas/cap14/desarrollo/problema_14_36.md"

??? example "Código del problema 14.36"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap14/problemas/problema_14_36.cir"
        ```

    === "Python"

        ```python title="problema_14_36.py"
        --8<-- "src/course/respuestas/cap14/problemas/problema_14_36.py"
        ```

    === "Octave"

        ```matlab title="problema_14_36.m"
        --8<-- "src/course/respuestas/cap14/problemas/problema_14_36.m"
        ```

</div>

<div class="problema" id="p14-37" markdown>

[![Esquema del problema 14.37](img/cap14/esquema-problema-14-37.png){ align=right width="160" loading="lazy" }](img/cap14/esquema-problema-14-37.png)

**14.37** — ω0 = 5000 rad/s; Z en ω0/4, ω0/2, ω0, 2ω0, 4ω0 = 53.31∠88.47°, 133∠86.19°, 2000, 133∠−86.19°, 53.31∠−88.47° Ω

Y = 1/R + j(ωC − 1/ωL) y Z = 1/Y.

??? note "Desarrollo del problema 14.37"

    --8<-- "src/course/respuestas/cap14/desarrollo/problema_14_37.md"

??? example "Código del problema 14.37"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap14/problemas/problema_14_37.cir"
        ```

    === "Python"

        ```python title="problema_14_37.py"
        --8<-- "src/course/respuestas/cap14/problemas/problema_14_37.py"
        ```

    === "Octave"

        ```matlab title="problema_14_37.m"
        --8<-- "src/course/respuestas/cap14/problemas/problema_14_37.m"
        ```

</div>

<div class="problema" id="p14-38" markdown>

[![Figura 14.78 del libro](img/cap14/fig-14-78.png){ align=right width="160" loading="lazy" }](img/cap14/fig-14-78.png)

**14.38** — ω0 = $\frac{1}{\sqrt{LC - R^2C^2}}$

Parte imaginaria de la admitancia de entrada igual a cero. *Nota: Existe sólo si R² < L/C.*

??? note "Desarrollo del problema 14.38"

    --8<-- "src/course/respuestas/cap14/desarrollo/problema_14_38.md"

??? example "Código del problema 14.38"

    === "Python"

        ```python title="problema_14_38.py"
        --8<-- "src/course/respuestas/cap14/problemas/problema_14_38.py"
        ```

    === "Octave"

        ```matlab title="problema_14_38.m"
        --8<-- "src/course/respuestas/cap14/problemas/problema_14_38.m"
        ```

</div>

<div class="problema" id="p14-39" markdown>

[![Figura 14.79 del libro](img/cap14/fig-14-79.png){ align=right width="160" loading="lazy" }](img/cap14/fig-14-79.png)

**14.39** — ω0 = 4841 rad/s; f0 = 770.5 Hz; Z(ω0) = 800 Ω

Parte imaginaria de la admitancia igual a cero (factor de potencia unitario). *Nota: El máximo de |Z| (y de la tensión) está a una frecuencia algo mayor; véase el problema 14.91.*

??? note "Desarrollo del problema 14.39"

    --8<-- "src/course/respuestas/cap14/desarrollo/problema_14_39.md"

??? example "Código del problema 14.39"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap14/problemas/problema_14_39.cir"
        ```

    === "Python"

        ```python title="problema_14_39.py"
        --8<-- "src/course/respuestas/cap14/problemas/problema_14_39.py"
        ```

    === "Octave"

        ```matlab title="problema_14_39.m"
        --8<-- "src/course/respuestas/cap14/problemas/problema_14_39.m"
        ```

</div>

<div class="problema" id="p14-40" markdown>

[![Esquema del problema 14.40](img/cap14/esquema-problema-14-40.png){ align=right width="160" loading="lazy" }](img/cap14/esquema-problema-14-40.png)

**14.40** — C = $1.989\times 10^{-8}$ F; L = 0.0001645 H; f0 = $8.798\times 10^{4}$ Hz; B = $2.513\times 10^{4}$ rad/s; Q = 21.99

B = ω2 − ω1 = 1/RC; ω0 = √(ω1ω2); L = 1/(ω0²C); Q = ω0/B.

??? note "Desarrollo del problema 14.40"

    --8<-- "src/course/respuestas/cap14/desarrollo/problema_14_40.md"

??? example "Código del problema 14.40"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap14/problemas/problema_14_40.cir"
        ```

    === "Python"

        ```python title="problema_14_40.py"
        --8<-- "src/course/respuestas/cap14/problemas/problema_14_40.py"
        ```

    === "Octave"

        ```matlab title="problema_14_40.m"
        --8<-- "src/course/respuestas/cap14/problemas/problema_14_40.m"
        ```

</div>

<div class="problema" id="p14-41" markdown>

[![Figura 14.80 del libro](img/cap14/fig-14-80.png){ align=right width="160" loading="lazy" }](img/cap14/fig-14-80.png)

**14.41** — ω0 = 1826 rad/s; Q = 912.9; B = 2 rad/s; b) C en serie = $2\times 10^{-5}$ F

RLC en paralelo con L = 5 + 10 mH; B = 1/RC.

??? note "Desarrollo del problema 14.41"

    --8<-- "src/course/respuestas/cap14/desarrollo/problema_14_41.md"

??? example "Código del problema 14.41"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap14/problemas/problema_14_41.cir"
        ```

    === "Python"

        ```python title="problema_14_41.py"
        --8<-- "src/course/respuestas/cap14/problemas/problema_14_41.py"
        ```

    === "Octave"

        ```matlab title="problema_14_41.m"
        --8<-- "src/course/respuestas/cap14/problemas/problema_14_41.m"
        ```

</div>

<div class="problema" id="p14-42" markdown>

[![Figura 14.81 del libro](img/cap14/fig-14-81.png){ align=right width="160" loading="lazy" }](img/cap14/fig-14-81.png)

**14.42** — a) ω0 = 1.581 rad/s; a) Q = 0.1976; a) B = 8 rad/s; b) ω0 = 5000 rad/s; b) Q = 20; b) B = 250 rad/s

a) RLC en serie con R = 8 Ω; b) RLC en paralelo con C = 3 ∥ 6 µF en serie = 2 µF.

??? note "Desarrollo del problema 14.42"

    --8<-- "src/course/respuestas/cap14/desarrollo/problema_14_42.md"

??? example "Código del problema 14.42"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap14/problemas/problema_14_42.cir"
        ```

    === "Python"

        ```python title="problema_14_42.py"
        --8<-- "src/course/respuestas/cap14/problemas/problema_14_42.py"
        ```

    === "Octave"

        ```matlab title="problema_14_42.m"
        --8<-- "src/course/respuestas/cap14/problemas/problema_14_42.m"
        ```

</div>

<div class="problema" id="p14-43" markdown>

[![Figura 14.82 del libro](img/cap14/fig-14-82.png){ align=right width="160" loading="lazy" }](img/cap14/fig-14-82.png)

**14.43** — a) ω0 = $\sqrt{\frac{1}{LC} - \frac{R^2}{L^2}}$; b) ω0 = $\frac{1}{\sqrt{LC}}$

Parte imaginaria de la admitancia (o impedancia) de entrada igual a cero. *Nota: En b) la rama LC en serie se anula en 1/√(LC) y la entrada queda en cortocircuito.*

??? note "Desarrollo del problema 14.43"

    --8<-- "src/course/respuestas/cap14/desarrollo/problema_14_43.md"

??? example "Código del problema 14.43"

    === "Python"

        ```python title="problema_14_43.py"
        --8<-- "src/course/respuestas/cap14/problemas/problema_14_43.py"
        ```

    === "Octave"

        ```matlab title="problema_14_43.m"
        --8<-- "src/course/respuestas/cap14/problemas/problema_14_43.m"
        ```

</div>

<div class="problema" id="p14-44" markdown>

[![Figura 14.83 del libro](img/cap14/fig-14-83.png){ align=right width="160" loading="lazy" }](img/cap14/fig-14-83.png)

**14.44** — ω0 = 2357 rad/s; Zen(ω0) = 1 Ω

Im Y = 0 en ω0 = 1/√(LC − R²C²); Zen = 1/Re Y. *Nota: Zen(ω0) = 0.999955 Ω, apenas menos de 1 Ω: la rama del capacitor casi no consume.*

??? note "Desarrollo del problema 14.44"

    --8<-- "src/course/respuestas/cap14/desarrollo/problema_14_44.md"

??? example "Código del problema 14.44"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap14/problemas/problema_14_44.cir"
        ```

    === "Python"

        ```python title="problema_14_44.py"
        --8<-- "src/course/respuestas/cap14/problemas/problema_14_44.py"
        ```

    === "Octave"

        ```matlab title="problema_14_44.m"
        --8<-- "src/course/respuestas/cap14/problemas/problema_14_44.m"
        ```

</div>

<div class="problema" id="p14-45" markdown>

[![Figura 14.84 del libro](img/cap14/fig-14-84.png){ align=right width="160" loading="lazy" }](img/cap14/fig-14-84.png)

**14.45** — ω0 = 1414 rad/s; B = 1.067 rad/s; Q = 1326

Thevenin de la fuente: R = 30 k ∥ 50 k = 18.75 kΩ; ω0 = 1/√(LC), B = 1/RC.

??? note "Desarrollo del problema 14.45"

    --8<-- "src/course/respuestas/cap14/desarrollo/problema_14_45.md"

??? example "Código del problema 14.45"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap14/problemas/problema_14_45.cir"
        ```

    === "Python"

        ```python title="problema_14_45.py"
        --8<-- "src/course/respuestas/cap14/problemas/problema_14_45.py"
        ```

    === "Octave"

        ```matlab title="problema_14_45.m"
        --8<-- "src/course/respuestas/cap14/problemas/problema_14_45.m"
        ```

</div>

<div class="problema" id="p14-46" markdown>

[![Figura 14.85 del libro](img/cap14/fig-14-85.png){ align=right width="160" loading="lazy" }](img/cap14/fig-14-85.png)

**14.46** — H(s) = $\frac{0.5s}{s^{2} + 2s + 1}$; |H(j1)| = 0.25

Análisis nodal en s; H = Vo/I.

??? note "Desarrollo del problema 14.46"

    --8<-- "src/course/respuestas/cap14/desarrollo/problema_14_46.md"

??? example "Código del problema 14.46"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap14/problemas/problema_14_46.cir"
        ```

    === "Python"

        ```python title="problema_14_46.py"
        --8<-- "src/course/respuestas/cap14/problemas/problema_14_46.py"
        ```

    === "Octave"

        ```matlab title="problema_14_46.m"
        --8<-- "src/course/respuestas/cap14/problemas/problema_14_46.m"
        ```

</div>

## Sección 14.7

<div class="problema" id="p14-47" markdown>

[![Esquema del problema 14.47](img/cap14/esquema-problema-14-47.png){ align=right width="160" loading="lazy" }](img/cap14/esquema-problema-14-47.png)

**14.47** — H(s) = $\frac{R}{R + sL}$; fc = $7.958\times 10^{5}$ Hz

H(0) = 1 y H(∞) = 0: pasabajas; |H| = 1/√2 en ωc = R/L.

??? note "Desarrollo del problema 14.47"

    --8<-- "src/course/respuestas/cap14/desarrollo/problema_14_47.md"

??? example "Código del problema 14.47"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap14/problemas/problema_14_47.cir"
        ```

    === "Python"

        ```python title="problema_14_47.py"
        --8<-- "src/course/respuestas/cap14/problemas/problema_14_47.py"
        ```

    === "Octave"

        ```matlab title="problema_14_47.m"
        --8<-- "src/course/respuestas/cap14/problemas/problema_14_47.m"
        ```

</div>

<div class="problema" id="p14-48" markdown>

[![Figura 14.86 del libro](img/cap14/fig-14-86.png){ align=right width="160" loading="lazy" }](img/cap14/fig-14-86.png)

**14.48** — H(s) = $\frac{1}{s^{2} + 4s + 1}$; H(0) = 1; H(∞) = 0; ωc = 0.2666 rad/s

Divisor de tensión en s; ωc de |H|² = 1/2, es decir ω⁴ + 14ω² − 1 = 0.

??? note "Desarrollo del problema 14.48"

    --8<-- "src/course/respuestas/cap14/desarrollo/problema_14_48.md"

??? example "Código del problema 14.48"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap14/problemas/problema_14_48.cir"
        ```

    === "Python"

        ```python title="problema_14_48.py"
        --8<-- "src/course/respuestas/cap14/problemas/problema_14_48.py"
        ```

    === "Octave"

        ```matlab title="problema_14_48.m"
        --8<-- "src/course/respuestas/cap14/problemas/problema_14_48.m"
        ```

</div>

<div class="problema" id="p14-49" markdown>

**14.49** — ωc = 0.2 rad/s; HdB en ω = 2 = −14.02 dB; fase en ω = 2 = −84.29°

Forma 2/(1 + jω/ωc) con ωc = 0.2 rad/s; se evalúa en ω = 2.

??? note "Desarrollo del problema 14.49"

    --8<-- "src/course/respuestas/cap14/desarrollo/problema_14_49.md"

??? example "Código del problema 14.49"

    === "Python"

        ```python title="problema_14_49.py"
        --8<-- "src/course/respuestas/cap14/problemas/problema_14_49.py"
        ```

    === "Octave"

        ```matlab title="problema_14_49.m"
        --8<-- "src/course/respuestas/cap14/problemas/problema_14_49.m"
        ```

</div>

<div class="problema" id="p14-50" markdown>

[![Figura 14.87 del libro](img/cap14/fig-14-87.png){ align=right width="160" loading="lazy" }](img/cap14/fig-14-87.png)

**14.50** — tipo = pasaaltas; fc = 318.3 Hz

H(0) = 0 y H(∞) = 1; ωc = R/L = 2000 rad/s.

??? note "Desarrollo del problema 14.50"

    --8<-- "src/course/respuestas/cap14/desarrollo/problema_14_50.md"

??? example "Código del problema 14.50"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap14/problemas/problema_14_50.cir"
        ```

    === "Python"

        ```python title="problema_14_50.py"
        --8<-- "src/course/respuestas/cap14/problemas/problema_14_50.py"
        ```

    === "Octave"

        ```matlab title="problema_14_50.m"
        --8<-- "src/course/respuestas/cap14/problemas/problema_14_50.m"
        ```

</div>

<div class="problema" id="p14-51" markdown>

[![Esquema del problema 14.51](img/cap14/esquema-problema-14-51.png){ align=right width="160" loading="lazy" }](img/cap14/esquema-problema-14-51.png)

**14.51** — R = 1257 Ω

ωc = R/L. *Nota: La bobina va en serie y la salida se toma sobre R.*

??? note "Desarrollo del problema 14.51"

    --8<-- "src/course/respuestas/cap14/desarrollo/problema_14_51.md"

??? example "Código del problema 14.51"

    === "Python"

        ```python title="problema_14_51.py"
        --8<-- "src/course/respuestas/cap14/problemas/problema_14_51.py"
        ```

    === "Octave"

        ```matlab title="problema_14_51.m"
        --8<-- "src/course/respuestas/cap14/problemas/problema_14_51.m"
        ```

</div>

<div class="problema" id="p14-52" markdown>

[![Esquema del problema 14.52](img/cap14/esquema-problema-14-52.png){ align=right width="160" loading="lazy" }](img/cap14/esquema-problema-14-52.png)

**14.52** — R = $2.513\times 10^{4}$ Ω

ωc = R/L.

??? note "Desarrollo del problema 14.52"

    --8<-- "src/course/respuestas/cap14/desarrollo/problema_14_52.md"

??? example "Código del problema 14.52"

    === "Python"

        ```python title="problema_14_52.py"
        --8<-- "src/course/respuestas/cap14/problemas/problema_14_52.py"
        ```

    === "Octave"

        ```matlab title="problema_14_52.m"
        --8<-- "src/course/respuestas/cap14/problemas/problema_14_52.m"
        ```

</div>

<div class="problema" id="p14-53" markdown>

[![Esquema del problema 14.53](img/cap14/esquema-problema-14-53.png){ align=right width="160" loading="lazy" }](img/cap14/esquema-problema-14-53.png)

**14.53** — R = $1.809\times 10^{4}$ Ω; L = 2.878 H; Q = 10.49

ω0 = √(ω1ω2) = 1/√(LC); B = ω2 − ω1 = R/L; Q = ω0/B.

??? note "Desarrollo del problema 14.53"

    --8<-- "src/course/respuestas/cap14/desarrollo/problema_14_53.md"

??? example "Código del problema 14.53"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap14/problemas/problema_14_53.cir"
        ```

    === "Python"

        ```python title="problema_14_53.py"
        --8<-- "src/course/respuestas/cap14/problemas/problema_14_53.py"
        ```

    === "Octave"

        ```matlab title="problema_14_53.m"
        --8<-- "src/course/respuestas/cap14/problemas/problema_14_53.m"
        ```

</div>

<div class="problema" id="p14-54" markdown>

[![Esquema del problema 14.54](img/cap14/esquema-problema-14-54.png){ align=right width="160" loading="lazy" }](img/cap14/esquema-problema-14-54.png)

**14.54** — R = 10 Ω; L = 20 H; C = 0.0005 F

H = (s² + ω0²)/(s² + sR/L + ω0²); B = R/L = ω0/Q. *Nota: Diseño posible con R = 10 Ω elegida; cualquier R sirve con L = 2R H y C = 1/(100L).*

??? note "Desarrollo del problema 14.54"

    --8<-- "src/course/respuestas/cap14/desarrollo/problema_14_54.md"

??? example "Código del problema 14.54"

    === "Python"

        ```python title="problema_14_54.py"
        --8<-- "src/course/respuestas/cap14/problemas/problema_14_54.py"
        ```

    === "Octave"

        ```matlab title="problema_14_54.m"
        --8<-- "src/course/respuestas/cap14/problemas/problema_14_54.m"
        ```

</div>

<div class="problema" id="p14-55" markdown>

[![Esquema del problema 14.55](img/cap14/esquema-problema-14-55.png){ align=right width="160" loading="lazy" }](img/cap14/esquema-problema-14-55.png)

**14.55** — ω1 = 9802 rad/s; ω2 = $1.02\times 10^{4}$ rad/s; f1 = 1560 Hz; f2 = 1624 Hz; Q = 25

ω0 = 1/√(LC) = 10⁴ rad/s, B = R/L = 400 rad/s; ω1,2 = ∓B/2 + √(ω0² + (B/2)²).

??? note "Desarrollo del problema 14.55"

    --8<-- "src/course/respuestas/cap14/desarrollo/problema_14_55.md"

??? example "Código del problema 14.55"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap14/problemas/problema_14_55.cir"
        ```

    === "Python"

        ```python title="problema_14_55.py"
        --8<-- "src/course/respuestas/cap14/problemas/problema_14_55.py"
        ```

    === "Octave"

        ```matlab title="problema_14_55.m"
        --8<-- "src/course/respuestas/cap14/problemas/problema_14_55.m"
        ```

</div>

<div class="problema" id="p14-56" markdown>

**14.56** — a) H(s) = $\frac{sB}{s^{2} + sB + \omega_0^{2}}$; b) H(s) = $\frac{s^{2} + \omega_0^{2}}{s^{2} + sB + \omega_0^{2}}$

Divisor de tensión del RLC en serie, multiplicando por s/L; B = R/L y ω0² = 1/LC. *Nota: En a) H(jω0) = 1 y |H| = 1/√2 donde ω² − ω0² = ±ωB, de modo que B es el ancho de banda; en b) H(jω0) = 0.*

??? note "Desarrollo del problema 14.56"

    --8<-- "src/course/respuestas/cap14/desarrollo/problema_14_56.md"

??? example "Código del problema 14.56"

    === "Python"

        ```python title="problema_14_56.py"
        --8<-- "src/course/respuestas/cap14/problemas/problema_14_56.py"
        ```

    === "Octave"

        ```matlab title="problema_14_56.m"
        --8<-- "src/course/respuestas/cap14/problemas/problema_14_56.m"
        ```

</div>

<div class="problema" id="p14-57" markdown>

[![Figura 14.88 del libro](img/cap14/fig-14-88.png){ align=right width="160" loading="lazy" }](img/cap14/fig-14-88.png)

**14.57** — a) H(s) = $\frac{s}{s^{2} + 3s + 1}$; a) ω0 = 1 rad/s; a) B = 3 rad/s; b) H(s) = $\frac{s}{s^{2} + 3s + 1}$; b) ω0 = 1 rad/s; b) B = 3 rad/s; H máximo = 0.3333

Análisis nodal en s; con H = ks/(s² + as + b), ω0 = √b y B = a.

??? note "Desarrollo del problema 14.57"

    --8<-- "src/course/respuestas/cap14/desarrollo/problema_14_57.md"

??? example "Código del problema 14.57"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap14/problemas/problema_14_57.cir"
        ```

    === "Python"

        ```python title="problema_14_57.py"
        --8<-- "src/course/respuestas/cap14/problemas/problema_14_57.py"
        ```

    === "Octave"

        ```matlab title="problema_14_57.m"
        --8<-- "src/course/respuestas/cap14/problemas/problema_14_57.m"
        ```

</div>

<div class="problema" id="p14-58" markdown>

[![Esquema del problema 14.58](img/cap14/esquema-problema-14-58.png){ align=right width="160" loading="lazy" }](img/cap14/esquema-problema-14-58.png)

**14.58** — ω0 = $5\times 10^{5}$ rad/s; ω1 = $4.901\times 10^{5}$ rad/s; ω2 = $5.101\times 10^{5}$ rad/s; Q = 25

ω0 = 1/√(LC), B = R/L; ω1,2 = ∓B/2 + √(ω0² + (B/2)²); Q = ω0/B.

??? note "Desarrollo del problema 14.58"

    --8<-- "src/course/respuestas/cap14/desarrollo/problema_14_58.md"

??? example "Código del problema 14.58"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap14/problemas/problema_14_58.cir"
        ```

    === "Python"

        ```python title="problema_14_58.py"
        --8<-- "src/course/respuestas/cap14/problemas/problema_14_58.py"
        ```

    === "Octave"

        ```matlab title="problema_14_58.m"
        --8<-- "src/course/respuestas/cap14/problemas/problema_14_58.m"
        ```

</div>

<div class="problema" id="p14-59" markdown>

[![Figura 14.89 del libro](img/cap14/fig-14-89.png){ align=right width="160" loading="lazy" }](img/cap14/fig-14-89.png)

**14.59** — ω0 = $1.581\times 10^{4}$ rad/s; B = 2400 rad/s; f0 = 2516 Hz; B = 382 Hz; H(s) = $\frac{0.4s^{2} + 1\times 10^{8}}{s^{2} + 2400s + 2.5\times 10^{8}}$

Thevenin: 0.4Vi y 2.4 Ω; H = 0.4(s² + ω0²)/(s² + sB + ω0²) con B = 2.4/L.

??? note "Desarrollo del problema 14.59"

    --8<-- "src/course/respuestas/cap14/desarrollo/problema_14_59.md"

??? example "Código del problema 14.59"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap14/problemas/problema_14_59.cir"
        ```

    === "Python"

        ```python title="problema_14_59.py"
        --8<-- "src/course/respuestas/cap14/problemas/problema_14_59.py"
        ```

    === "Octave"

        ```matlab title="problema_14_59.m"
        --8<-- "src/course/respuestas/cap14/problemas/problema_14_59.m"
        ```

</div>

## Sección 14.8

<div class="problema" id="p14-60" markdown>

**14.60** — H(s) = $\frac{10s}{s + 50}$

H = K·s/(s + ωc), con H(∞) = K y |H| = K/√2 en ωc. *Nota: Un pasaaltas inversor da −10s/(s + 50), con el mismo módulo.*

??? note "Desarrollo del problema 14.60"

    --8<-- "src/course/respuestas/cap14/desarrollo/problema_14_60.md"

??? example "Código del problema 14.60"

    === "Python"

        ```python title="problema_14_60.py"
        --8<-- "src/course/respuestas/cap14/problemas/problema_14_60.py"
        ```

    === "Octave"

        ```matlab title="problema_14_60.m"
        --8<-- "src/course/respuestas/cap14/problemas/problema_14_60.m"
        ```

</div>

<div class="problema" id="p14-61" markdown>

[![Figura 14.90 del libro](img/cap14/fig-14-90.png){ align=right width="160" loading="lazy" }](img/cap14/fig-14-90.png)

**14.61** — a) H(s) = $\frac{1}{1 + sRC}$; b) H(s) = $\frac{sRC}{1 + sRC}$

El seguidor no carga al divisor RC: Vo = V(+).

??? note "Desarrollo del problema 14.61"

    --8<-- "src/course/respuestas/cap14/desarrollo/problema_14_61.md"

??? example "Código del problema 14.61"

    === "Python"

        ```python title="problema_14_61.py"
        --8<-- "src/course/respuestas/cap14/problemas/problema_14_61.py"
        ```

    === "Octave"

        ```matlab title="problema_14_61.m"
        --8<-- "src/course/respuestas/cap14/problemas/problema_14_61.m"
        ```

</div>

<div class="problema" id="p14-62" markdown>

[![Figura 14.90 del libro](img/cap14/fig-14-90.png){ align=right width="160" loading="lazy" }](img/cap14/fig-14-90.png)

**14.62** — Vo en 200 Hz, 2 kHz y 10 kHz = 0.02353, 0.1073, 0.1194 V

|H| = (f/fc)/√(1 + (f/fc)²) con fc = 1/(2πRC) = 1 kHz.

??? note "Desarrollo del problema 14.62"

    --8<-- "src/course/respuestas/cap14/desarrollo/problema_14_62.md"

??? example "Código del problema 14.62"

    === "Python"

        ```python title="problema_14_62.py"
        --8<-- "src/course/respuestas/cap14/problemas/problema_14_62.py"
        ```

    === "Octave"

        ```matlab title="problema_14_62.m"
        --8<-- "src/course/respuestas/cap14/problemas/problema_14_62.m"
        ```

</div>

<div class="problema" id="p14-63" markdown>

[![Esquema del problema 14.63](img/cap14/esquema-problema-14-63.png){ align=right width="160" loading="lazy" }](img/cap14/esquema-problema-14-63.png)

**14.63** — Ri = $1\times 10^{5}$ Ω; Rf = $1\times 10^{7}$ Ω; C = $1\times 10^{-6}$ F; H(s) del diseño = $-\frac{100s}{s + 10}$

Amplificador inversor con Zi = Ri + 1/sC y Zf = Rf.

??? note "Desarrollo del problema 14.63"

    --8<-- "src/course/respuestas/cap14/desarrollo/problema_14_63.md"

??? example "Código del problema 14.63"

    === "Python"

        ```python title="problema_14_63.py"
        --8<-- "src/course/respuestas/cap14/problemas/problema_14_63.py"
        ```

    === "Octave"

        ```matlab title="problema_14_63.m"
        --8<-- "src/course/respuestas/cap14/problemas/problema_14_63.m"
        ```

</div>

<div class="problema" id="p14-64" markdown>

[![Figura 14.91 del libro](img/cap14/fig-14-91.png){ align=right width="160" loading="lazy" }](img/cap14/fig-14-91.png)

**14.64** — H(s) = $-\frac{sR_fC_i}{(1 + sR_fC_f)(1 + sR_iC_i)}$; tipo = pasabanda

H = −Zf/Zi con Zi = Ri + 1/sCi y Zf = Rf ∥ 1/sCf; H(0) = H(∞) = 0.

??? note "Desarrollo del problema 14.64"

    --8<-- "src/course/respuestas/cap14/desarrollo/problema_14_64.md"

??? example "Código del problema 14.64"

    === "Python"

        ```python title="problema_14_64.py"
        --8<-- "src/course/respuestas/cap14/problemas/problema_14_64.py"
        ```

    === "Octave"

        ```matlab title="problema_14_64.m"
        --8<-- "src/course/respuestas/cap14/problemas/problema_14_64.m"
        ```

</div>

<div class="problema" id="p14-65" markdown>

[![Figura 14.92 del libro](img/cap14/fig-14-92.png){ align=right width="160" loading="lazy" }](img/cap14/fig-14-92.png)

**14.65** — H(ω) = $\left(1 + \frac{R_f}{R_i}\right)\frac{j\omega RC}{1 + j\omega RC}$

Divisor CR en la entrada no inversora por la ganancia del no inversor. *Nota: Coincide con la expresión del enunciado (verificado numéricamente en las pruebas).*

??? note "Desarrollo del problema 14.65"

    --8<-- "src/course/respuestas/cap14/desarrollo/problema_14_65.md"

??? example "Código del problema 14.65"

    === "Python"

        ```python title="problema_14_65.py"
        --8<-- "src/course/respuestas/cap14/problemas/problema_14_65.py"
        ```

    === "Octave"

        ```matlab title="problema_14_65.m"
        --8<-- "src/course/respuestas/cap14/problemas/problema_14_65.m"
        ```

</div>

<div class="problema" id="p14-66" markdown>

[![Figura 14.93 del libro](img/cap14/fig-14-93.png){ align=right width="160" loading="lazy" }](img/cap14/fig-14-93.png)

**14.66** — a) H(s) = $\frac{R_4}{R_3 + R_4}\cdot\frac{s + (1/R_1C)(R_1/R_2 - R_3/R_4)}{s + 1/R_2C}$; b) pasaaltas si = $R_1R_4 = R_2R_3$; c) pasabajas si = $R_4 = 0$ (o $R_3 \to \infty$)

Nodo inversor con V(−) = V(+); se impone H(0) = 0 para el pasaaltas y H(∞) = 0 para el pasabajas. *Nota: En c) la entrada no inversora queda a tierra y H = −(R2/R1)/(1 + sR2C), un pasabajas inversor.*

??? note "Desarrollo del problema 14.66"

    --8<-- "src/course/respuestas/cap14/desarrollo/problema_14_66.md"

??? example "Código del problema 14.66"

    === "Python"

        ```python title="problema_14_66.py"
        --8<-- "src/course/respuestas/cap14/problemas/problema_14_66.py"
        ```

    === "Octave"

        ```matlab title="problema_14_66.m"
        --8<-- "src/course/respuestas/cap14/problemas/problema_14_66.m"
        ```

</div>

<div class="problema" id="p14-67" markdown>

[![Esquema del problema 14.67](img/cap14/esquema-problema-14-67.png){ align=right width="160" loading="lazy" }](img/cap14/esquema-problema-14-67.png)

**14.67** — Cf = $1\times 10^{-7}$ F; Rf = 3183 Ω; Ri = $1.273\times 10^{4}$ Ω

ωc = 1/RfCf y ganancia de cd Rf/Ri. *Nota: Diseño posible con Cf = 0.1 µF elegido; hay otras elecciones válidas.*

??? note "Desarrollo del problema 14.67"

    --8<-- "src/course/respuestas/cap14/desarrollo/problema_14_67.md"

??? example "Código del problema 14.67"

    === "Python"

        ```python title="problema_14_67.py"
        --8<-- "src/course/respuestas/cap14/problemas/problema_14_67.py"
        ```

    === "Octave"

        ```matlab title="problema_14_67.m"
        --8<-- "src/course/respuestas/cap14/problemas/problema_14_67.m"
        ```

</div>

<div class="problema" id="p14-68" markdown>

[![Esquema del problema 14.68](img/cap14/esquema-problema-14-68.png){ align=right width="160" loading="lazy" }](img/cap14/esquema-problema-14-68.png)

**14.68** — Ci = $1\times 10^{-7}$ F; Ri = 7958 Ω; Rf = $3.979\times 10^{4}$ Ω

ωc = 1/RiCi y ganancia de alta frecuencia Rf/Ri. *Nota: Diseño posible con Ci = 0.1 µF elegido; hay otras elecciones válidas.*

??? note "Desarrollo del problema 14.68"

    --8<-- "src/course/respuestas/cap14/desarrollo/problema_14_68.md"

??? example "Código del problema 14.68"

    === "Python"

        ```python title="problema_14_68.py"
        --8<-- "src/course/respuestas/cap14/problemas/problema_14_68.py"
        ```

    === "Octave"

        ```matlab title="problema_14_68.m"
        --8<-- "src/course/respuestas/cap14/problemas/problema_14_68.m"
        ```

</div>

<div class="problema" id="p14-69" markdown>

[![Figura 14.94 del libro](img/cap14/fig-14-94.png){ align=right width="160" loading="lazy" }](img/cap14/fig-14-94.png)

**14.69** — R = $1\times 10^{4}$ Ω; C = $7.958\times 10^{-9}$ F; Rf = $2.5\times 10^{4}$ Ω

Esquina 1/RC en 2 kHz; ganancia de alta frecuencia −Rf/R = −2.5 (el signo da los 180°). *Nota: Diseño posible con R = 10 kΩ elegida; el desfase en 100 MHz es 180° más 0.001°.*

??? note "Desarrollo del problema 14.69"

    --8<-- "src/course/respuestas/cap14/desarrollo/problema_14_69.md"

??? example "Código del problema 14.69"

    === "Python"

        ```python title="problema_14_69.py"
        --8<-- "src/course/respuestas/cap14/problemas/problema_14_69.py"
        ```

    === "Octave"

        ```matlab title="problema_14_69.m"
        --8<-- "src/course/respuestas/cap14/problemas/problema_14_69.m"
        ```

</div>

<div class="problema" id="p14-70" markdown>

[![Figura 14.95 del libro](img/cap14/fig-14-95.png){ align=right width="160" loading="lazy" }](img/cap14/fig-14-95.png)

**14.70** — a) H(s) = $\frac{1}{s^{2}R_1R_2C_1C_2 + s(R_1 + R_2)C_2 + 1}$; b) H(0) y H(∞) = 1, 0

Nodal en a y b con el seguidor; H(0) = 1 y H(∞) = 0: pasabajas de segundo orden.

??? note "Desarrollo del problema 14.70"

    --8<-- "src/course/respuestas/cap14/desarrollo/problema_14_70.md"

??? example "Código del problema 14.70"

    === "Python"

        ```python title="problema_14_70.py"
        --8<-- "src/course/respuestas/cap14/problemas/problema_14_70.py"
        ```

    === "Octave"

        ```matlab title="problema_14_70.m"
        --8<-- "src/course/respuestas/cap14/problemas/problema_14_70.m"
        ```

</div>

## Sección 14.9

<div class="problema" id="p14-71" markdown>

[![Figura 14.79 del libro](img/cap14/fig-14-79.png){ align=right width="160" loading="lazy" }](img/cap14/fig-14-79.png)

**14.71** — Km = 0.005; Kf = 0.0002; R' = 0.25 Ω; L' = 1 H; C' = 1 F; ω0' = 0.9682 rad/s

L' = (Km/Kf)L y C' = C/(KmKf), resueltas juntas. *Nota: El enunciado remite a la figura 14.76, que es un diagrama de Bode sin bobina ni capacitor; se supone la figura 14.79 (el tanque de 40 mH, 50 Ω y 1 µF), la que tiene una bobina y un capacitor.*

??? note "Desarrollo del problema 14.71"

    --8<-- "src/course/respuestas/cap14/desarrollo/problema_14_71.md"

??? example "Código del problema 14.71"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap14/problemas/problema_14_71.cir"
        ```

    === "Python"

        ```python title="problema_14_71.py"
        --8<-- "src/course/respuestas/cap14/problemas/problema_14_71.py"
        ```

    === "Octave"

        ```matlab title="problema_14_71.m"
        --8<-- "src/course/respuestas/cap14/problemas/problema_14_71.m"
        ```

</div>

<div class="problema" id="p14-72" markdown>

**14.72** — Km = 0.05; Kf = 0.0002

KmKf = 10⁻⁵ y Km/Kf = 250.

??? note "Desarrollo del problema 14.72"

    --8<-- "src/course/respuestas/cap14/desarrollo/problema_14_72.md"

??? example "Código del problema 14.72"

    === "Python"

        ```python title="problema_14_72.py"
        --8<-- "src/course/respuestas/cap14/problemas/problema_14_72.py"
        ```

    === "Octave"

        ```matlab title="problema_14_72.m"
        --8<-- "src/course/respuestas/cap14/problemas/problema_14_72.m"
        ```

</div>

<div class="problema" id="p14-73" markdown>

**14.73** — R = 15 Ω; L = $5\times 10^{-5}$ H; C = 0.24 F

Se invierten R' = KmR, L' = (Km/Kf)L y C' = C/(KmKf).

??? note "Desarrollo del problema 14.73"

    --8<-- "src/course/respuestas/cap14/desarrollo/problema_14_73.md"

??? example "Código del problema 14.73"

    === "Python"

        ```python title="problema_14_73.py"
        --8<-- "src/course/respuestas/cap14/problemas/problema_14_73.py"
        ```

    === "Octave"

        ```matlab title="problema_14_73.m"
        --8<-- "src/course/respuestas/cap14/problemas/problema_14_73.m"
        ```

</div>

<div class="problema" id="p14-74" markdown>

**14.74** — R1' = 300 Ω; R2' = 1000 Ω; L' = 0.0002 H; C' = $1\times 10^{-9}$ F

R' = KmR, L' = (Km/Kf)L, C' = C/(KmKf).

??? note "Desarrollo del problema 14.74"

    --8<-- "src/course/respuestas/cap14/desarrollo/problema_14_74.md"

??? example "Código del problema 14.74"

    === "Python"

        ```python title="problema_14_74.py"
        --8<-- "src/course/respuestas/cap14/problemas/problema_14_74.py"
        ```

    === "Octave"

        ```matlab title="problema_14_74.m"
        --8<-- "src/course/respuestas/cap14/problemas/problema_14_74.m"
        ```

</div>

<div class="problema" id="p14-75" markdown>

**14.75** — R' = 200 Ω; L' = 0.0004 H; C' = $1\times 10^{-6}$ F

R' = KmR, L' = (Km/Kf)L, C' = C/(KmKf).

??? note "Desarrollo del problema 14.75"

    --8<-- "src/course/respuestas/cap14/desarrollo/problema_14_75.md"

??? example "Código del problema 14.75"

    === "Python"

        ```python title="problema_14_75.py"
        --8<-- "src/course/respuestas/cap14/problemas/problema_14_75.py"
        ```

    === "Octave"

        ```matlab title="problema_14_75.m"
        --8<-- "src/course/respuestas/cap14/problemas/problema_14_75.m"
        ```

</div>

<div class="problema" id="p14-76" markdown>

[![Esquema del problema 14.76](img/cap14/esquema-problema-14-76.png){ align=right width="160" loading="lazy" }](img/cap14/esquema-problema-14-76.png)

**14.76** — R' = $2.5\times 10^{6}$ Ω; L' = $5\times 10^{-5}$ H; C' = $4\times 10^{-13}$ F

R' = KmR, L' = (Km/Kf)L, C' = C/(KmKf).

??? note "Desarrollo del problema 14.76"

    --8<-- "src/course/respuestas/cap14/desarrollo/problema_14_76.md"

??? example "Código del problema 14.76"

    === "Python"

        ```python title="problema_14_76.py"
        --8<-- "src/course/respuestas/cap14/problemas/problema_14_76.py"
        ```

    === "Octave"

        ```matlab title="problema_14_76.m"
        --8<-- "src/course/respuestas/cap14/problemas/problema_14_76.m"
        ```

</div>

<div class="problema" id="p14-77" markdown>

[![Esquema del problema 14.77](img/cap14/esquema-problema-14-77.png){ align=right width="160" loading="lazy" }](img/cap14/esquema-problema-14-77.png)

**14.77** — L = 2 H; C = 0.0003125 F; a) L' = 1200 H; a) C' = $5.208\times 10^{-7}$ F; b) L' = 0.002 H; b) C' = $3.125\times 10^{-7}$ F; c) L' = 0.0008 H; c) C' = $7.813\times 10^{-11}$ F

L = R/B, C = 1/(ω0²L); L' = (Km/Kf)L, C' = C/(KmKf).

??? note "Desarrollo del problema 14.77"

    --8<-- "src/course/respuestas/cap14/desarrollo/problema_14_77.md"

??? example "Código del problema 14.77"

    === "Python"

        ```python title="problema_14_77.py"
        --8<-- "src/course/respuestas/cap14/problemas/problema_14_77.py"
        ```

    === "Octave"

        ```matlab title="problema_14_77.m"
        --8<-- "src/course/respuestas/cap14/problemas/problema_14_77.m"
        ```

</div>

<div class="problema" id="p14-78" markdown>

[![Figura 14.85 del libro](img/cap14/fig-14-85.png){ align=right width="160" loading="lazy" }](img/cap14/fig-14-85.png)

**14.78** — R' = 1000 Ω; L' = 0.1 H; C' = $1\times 10^{-7}$ F

R' = KmR, L' = (Km/Kf)L, C' = C/(KmKf); la respuesta queda igual en ω' = Kfω. *Nota: Se interpreta «escalar los elementos sensibles a la frecuencia por 10⁴» como Kf = 10⁴ y Km = 1000.*

??? note "Desarrollo del problema 14.78"

    --8<-- "src/course/respuestas/cap14/desarrollo/problema_14_78.md"

??? example "Código del problema 14.78"

    === "Python"

        ```python title="problema_14_78.py"
        --8<-- "src/course/respuestas/cap14/problemas/problema_14_78.py"
        ```

    === "Octave"

        ```matlab title="problema_14_78.m"
        --8<-- "src/course/respuestas/cap14/problemas/problema_14_78.m"
        ```

</div>

<div class="problema" id="p14-79" markdown>

[![Figura 14.96 del libro](img/cap14/fig-14-96.png){ align=right width="160" loading="lazy" }](img/cap14/fig-14-96.png)

**14.79** — a) Zen(s) = $\frac{8s^{2} + 5s + 10}{s}$ Ω; b) Zen(s) = $\frac{0.8s^{2} + 50s + 1\times 10^{4}}{s}$ Ω; b) ω0 = 111.8 rad/s

Zen = (8s² + 5s + 10)/s; escalado: R×10, L×0.1, C×10⁻³; ω0 donde Im Zen = 0.

??? note "Desarrollo del problema 14.79"

    --8<-- "src/course/respuestas/cap14/desarrollo/problema_14_79.md"

??? example "Código del problema 14.79"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap14/problemas/problema_14_79.cir"
        ```

    === "Python"

        ```python title="problema_14_79.py"
        --8<-- "src/course/respuestas/cap14/problemas/problema_14_79.py"
        ```

    === "Octave"

        ```matlab title="problema_14_79.m"
        --8<-- "src/course/respuestas/cap14/problemas/problema_14_79.m"
        ```

</div>

<div class="problema" id="p14-80" markdown>

[![Figura 14.97 del libro](img/cap14/fig-14-97.png){ align=right width="160" loading="lazy" }](img/cap14/fig-14-97.png)

**14.80** — a) R' = 400 Ω; a) L' = 0.02 H; a) C' = $2.5\times 10^{-7}$ F; b) ZTh = 632.5∠−18.43° Ω

Escalamiento de cada elemento; ZTh con una fuente de prueba en a-b.

??? note "Desarrollo del problema 14.80"

    --8<-- "src/course/respuestas/cap14/desarrollo/problema_14_80.md"

??? example "Código del problema 14.80"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap14/problemas/problema_14_80.cir"
        ```

    === "Python"

        ```python title="problema_14_80.py"
        --8<-- "src/course/respuestas/cap14/problemas/problema_14_80.py"
        ```

    === "Octave"

        ```matlab title="problema_14_80.m"
        --8<-- "src/course/respuestas/cap14/problemas/problema_14_80.m"
        ```

</div>

<div class="problema" id="p14-81" markdown>

[![Figura 14.98 del libro](img/cap14/fig-14-98.png){ align=right width="160" loading="lazy" }](img/cap14/fig-14-98.png)

**14.81** — a) R = 0.4 Ω; a) L = 0.4 H; a) C = 0.001 F; a) G = 0.001 S; b) L' = 0.0004 H; b) C' = $1\times 10^{-6}$ F

Se iguala Z(s) de la red con la dada; b) Kf = 1000 (R y G no cambian).

??? note "Desarrollo del problema 14.81"

    --8<-- "src/course/respuestas/cap14/desarrollo/problema_14_81.md"

??? example "Código del problema 14.81"

    === "Python"

        ```python title="problema_14_81.py"
        --8<-- "src/course/respuestas/cap14/problemas/problema_14_81.py"
        ```

    === "Octave"

        ```matlab title="problema_14_81.m"
        --8<-- "src/course/respuestas/cap14/problemas/problema_14_81.m"
        ```

</div>

<div class="problema" id="p14-82" markdown>

[![Figura 14.99 del libro](img/cap14/fig-14-99.png){ align=right width="160" loading="lazy" }](img/cap14/fig-14-99.png)

**14.82** — Km = 5000; Ri' = 5000 Ω; Rf' = $1\times 10^{4}$ Ω; Cf' = $1\times 10^{-6}$ F

Kf = 200/1; Km de C' = C/(KmKf). *Nota: El circuito dibujado tiene su esquina en 1/(RfCf) = 0.5 rad/s, no en 1 rad/s; con Kf = 200 pasa a 100 rad/s. Para alcanzar 200 rad/s se requieren Kf = 400 y Km = 2500 (Ri' = 2.5 kΩ, Rf' = 5 kΩ).*

??? note "Desarrollo del problema 14.82"

    --8<-- "src/course/respuestas/cap14/desarrollo/problema_14_82.md"

??? example "Código del problema 14.82"

    === "Python"

        ```python title="problema_14_82.py"
        --8<-- "src/course/respuestas/cap14/problemas/problema_14_82.py"
        ```

    === "Octave"

        ```matlab title="problema_14_82.m"
        --8<-- "src/course/respuestas/cap14/problemas/problema_14_82.m"
        ```

</div>

<div class="problema" id="p14-83" markdown>

[![Figura 14.100 del libro](img/cap14/fig-14-100.png){ align=right width="160" loading="lazy" }](img/cap14/fig-14-100.png)

**14.83** — R1' = $1\times 10^{6}$ Ω; R2' = $2\times 10^{6}$ Ω; C1' = $1\times 10^{-13}$ F; C2' = $5\times 10^{-13}$ F

R' = KmR, C' = C/(KmKf); el amplificador no cambia.

??? note "Desarrollo del problema 14.83"

    --8<-- "src/course/respuestas/cap14/desarrollo/problema_14_83.md"

??? example "Código del problema 14.83"

    === "Python"

        ```python title="problema_14_83.py"
        --8<-- "src/course/respuestas/cap14/problemas/problema_14_83.py"
        ```

    === "Octave"

        ```matlab title="problema_14_83.m"
        --8<-- "src/course/respuestas/cap14/problemas/problema_14_83.m"
        ```

</div>

## Sección 14.10

<div class="problema" id="p14-84" markdown>

[![Figura 14.101 del libro](img/cap14/fig-14-101.png){ align=right width="160" loading="lazy" }](img/cap14/fig-14-101.png)

**14.84** — H(s) = $\frac{0.2s}{s + 200}$; H(0) = 0; H(∞) = 0.2; fc = 31.83 Hz

Divisor de tensión en s; barrido de ca en ngspice como comprobación.

??? note "Desarrollo del problema 14.84"

    --8<-- "src/course/respuestas/cap14/desarrollo/problema_14_84.md"

??? example "Código del problema 14.84"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap14/problemas/problema_14_84.cir"
        ```

    === "Python"

        ```python title="problema_14_84.py"
        --8<-- "src/course/respuestas/cap14/problemas/problema_14_84.py"
        ```

    === "Octave"

        ```matlab title="problema_14_84.m"
        --8<-- "src/course/respuestas/cap14/problemas/problema_14_84.m"
        ```

</div>

<div class="problema" id="p14-85" markdown>

[![Figura 14.102 del libro](img/cap14/fig-14-102.png){ align=right width="160" loading="lazy" }](img/cap14/fig-14-102.png)

**14.85** — H(s) = $\frac{66.67s^{2}}{s^{2} + 3.356\times 10^{5} s + 1.111\times 10^{9}}$ Ω; forma estándar = $\frac{6\times 10^{-8}(j\omega)^{2}}{(1 + j\omega/3345)(1 + j\omega/3.322\times 10^{5})}$; esquinas = 3345, $3.322\times 10^{5}$ rad/s; pendientes de la asíntota = 40, 20, 0 dB/década; H(∞) = 66.67 Ω; ωc (−3 dB) = $3.322\times 10^{5}$ rad/s; fase en ω → 0 y en ω → ∞ = 180, 0°

Nodal en s y forma estándar de Bode; ωc donde |H| = H(∞)/√2, confirmado con ngspice.

??? note "Desarrollo del problema 14.85"

    --8<-- "src/course/respuestas/cap14/desarrollo/problema_14_85.md"

??? example "Código del problema 14.85"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap14/problemas/problema_14_85.cir"
        ```

    === "Python"

        ```python title="problema_14_85.py"
        --8<-- "src/course/respuestas/cap14/problemas/problema_14_85.py"
        ```

    === "Octave"

        ```matlab title="problema_14_85.m"
        --8<-- "src/course/respuestas/cap14/problemas/problema_14_85.m"
        ```

</div>

<div class="problema" id="p14-86" markdown>

[![Figura 14.103 del libro](img/cap14/fig-14-103.png){ align=right width="160" loading="lazy" }](img/cap14/fig-14-103.png)

**14.86** — I(s) = $\frac{2.02\times 10^{10}}{s^{2} + 1.802\times 10^{6} s - 1.94\times 10^{11}}$ A; I en 1 Hz, 100 Hz, 1 kHz y 10 kHz = 0.1041∠−180.00°, 0.1041∠−179.67°, 0.1039∠−176.66°, 0.08858∠−150.23° A

Nodal en s con la fuente controlada; barrido lineal de 1 Hz a 10 kHz en ngspice. *Nota: La fuente controlada realimenta positivamente: H(s) tiene un polo en s = +1.019 × 10⁵ s⁻¹, así que el régimen senoidal no se alcanzaría en la práctica; la respuesta en frecuencia es la formal, la misma que da un análisis de ca.*

??? note "Desarrollo del problema 14.86"

    --8<-- "src/course/respuestas/cap14/desarrollo/problema_14_86.md"

??? example "Código del problema 14.86"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap14/problemas/problema_14_86.cir"
        ```

    === "Python"

        ```python title="problema_14_86.py"
        --8<-- "src/course/respuestas/cap14/problemas/problema_14_86.py"
        ```

    === "Octave"

        ```matlab title="problema_14_86.m"
        --8<-- "src/course/respuestas/cap14/problemas/problema_14_86.m"
        ```

</div>

<div class="problema" id="p14-87" markdown>

[![Figura 14.104 del libro](img/cap14/fig-14-104.png){ align=right width="160" loading="lazy" }](img/cap14/fig-14-104.png)

**14.87** — H(s) = $\frac{s^{3}}{s^{3} + 6s^{2} + 5s + 1}$; H(0) = 0; H(∞) = 1; tipo = pasaaltas; ω0 = 5.147 rad/s; f0 = 0.8192 Hz

Nodal en s; H(0) = 0 y H(∞) = 1; ω0 donde |H| = 1/√2.

??? note "Desarrollo del problema 14.87"

    --8<-- "src/course/respuestas/cap14/desarrollo/problema_14_87.md"

??? example "Código del problema 14.87"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap14/problemas/problema_14_87.cir"
        ```

    === "Python"

        ```python title="problema_14_87.py"
        --8<-- "src/course/respuestas/cap14/problemas/problema_14_87.py"
        ```

    === "Octave"

        ```matlab title="problema_14_87.m"
        --8<-- "src/course/respuestas/cap14/problemas/problema_14_87.m"
        ```

</div>

<div class="problema" id="p14-88" markdown>

[![Figura 14.105 del libro](img/cap14/fig-14-105.png){ align=right width="160" loading="lazy" }](img/cap14/fig-14-105.png)

**14.88** — H(s) = $\frac{0.5s^{2}}{s^{4} + 2s^{3} + 2.25s^{2} + 1.25s + 0.25}$; H(0) = 0; H(∞) = 0; ω de los máximos = 0.8743 rad/s; |H| en los máximos = −7.616 dB; forma estándar = $\frac{2(j\omega)^{2}}{(1 + j\omega/0.5)^{2}\left[1 + j\omega + (j\omega)^{2}\right]}$; esquinas = 0.5, 1 rad/s

Nodal en s; forma estándar de Bode y máximo de |H| buscado numéricamente.

??? note "Desarrollo del problema 14.88"

    --8<-- "src/course/respuestas/cap14/desarrollo/problema_14_88.md"

??? example "Código del problema 14.88"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap14/problemas/problema_14_88.cir"
        ```

    === "Python"

        ```python title="problema_14_88.py"
        --8<-- "src/course/respuestas/cap14/problemas/problema_14_88.py"
        ```

    === "Octave"

        ```matlab title="problema_14_88.m"
        --8<-- "src/course/respuestas/cap14/problemas/problema_14_88.m"
        ```

</div>

<div class="problema" id="p14-89" markdown>

[![Figura 14.106 del libro](img/cap14/fig-14-106.png){ align=right width="160" loading="lazy" }](img/cap14/fig-14-106.png)

**14.89** — Vo(s) = $\frac{6.667s^{2} + 1.333\times 10^{4} s}{s^{2} + 7000s + 2\times 10^{7}}$ V; |Vo| en 100, 200, 500 y 1000 Hz = 0.437, 0.9694, 3.221, 5.742 V

Nodal en s; |Vo| crece con f en todo el intervalo.

??? note "Desarrollo del problema 14.89"

    --8<-- "src/course/respuestas/cap14/desarrollo/problema_14_89.md"

??? example "Código del problema 14.89"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap14/problemas/problema_14_89.cir"
        ```

    === "Python"

        ```python title="problema_14_89.py"
        --8<-- "src/course/respuestas/cap14/problemas/problema_14_89.py"
        ```

    === "Octave"

        ```matlab title="problema_14_89.m"
        --8<-- "src/course/respuestas/cap14/problemas/problema_14_89.m"
        ```

</div>

<div class="problema" id="p14-90" markdown>

[![Figura 14.40 del libro](img/cap14/fig-14-40.png){ align=right width="160" loading="lazy" }](img/cap14/fig-14-40.png)

**14.90** — H(s) = $\frac{0.5s}{s + 2.5\times 10^{4}}$; H(0) = 0; H(∞) = 0.5; fc = 3979 Hz; |H| en 1 Hz, 1 kHz y 100 kHz = 0.0001257, 0.1219, 0.4996

Pasaaltas: H = (R2/(R1 + R2))·s/(s + ωc), ωc = R1R2/((R1 + R2)L) = 25 krad/s.

??? note "Desarrollo del problema 14.90"

    --8<-- "src/course/respuestas/cap14/desarrollo/problema_14_90.md"

??? example "Código del problema 14.90"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap14/problemas/problema_14_90.cir"
        ```

    === "Python"

        ```python title="problema_14_90.py"
        --8<-- "src/course/respuestas/cap14/problemas/problema_14_90.py"
        ```

    === "Octave"

        ```matlab title="problema_14_90.m"
        --8<-- "src/course/respuestas/cap14/problemas/problema_14_90.m"
        ```

</div>

<div class="problema" id="p14-91" markdown>

[![Figura 14.79 del libro](img/cap14/fig-14-79.png){ align=right width="160" loading="lazy" }](img/cap14/fig-14-79.png)

**14.91** — V/Io(s) = $\frac{1\times 10^{6} s + 1.25\times 10^{9}}{s^{2} + 1250s + 2.5\times 10^{7}}$ Ω; ω de fase nula = 4841 rad/s; ω del máximo de |V| = 4995 rad/s; f del máximo = 795 Hz; |V/Io| máximo = 824.6 Ω

Z de entrada del tanque; barrido de ca en ngspice. *Nota: Con Q ≈ 4 las dos «resonancias» difieren: fase nula en 4841 rad/s y máximo de |V| a mayor frecuencia.*

??? note "Desarrollo del problema 14.91"

    --8<-- "src/course/respuestas/cap14/desarrollo/problema_14_91.md"

??? example "Código del problema 14.91"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap14/problemas/problema_14_91.cir"
        ```

    === "Python"

        ```python title="problema_14_91.py"
        --8<-- "src/course/respuestas/cap14/problemas/problema_14_91.py"
        ```

    === "Octave"

        ```matlab title="problema_14_91.m"
        --8<-- "src/course/respuestas/cap14/problemas/problema_14_91.m"
        ```

</div>

<div class="problema" id="p14-92" markdown>

[![Figura 14.85 del libro](img/cap14/fig-14-85.png){ align=right width="160" loading="lazy" }](img/cap14/fig-14-85.png)

**14.92** — ω del máximo = 1 rad/s; |H| máximo = 0.25 Ω; ω1 = 0.4142 rad/s; ω2 = 2.414 rad/s

Nodal en s; máximo y media potencia de |H|, confirmados con ngspice.

??? note "Desarrollo del problema 14.92"

    --8<-- "src/course/respuestas/cap14/desarrollo/problema_14_92.md"

??? example "Código del problema 14.92"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap14/problemas/problema_14_92.cir"
        ```

    === "Python"

        ```python title="problema_14_92.py"
        --8<-- "src/course/respuestas/cap14/problemas/problema_14_92.py"
        ```

    === "Octave"

        ```matlab title="problema_14_92.m"
        --8<-- "src/course/respuestas/cap14/problemas/problema_14_92.m"
        ```

</div>

## Sección 14.12

<div class="problema" id="p14-93" markdown>

[![Figura 14.107 del libro](img/cap14/fig-14-107.png){ align=right width="160" loading="lazy" }](img/cap14/fig-14-107.png)

**14.93** — H(s) = $\frac{1 - sRC}{1 + sRC}$; |H| = 1

Dos divisores; |H| = 1 a toda frecuencia y la fase es −2·arctan(ωRC): un desfasador.

??? note "Desarrollo del problema 14.93"

    --8<-- "src/course/respuestas/cap14/desarrollo/problema_14_93.md"

??? example "Código del problema 14.93"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap14/problemas/problema_14_93.cir"
        ```

    === "Python"

        ```python title="problema_14_93.py"
        --8<-- "src/course/respuestas/cap14/problemas/problema_14_93.py"
        ```

    === "Octave"

        ```matlab title="problema_14_93.m"
        --8<-- "src/course/respuestas/cap14/problemas/problema_14_93.m"
        ```

</div>

<div class="problema" id="p14-94" markdown>

[![Esquema del problema 14.94](img/cap14/esquema-problema-14-94.png){ align=right width="160" loading="lazy" }](img/cap14/esquema-problema-14-94.png)

**14.94** — R = 1165 Ω; C = $7.5\times 10^{-12}$ F; fc = $1.822\times 10^{7}$ Hz

fc = 1/(2πRC) es máxima con el menor RC: resistores en paralelo y capacitores en serie. *Nota: Si sólo se puede usar un elemento de cada tipo, 1.8 kΩ y 10 pF dan 8.842 MHz.*

??? note "Desarrollo del problema 14.94"

    --8<-- "src/course/respuestas/cap14/desarrollo/problema_14_94.md"

??? example "Código del problema 14.94"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap14/problemas/problema_14_94.cir"
        ```

    === "Python"

        ```python title="problema_14_94.py"
        --8<-- "src/course/respuestas/cap14/problemas/problema_14_94.py"
        ```

    === "Octave"

        ```matlab title="problema_14_94.m"
        --8<-- "src/course/respuestas/cap14/problemas/problema_14_94.m"
        ```

</div>

<div class="problema" id="p14-95" markdown>

[![Esquema del problema 14.95](img/cap14/esquema-problema-14-95.png){ align=right width="160" loading="lazy" }](img/cap14/esquema-problema-14-95.png)

**14.95** — a) f mínima y máxima = $5.415\times 10^{5}$, $1.624\times 10^{6}$ Hz; b) Q en cada extremo = 68.04, 204.1

f0 = 1/(2π√(LC)) con cada extremo de C; Q = ω0L/R.

??? note "Desarrollo del problema 14.95"

    --8<-- "src/course/respuestas/cap14/desarrollo/problema_14_95.md"

??? example "Código del problema 14.95"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap14/problemas/problema_14_95.cir"
        ```

    === "Python"

        ```python title="problema_14_95.py"
        --8<-- "src/course/respuestas/cap14/problemas/problema_14_95.py"
        ```

    === "Octave"

        ```matlab title="problema_14_95.m"
        --8<-- "src/course/respuestas/cap14/problemas/problema_14_95.m"
        ```

</div>

<div class="problema" id="p14-96" markdown>

[![Figura 14.108 del libro](img/cap14/fig-14-108.png){ align=right width="160" loading="lazy" }](img/cap14/fig-14-108.png)

**14.96** — H(ω) = $\frac{R_L}{(R_i + R_L) - \omega^{2}L(R_LC_2 + R_iC_1) + j\omega\left[L + R_iR_L(C_1 + C_2) - \omega^{2}R_iR_LLC_1C_2\right]}$

Nodal en los dos nodos: Va = Vo(1 + sL/RL + s²LC2) y (Vi − Va)/Ri = sC1Va + Vo(1/RL + sC2).

??? note "Desarrollo del problema 14.96"

    --8<-- "src/course/respuestas/cap14/desarrollo/problema_14_96.md"

??? example "Código del problema 14.96"

    === "Python"

        ```python title="problema_14_96.py"
        --8<-- "src/course/respuestas/cap14/problemas/problema_14_96.py"
        ```

    === "Octave"

        ```matlab title="problema_14_96.m"
        --8<-- "src/course/respuestas/cap14/problemas/problema_14_96.m"
        ```

</div>

<div class="problema" id="p14-97" markdown>

[![Figura 14.109 del libro](img/cap14/fig-14-109.png){ align=right width="160" loading="lazy" }](img/cap14/fig-14-109.png)

**14.97** — H(s) = $\frac{s^{3}LC_1C_2R_L}{s^{3}LC_1C_2(R_i + R_L) + s^{2}\left[L(C_1 + C_2) + R_iR_LC_1C_2\right] + s(R_iC_1 + R_LC_2) + 1}$

Nodal en los dos nodos, con s = jω; H(0) = 0 y H(∞) = RL/(Ri + RL).

??? note "Desarrollo del problema 14.97"

    --8<-- "src/course/respuestas/cap14/desarrollo/problema_14_97.md"

??? example "Código del problema 14.97"

    === "Python"

        ```python title="problema_14_97.py"
        --8<-- "src/course/respuestas/cap14/problemas/problema_14_97.py"
        ```

    === "Octave"

        ```matlab title="problema_14_97.m"
        --8<-- "src/course/respuestas/cap14/problemas/problema_14_97.m"
        ```

</div>

## Mayor extensión

<div class="problema" id="p14-98" markdown>

**14.98** — f0 = 440 Hz

B = f2 − f1 = 22 Hz y f0 = QB. *Nota: Los datos no son del todo coherentes: √(432·454) = 442.9 Hz daría Q = 20.13.*

??? note "Desarrollo del problema 14.98"

    --8<-- "src/course/respuestas/cap14/desarrollo/problema_14_98.md"

??? example "Código del problema 14.98"

    === "Python"

        ```python title="problema_14_98.py"
        --8<-- "src/course/respuestas/cap14/problemas/problema_14_98.py"
        ```

    === "Octave"

        ```matlab title="problema_14_98.m"
        --8<-- "src/course/respuestas/cap14/problemas/problema_14_98.m"
        ```

</div>

<div class="problema" id="p14-99" markdown>

[![Esquema del problema 14.99](img/cap14/esquema-problema-14-99.png){ align=right width="160" loading="lazy" }](img/cap14/esquema-problema-14-99.png)

**14.99** — f0 = $8.165\times 10^{6}$ Hz; B = $4.189\times 10^{6}$ rad/s; B = $6.667\times 10^{5}$ Hz

XL ∝ f y XC ∝ 1/f: f0 = f·√(XC/XL); L = XL/ω y B = R/L.

??? note "Desarrollo del problema 14.99"

    --8<-- "src/course/respuestas/cap14/desarrollo/problema_14_99.md"

??? example "Código del problema 14.99"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap14/problemas/problema_14_99.cir"
        ```

    === "Python"

        ```python title="problema_14_99.py"
        --8<-- "src/course/respuestas/cap14/problemas/problema_14_99.py"
        ```

    === "Octave"

        ```matlab title="problema_14_99.m"
        --8<-- "src/course/respuestas/cap14/problemas/problema_14_99.m"
        ```

</div>

<div class="problema" id="p14-100" markdown>

[![Esquema del problema 14.100](img/cap14/esquema-problema-14-100.png){ align=right width="160" loading="lazy" }](img/cap14/esquema-problema-14-100.png)

**14.100** — R = 15.92 Ω

ωc = 1/RC.

??? note "Desarrollo del problema 14.100"

    --8<-- "src/course/respuestas/cap14/desarrollo/problema_14_100.md"

??? example "Código del problema 14.100"

    === "Python"

        ```python title="problema_14_100.py"
        --8<-- "src/course/respuestas/cap14/problemas/problema_14_100.py"
        ```

    === "Octave"

        ```matlab title="problema_14_100.m"
        --8<-- "src/course/respuestas/cap14/problemas/problema_14_100.m"
        ```

</div>

<div class="problema" id="p14-101" markdown>

[![Esquema del problema 14.101](img/cap14/esquema-problema-14-101.png){ align=right width="160" loading="lazy" }](img/cap14/esquema-problema-14-101.png)

**14.101** — R = 1061 Ω

ωc = 1/RC.

??? note "Desarrollo del problema 14.101"

    --8<-- "src/course/respuestas/cap14/desarrollo/problema_14_101.md"

??? example "Código del problema 14.101"

    === "Python"

        ```python title="problema_14_101.py"
        --8<-- "src/course/respuestas/cap14/problemas/problema_14_101.py"
        ```

    === "Octave"

        ```matlab title="problema_14_101.m"
        --8<-- "src/course/respuestas/cap14/problemas/problema_14_101.m"
        ```

</div>

<div class="problema" id="p14-102" markdown>

[![Figura 14.110 del libro](img/cap14/fig-14-110.png){ align=right width="160" loading="lazy" }](img/cap14/fig-14-110.png)

**14.102** — a) fc = 994.7 Hz; b) fc = 1592 Hz

Pasabajas de primer orden: ωc = 1/(RTh·C). *Nota: En b) la ganancia de cd baja a RL/(Rs + R + RL) = 0.5.*

??? note "Desarrollo del problema 14.102"

    --8<-- "src/course/respuestas/cap14/desarrollo/problema_14_102.md"

??? example "Código del problema 14.102"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap14/problemas/problema_14_102.cir"
        ```

    === "Python"

        ```python title="problema_14_102.py"
        --8<-- "src/course/respuestas/cap14/problemas/problema_14_102.py"
        ```

    === "Octave"

        ```matlab title="problema_14_102.m"
        --8<-- "src/course/respuestas/cap14/problemas/problema_14_102.m"
        ```

</div>

<div class="problema" id="p14-103" markdown>

[![Figura 14.111 del libro](img/cap14/fig-14-111.png){ align=right width="160" loading="lazy" }](img/cap14/fig-14-111.png)

**14.103** — H(s) = $\frac{R_2(1 + sR_1C)}{R_1 + R_2 + sR_1R_2C}$

Divisor de tensión con Z = R1/(1 + sR1C) contra R2. *Nota: Cero en 1/(R1C) y polo en (R1 + R2)/(R1R2C), más alto: adelanta la fase.*

??? note "Desarrollo del problema 14.103"

    --8<-- "src/course/respuestas/cap14/desarrollo/problema_14_103.md"

??? example "Código del problema 14.103"

    === "Python"

        ```python title="problema_14_103.py"
        --8<-- "src/course/respuestas/cap14/problemas/problema_14_103.py"
        ```

    === "Octave"

        ```matlab title="problema_14_103.m"
        --8<-- "src/course/respuestas/cap14/problemas/problema_14_103.m"
        ```

</div>

<div class="problema" id="p14-104" markdown>

[![Figura 14.112 del libro](img/cap14/fig-14-112.png){ align=right width="160" loading="lazy" }](img/cap14/fig-14-112.png)

**14.104** — Vo(s) = $\frac{4.032\times 10^{8} s^{2} + 1.301\times 10^{13} s}{s^{4} + 6.452\times 10^{4} s^{3} + 9.508\times 10^{9} s^{2} + 2.732\times 10^{14} s + 1.626\times 10^{19}}$ V; ω de los máximos = $6.695\times 10^{4}$ rad/s; |Vo| en los máximos = 0.3154 V; ω de media potencia = $5.127\times 10^{4}$, $8.141\times 10^{4}$ rad/s

Nodal en s; máximos y cruces de |Vo| buscados numéricamente y confirmados con ngspice. *Nota: Las dos ramas sintonizan en 1/√(LC) = 63.5 krad/s (10.1 kHz).*

??? note "Desarrollo del problema 14.104"

    --8<-- "src/course/respuestas/cap14/desarrollo/problema_14_104.md"

??? example "Código del problema 14.104"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap14/problemas/problema_14_104.cir"
        ```

    === "Python"

        ```python title="problema_14_104.py"
        --8<-- "src/course/respuestas/cap14/problemas/problema_14_104.py"
        ```

    === "Octave"

        ```matlab title="problema_14_104.m"
        --8<-- "src/course/respuestas/cap14/problemas/problema_14_104.m"
        ```

</div>
