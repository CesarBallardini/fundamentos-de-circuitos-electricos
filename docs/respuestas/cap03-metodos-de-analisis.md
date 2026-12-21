# Respuestas del capítulo 3: Métodos de análisis

Respuestas de todos los problemas de fin de capítulo, calculadas con las soluciones de
`src/course/respuestas/cap03/soluciones_cap03.py` y verificadas por sus pruebas.
No provienen del apéndice de respuestas del libro.
Las magnitudes van en unidades del SI.
La caja «Código del problema» de cada problema trae su planteo en ngspice (si tiene un circuito), Python
y Octave: tres programas sueltos, que se pueden copiar y correr por separado, y que las pruebas comparan
con estas respuestas.
Los problemas desarrollados tienen además la caja «Desarrollo del problema», con el planteo, las
ecuaciones, la solución y su verificación.

## Secciones 3.2 y 3.3

<div class="problema" id="p3-1" markdown>

[![Figura 3.50 del libro](img/cap03/fig-3-50.png){ align=right width="160" loading="lazy" }](img/cap03/fig-3-50.png)

**3.1** — Ix = 3 mA

LCK en el único nodo libre: (v − 9)/1k + v/2k + (v − 6)/4k = 0.

??? note "Desarrollo del problema 3.1"

    --8<-- "src/course/respuestas/cap03/desarrollo/problema_3_1.md"

??? example "Código del problema 3.1"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap03/problemas/problema_3_1.cir"
        ```

    === "Python"

        ```python title="problema_3_1.py"
        --8<-- "src/course/respuestas/cap03/problemas/problema_3_1.py"
        ```

    === "Octave"

        ```matlab title="problema_3_1.m"
        --8<-- "src/course/respuestas/cap03/problemas/problema_3_1.m"
        ```

</div>

<div class="problema" id="p3-2" markdown>

[![Figura 3.51 del libro](img/cap03/fig-3-51.png){ align=right width="160" loading="lazy" }](img/cap03/fig-3-51.png)

**3.2** — v1 = 0 V; v2 = 12 V

LCK en v1 y v2; sistema 2×2.

??? note "Desarrollo del problema 3.2"

    --8<-- "src/course/respuestas/cap03/desarrollo/problema_3_2.md"

??? example "Código del problema 3.2"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap03/problemas/problema_3_2.cir"
        ```

    === "Python"

        ```python title="problema_3_2.py"
        --8<-- "src/course/respuestas/cap03/problemas/problema_3_2.py"
        ```

    === "Octave"

        ```matlab title="problema_3_2.m"
        --8<-- "src/course/respuestas/cap03/problemas/problema_3_2.m"
        ```

</div>

<div class="problema" id="p3-3" markdown>

[![Figura 3.52 del libro](img/cap03/fig-3-52.png){ align=right width="160" loading="lazy" }](img/cap03/fig-3-52.png)

**3.3** — I1 = 4 A; I2 = 2 A; I3 = 1.333 A; I4 = 0.6667 A; vo = 40 V

LCK en vo: 10 − 2 = vo(1/10 + 1/20 + 1/30 + 1/60); luego ley de Ohm.

??? note "Desarrollo del problema 3.3"

    --8<-- "src/course/respuestas/cap03/desarrollo/problema_3_3.md"

??? example "Código del problema 3.3"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap03/problemas/problema_3_3.cir"
        ```

    === "Python"

        ```python title="problema_3_3.py"
        --8<-- "src/course/respuestas/cap03/problemas/problema_3_3.py"
        ```

    === "Octave"

        ```matlab title="problema_3_3.m"
        --8<-- "src/course/respuestas/cap03/problemas/problema_3_3.m"
        ```

</div>

<div class="problema" id="p3-4" markdown>

[![Figura 3.53 del libro](img/cap03/fig-3-53.png){ align=right width="160" loading="lazy" }](img/cap03/fig-3-53.png)

**3.4** — I1 = 4 A; I2 = 2 A; I3 = 1 A; I4 = 2 A

Los dos nodos sólo se acoplan por la fuente de 2 A: LCK en cada uno por separado.

??? note "Desarrollo del problema 3.4"

    --8<-- "src/course/respuestas/cap03/desarrollo/problema_3_4.md"

??? example "Código del problema 3.4"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap03/problemas/problema_3_4.cir"
        ```

    === "Python"

        ```python title="problema_3_4.py"
        --8<-- "src/course/respuestas/cap03/problemas/problema_3_4.py"
        ```

    === "Octave"

        ```matlab title="problema_3_4.m"
        --8<-- "src/course/respuestas/cap03/problemas/problema_3_4.m"
        ```

</div>

<div class="problema" id="p3-5" markdown>

[![Figura 3.54 del libro](img/cap03/fig-3-54.png){ align=right width="160" loading="lazy" }](img/cap03/fig-3-54.png)

**3.5** — vo = 20 V

LCK en el nodo superior: (vo − 30)/2k + (vo − 20)/5k + vo/4k = 0.

??? note "Desarrollo del problema 3.5"

    --8<-- "src/course/respuestas/cap03/desarrollo/problema_3_5.md"

??? example "Código del problema 3.5"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap03/problemas/problema_3_5.cir"
        ```

    === "Python"

        ```python title="problema_3_5.py"
        --8<-- "src/course/respuestas/cap03/problemas/problema_3_5.py"
        ```

    === "Octave"

        ```matlab title="problema_3_5.m"
        --8<-- "src/course/respuestas/cap03/problemas/problema_3_5.m"
        ```

</div>

<div class="problema" id="p3-6" markdown>

[![Figura 3.55 del libro](img/cap03/fig-3-55.png){ align=right width="160" loading="lazy" }](img/cap03/fig-3-55.png)

**3.6** — vo = 8.727 V; I1 = −0.8182 A; I2 = 1.455 A; I3 = −0.6364 A

Supernodo vo–R con vo − vR = 10: (vo − 12)/4 + vo/6 + (vo − 10)/2 = 0.

??? note "Desarrollo del problema 3.6"

    --8<-- "src/course/respuestas/cap03/desarrollo/problema_3_6.md"

??? example "Código del problema 3.6"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap03/problemas/problema_3_6.cir"
        ```

    === "Python"

        ```python title="problema_3_6.py"
        --8<-- "src/course/respuestas/cap03/problemas/problema_3_6.py"
        ```

    === "Octave"

        ```matlab title="problema_3_6.m"
        --8<-- "src/course/respuestas/cap03/problemas/problema_3_6.m"
        ```

</div>

<div class="problema" id="p3-7" markdown>

[![Figura 3.56 del libro](img/cap03/fig-3-56.png){ align=right width="160" loading="lazy" }](img/cap03/fig-3-56.png)

**3.7** — Vx = 5.714 V

LCK: 2 = Vx/10 + Vx/20 + 0.2Vx.

??? note "Desarrollo del problema 3.7"

    --8<-- "src/course/respuestas/cap03/desarrollo/problema_3_7.md"

??? example "Código del problema 3.7"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap03/problemas/problema_3_7.cir"
        ```

    === "Python"

        ```python title="problema_3_7.py"
        --8<-- "src/course/respuestas/cap03/problemas/problema_3_7.py"
        ```

    === "Octave"

        ```matlab title="problema_3_7.m"
        --8<-- "src/course/respuestas/cap03/problemas/problema_3_7.m"
        ```

</div>

<div class="problema" id="p3-8" markdown>

[![Figura 3.57 del libro](img/cap03/fig-3-57.png){ align=right width="160" loading="lazy" }](img/cap03/fig-3-57.png)

**3.8** — vo = 1.111 V

LCK en A y B con vC = 4vo; sistema 2×2.

??? note "Desarrollo del problema 3.8"

    --8<-- "src/course/respuestas/cap03/desarrollo/problema_3_8.md"

??? example "Código del problema 3.8"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap03/problemas/problema_3_8.cir"
        ```

    === "Python"

        ```python title="problema_3_8.py"
        --8<-- "src/course/respuestas/cap03/problemas/problema_3_8.py"
        ```

    === "Octave"

        ```matlab title="problema_3_8.m"
        --8<-- "src/course/respuestas/cap03/problemas/problema_3_8.m"
        ```

</div>

<div class="problema" id="p3-9" markdown>

[![Figura 3.58 del libro](img/cap03/fig-3-58.png){ align=right width="160" loading="lazy" }](img/cap03/fig-3-58.png)

**3.9** — Ib = 79.34 mA

Supernodo A–B con vA − vB = 60Ib e Ib = (24 − vA)/250.

??? note "Desarrollo del problema 3.9"

    --8<-- "src/course/respuestas/cap03/desarrollo/problema_3_9.md"

??? example "Código del problema 3.9"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap03/problemas/problema_3_9.cir"
        ```

    === "Python"

        ```python title="problema_3_9.py"
        --8<-- "src/course/respuestas/cap03/problemas/problema_3_9.py"
        ```

    === "Octave"

        ```matlab title="problema_3_9.m"
        --8<-- "src/course/respuestas/cap03/problemas/problema_3_9.m"
        ```

</div>

<div class="problema" id="p3-10" markdown>

[![Figura 3.59 del libro](img/cap03/fig-3-59.png){ align=right width="160" loading="lazy" }](img/cap03/fig-3-59.png)

**3.10** — Io = −4 A

LCK en L, M y R con Io = vL/8; sistema 3×3.

??? note "Desarrollo del problema 3.10"

    --8<-- "src/course/respuestas/cap03/desarrollo/problema_3_10.md"

??? example "Código del problema 3.10"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap03/problemas/problema_3_10.cir"
        ```

    === "Python"

        ```python title="problema_3_10.py"
        --8<-- "src/course/respuestas/cap03/problemas/problema_3_10.py"
        ```

    === "Octave"

        ```matlab title="problema_3_10.m"
        --8<-- "src/course/respuestas/cap03/problemas/problema_3_10.m"
        ```

</div>

<div class="problema" id="p3-11" markdown>

[![Figura 3.60 del libro](img/cap03/fig-3-60.png){ align=right width="160" loading="lazy" }](img/cap03/fig-3-60.png)

**3.11** — vo = 18.86 V; p 1 Ω = 293.9 W; p 2 Ω = 177.8 W; p 4 Ω = 238 W

LCK en Vo con vT = −12 V: (vo − 36)/1 + vo/2 + (vo + 12)/4 = 0; p = v²/R.

??? note "Desarrollo del problema 3.11"

    --8<-- "src/course/respuestas/cap03/desarrollo/problema_3_11.md"

??? example "Código del problema 3.11"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap03/problemas/problema_3_11.cir"
        ```

    === "Python"

        ```python title="problema_3_11.py"
        --8<-- "src/course/respuestas/cap03/problemas/problema_3_11.py"
        ```

    === "Octave"

        ```matlab title="problema_3_11.m"
        --8<-- "src/course/respuestas/cap03/problemas/problema_3_11.m"
        ```

</div>

<div class="problema" id="p3-12" markdown>

[![Figura 3.61 del libro](img/cap03/fig-3-61.png){ align=right width="160" loading="lazy" }](img/cap03/fig-3-61.png)

**3.12** — Vo = −8.333 V

LCK en A y B con Ix = vA/2; sistema 2×2.

??? note "Desarrollo del problema 3.12"

    --8<-- "src/course/respuestas/cap03/desarrollo/problema_3_12.md"

??? example "Código del problema 3.12"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap03/problemas/problema_3_12.cir"
        ```

    === "Python"

        ```python title="problema_3_12.py"
        --8<-- "src/course/respuestas/cap03/problemas/problema_3_12.py"
        ```

    === "Octave"

        ```matlab title="problema_3_12.m"
        --8<-- "src/course/respuestas/cap03/problemas/problema_3_12.m"
        ```

</div>

<div class="problema" id="p3-13" markdown>

[![Figura 3.62 del libro](img/cap03/fig-3-62.png){ align=right width="160" loading="lazy" }](img/cap03/fig-3-62.png)

**3.13** — v1 = 8 V; v2 = 8 V

LCK en v1 y v2; la corriente de la rama serie es (v1 − v2 − 2)/2.

??? note "Desarrollo del problema 3.13"

    --8<-- "src/course/respuestas/cap03/desarrollo/problema_3_13.md"

??? example "Código del problema 3.13"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap03/problemas/problema_3_13.cir"
        ```

    === "Python"

        ```python title="problema_3_13.py"
        --8<-- "src/course/respuestas/cap03/problemas/problema_3_13.py"
        ```

    === "Octave"

        ```matlab title="problema_3_13.m"
        --8<-- "src/course/respuestas/cap03/problemas/problema_3_13.m"
        ```

</div>

<div class="problema" id="p3-14" markdown>

[![Figura 3.63 del libro](img/cap03/fig-3-63.png){ align=right width="160" loading="lazy" }](img/cap03/fig-3-63.png)

**3.14** — vo = 20 V

LCK en A y B; sistema 2×2.

??? note "Desarrollo del problema 3.14"

    --8<-- "src/course/respuestas/cap03/desarrollo/problema_3_14.md"

??? example "Código del problema 3.14"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap03/problemas/problema_3_14.cir"
        ```

    === "Python"

        ```python title="problema_3_14.py"
        --8<-- "src/course/respuestas/cap03/problemas/problema_3_14.py"
        ```

    === "Octave"

        ```matlab title="problema_3_14.m"
        --8<-- "src/course/respuestas/cap03/problemas/problema_3_14.m"
        ```

</div>

<div class="problema" id="p3-15" markdown>

[![Figura 3.64 del libro](img/cap03/fig-3-64.png){ align=right width="160" loading="lazy" }](img/cap03/fig-3-64.png)

**3.15** — io = 29.45 A; p 6 S = 144.6 W; p 5 S = 129.6 W; p 3 S = 12 W

Supernodo L–M y LCK en R; p = Gv².

??? note "Desarrollo del problema 3.15"

    --8<-- "src/course/respuestas/cap03/desarrollo/problema_3_15.md"

??? example "Código del problema 3.15"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap03/problemas/problema_3_15.cir"
        ```

    === "Python"

        ```python title="problema_3_15.py"
        --8<-- "src/course/respuestas/cap03/problemas/problema_3_15.py"
        ```

    === "Octave"

        ```matlab title="problema_3_15.m"
        --8<-- "src/course/respuestas/cap03/problemas/problema_3_15.m"
        ```

</div>

<div class="problema" id="p3-16" markdown>

[![Figura 3.65 del libro](img/cap03/fig-3-65.png){ align=right width="160" loading="lazy" }](img/cap03/fig-3-65.png)

**3.16** — v1 = 18.86 V; v2 = 6.286 V; v3 = 13 V

v3 = 13 V; supernodo v1–v2 con v1 = 3v2.

??? note "Desarrollo del problema 3.16"

    --8<-- "src/course/respuestas/cap03/desarrollo/problema_3_16.md"

??? example "Código del problema 3.16"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap03/problemas/problema_3_16.cir"
        ```

    === "Python"

        ```python title="problema_3_16.py"
        --8<-- "src/course/respuestas/cap03/problemas/problema_3_16.py"
        ```

    === "Octave"

        ```matlab title="problema_3_16.m"
        --8<-- "src/course/respuestas/cap03/problemas/problema_3_16.m"
        ```

</div>

<div class="problema" id="p3-17" markdown>

[![Figura 3.66 del libro](img/cap03/fig-3-66.png){ align=right width="160" loading="lazy" }](img/cap03/fig-3-66.png)

**3.17** — i1 = 1.731 A

LCK en T y B con io = (60 − vT)/4. *Nota: El enunciado pide i1 y la figura sólo marca io; se toma i1 = io.*

??? note "Desarrollo del problema 3.17"

    --8<-- "src/course/respuestas/cap03/desarrollo/problema_3_17.md"

??? example "Código del problema 3.17"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap03/problemas/problema_3_17.cir"
        ```

    === "Python"

        ```python title="problema_3_17.py"
        --8<-- "src/course/respuestas/cap03/problemas/problema_3_17.py"
        ```

    === "Octave"

        ```matlab title="problema_3_17.m"
        --8<-- "src/course/respuestas/cap03/problemas/problema_3_17.m"
        ```

</div>

<div class="problema" id="p3-18" markdown>

[![Figura 3.67 del libro](img/cap03/fig-3-67.png){ align=right width="160" loading="lazy" }](img/cap03/fig-3-67.png)

**3.18** — v1 = 10 V; v2 = 20 V; v3 = 20 V

Supernodo 1–3 y LCK en el nodo 2.

??? note "Desarrollo del problema 3.18"

    --8<-- "src/course/respuestas/cap03/desarrollo/problema_3_18.md"

??? example "Código del problema 3.18"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap03/problemas/problema_3_18.cir"
        ```

    === "Python"

        ```python title="problema_3_18.py"
        --8<-- "src/course/respuestas/cap03/problemas/problema_3_18.py"
        ```

    === "Octave"

        ```matlab title="problema_3_18.m"
        --8<-- "src/course/respuestas/cap03/problemas/problema_3_18.m"
        ```

</div>

<div class="problema" id="p3-19" markdown>

[![Figura 3.68 del libro](img/cap03/fig-3-68.png){ align=right width="160" loading="lazy" }](img/cap03/fig-3-68.png)

**3.19** — v1 = 10 V; v2 = 4.933 V; v3 = 12.27 V

LCK en v1, v2 y v3; sistema 3×3.

??? note "Desarrollo del problema 3.19"

    --8<-- "src/course/respuestas/cap03/desarrollo/problema_3_19.md"

??? example "Código del problema 3.19"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap03/problemas/problema_3_19.cir"
        ```

    === "Python"

        ```python title="problema_3_19.py"
        --8<-- "src/course/respuestas/cap03/problemas/problema_3_19.py"
        ```

    === "Octave"

        ```matlab title="problema_3_19.m"
        --8<-- "src/course/respuestas/cap03/problemas/problema_3_19.m"
        ```

</div>

<div class="problema" id="p3-20" markdown>

[![Figura 3.69 del libro](img/cap03/fig-3-69.png){ align=right width="160" loading="lazy" }](img/cap03/fig-3-69.png)

**3.20** — v1 = −3 V; v2 = 4.5 V; v3 = −15 V

Un solo supernodo con los tres nodos: v1/4 + v2/1 + v3/4 = 0, v1 − v3 = 12, v1 − v2 = 2(v3/4).

??? note "Desarrollo del problema 3.20"

    --8<-- "src/course/respuestas/cap03/desarrollo/problema_3_20.md"

??? example "Código del problema 3.20"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap03/problemas/problema_3_20.cir"
        ```

    === "Python"

        ```python title="problema_3_20.py"
        --8<-- "src/course/respuestas/cap03/problemas/problema_3_20.py"
        ```

    === "Octave"

        ```matlab title="problema_3_20.m"
        --8<-- "src/course/respuestas/cap03/problemas/problema_3_20.m"
        ```

</div>

<div class="problema" id="p3-21" markdown>

[![Figura 3.70 del libro](img/cap03/fig-3-70.png){ align=right width="160" loading="lazy" }](img/cap03/fig-3-70.png)

**3.21** — v1 = 1 V; v2 = 3 V

Toda la corriente de la fuente llega a v2: v2 = 3 V; con vX = v2 − 3vo, LCK en v1.

??? note "Desarrollo del problema 3.21"

    --8<-- "src/course/respuestas/cap03/desarrollo/problema_3_21.md"

??? example "Código del problema 3.21"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap03/problemas/problema_3_21.cir"
        ```

    === "Python"

        ```python title="problema_3_21.py"
        --8<-- "src/course/respuestas/cap03/problemas/problema_3_21.py"
        ```

    === "Octave"

        ```matlab title="problema_3_21.m"
        --8<-- "src/course/respuestas/cap03/problemas/problema_3_21.m"
        ```

</div>

<div class="problema" id="p3-22" markdown>

[![Figura 3.71 del libro](img/cap03/fig-3-71.png){ align=right width="160" loading="lazy" }](img/cap03/fig-3-71.png)

**3.22** — v1 = −10.91 V; v2 = −100.4 V

LCK en v1 y v2 con vY = −5vo y vo = 12 − v1.

??? note "Desarrollo del problema 3.22"

    --8<-- "src/course/respuestas/cap03/desarrollo/problema_3_22.md"

??? example "Código del problema 3.22"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap03/problemas/problema_3_22.cir"
        ```

    === "Python"

        ```python title="problema_3_22.py"
        --8<-- "src/course/respuestas/cap03/problemas/problema_3_22.py"
        ```

    === "Octave"

        ```matlab title="problema_3_22.m"
        --8<-- "src/course/respuestas/cap03/problemas/problema_3_22.m"
        ```

</div>

<div class="problema" id="p3-23" markdown>

[![Figura 3.72 del libro](img/cap03/fig-3-72.png){ align=right width="160" loading="lazy" }](img/cap03/fig-3-72.png)

**3.23** — vo = 22.34 V

LCK en A y en el supernodo B–C con vB − vC = 2Vo.

??? note "Desarrollo del problema 3.23"

    --8<-- "src/course/respuestas/cap03/desarrollo/problema_3_23.md"

??? example "Código del problema 3.23"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap03/problemas/problema_3_23.cir"
        ```

    === "Python"

        ```python title="problema_3_23.py"
        --8<-- "src/course/respuestas/cap03/problemas/problema_3_23.py"
        ```

    === "Octave"

        ```matlab title="problema_3_23.m"
        --8<-- "src/course/respuestas/cap03/problemas/problema_3_23.m"
        ```

</div>

<div class="problema" id="p3-24" markdown>

[![Figura 3.73 del libro](img/cap03/fig-3-73.png){ align=right width="160" loading="lazy" }](img/cap03/fig-3-73.png)

**3.24** — Vo = 6.857 V

LCK en A, M y B (el nodo C queda fijado por los 2 A); sistema 3×3.

??? note "Desarrollo del problema 3.24"

    --8<-- "src/course/respuestas/cap03/desarrollo/problema_3_24.md"

??? example "Código del problema 3.24"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap03/problemas/problema_3_24.cir"
        ```

    === "Python"

        ```python title="problema_3_24.py"
        --8<-- "src/course/respuestas/cap03/problemas/problema_3_24.py"
        ```

    === "Octave"

        ```matlab title="problema_3_24.m"
        --8<-- "src/course/respuestas/cap03/problemas/problema_3_24.m"
        ```

</div>

<div class="problema" id="p3-25" markdown>

[![Figura 3.74 del libro](img/cap03/fig-3-74.png){ align=right width="160" loading="lazy" }](img/cap03/fig-3-74.png)

**3.25** — v1 = 25.52 V; v2 = 22.05 V; v3 = 14.84 V; v4 = 15.06 V

LCK en los cuatro nodos; G·v = i de 4×4.

??? note "Desarrollo del problema 3.25"

    --8<-- "src/course/respuestas/cap03/desarrollo/problema_3_25.md"

??? example "Código del problema 3.25"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap03/problemas/problema_3_25.cir"
        ```

    === "Python"

        ```python title="problema_3_25.py"
        --8<-- "src/course/respuestas/cap03/problemas/problema_3_25.py"
        ```

    === "Octave"

        ```matlab title="problema_3_25.m"
        --8<-- "src/course/respuestas/cap03/problemas/problema_3_25.m"
        ```

</div>

<div class="problema" id="p3-26" markdown>

[![Figura 3.75 del libro](img/cap03/fig-3-75.png){ align=right width="160" loading="lazy" }](img/cap03/fig-3-75.png)

**3.26** — v1 = −7.192 V; v2 = −2.779 V; v3 = 2.886 V

LCK en v1, v2 y v3 con io = (v1 − v3)/10; sistema 3×3.

??? note "Desarrollo del problema 3.26"

    --8<-- "src/course/respuestas/cap03/desarrollo/problema_3_26.md"

??? example "Código del problema 3.26"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap03/problemas/problema_3_26.cir"
        ```

    === "Python"

        ```python title="problema_3_26.py"
        --8<-- "src/course/respuestas/cap03/problemas/problema_3_26.py"
        ```

    === "Octave"

        ```matlab title="problema_3_26.m"
        --8<-- "src/course/respuestas/cap03/problemas/problema_3_26.m"
        ```

</div>

<div class="problema" id="p3-27" markdown>

[![Figura 3.76 del libro](img/cap03/fig-3-76.png){ align=right width="160" loading="lazy" }](img/cap03/fig-3-76.png)

**3.27** — v1 = 0.8977 V; v2 = 0.375 V; v3 = 1.352 V

LCK en v1, v2 y v3 con io = 4v2; sistema 3×3.

??? note "Desarrollo del problema 3.27"

    --8<-- "src/course/respuestas/cap03/desarrollo/problema_3_27.md"

??? example "Código del problema 3.27"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap03/problemas/problema_3_27.cir"
        ```

    === "Python"

        ```python title="problema_3_27.py"
        --8<-- "src/course/respuestas/cap03/problemas/problema_3_27.py"
        ```

    === "Octave"

        ```matlab title="problema_3_27.m"
        --8<-- "src/course/respuestas/cap03/problemas/problema_3_27.m"
        ```

</div>

<div class="problema" id="p3-28" markdown>

[![Figura 3.77 del libro](img/cap03/fig-3-77.png){ align=right width="160" loading="lazy" }](img/cap03/fig-3-77.png)

**3.28** — va = −5.278 V; vb = 10.28 V; vc = 0.6944 V; vd = −21.87 V

LCK en a, b, c y d (cada fuente en serie con su resistor); sistema 4×4.

??? note "Desarrollo del problema 3.28"

    --8<-- "src/course/respuestas/cap03/desarrollo/problema_3_28.md"

??? example "Código del problema 3.28"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap03/problemas/problema_3_28.cir"
        ```

    === "Python"

        ```python title="problema_3_28.py"
        --8<-- "src/course/respuestas/cap03/problemas/problema_3_28.py"
        ```

    === "Octave"

        ```matlab title="problema_3_28.m"
        --8<-- "src/course/respuestas/cap03/problemas/problema_3_28.m"
        ```

</div>

<div class="problema" id="p3-29" markdown>

[![Figura 3.78 del libro](img/cap03/fig-3-78.png){ align=right width="160" loading="lazy" }](img/cap03/fig-3-78.png)

**3.29** — V1 = −0.7708 V; V2 = 1.209 V; V3 = 2.309 V; V4 = 0.7076 V

LCK en los cuatro nodos; G·v = i de 4×4.

??? note "Desarrollo del problema 3.29"

    --8<-- "src/course/respuestas/cap03/desarrollo/problema_3_29.md"

??? example "Código del problema 3.29"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap03/problemas/problema_3_29.cir"
        ```

    === "Python"

        ```python title="problema_3_29.py"
        --8<-- "src/course/respuestas/cap03/problemas/problema_3_29.py"
        ```

    === "Octave"

        ```matlab title="problema_3_29.m"
        --8<-- "src/course/respuestas/cap03/problemas/problema_3_29.m"
        ```

</div>

<div class="problema" id="p3-30" markdown>

[![Figura 3.79 del libro](img/cap03/fig-3-79.png){ align=right width="160" loading="lazy" }](img/cap03/fig-3-79.png)

**3.30** — vo = 480 V; Io = 3 A

LTK en el lazo 40 Ω–120 V: Io = 120/40; LCK en vo: vo = 80·2Io. *Nota: Los dos conductores verticales cruzan las líneas horizontales de n1 y de vo sin punto ni salto. El libro dibuja un salto en los cruces sin unión (figura 3.77), así que por su convención serían uniones; pero entonces n1 y vo quedarían en cortocircuito con tierra (vo = 0) e Io seguiría valiendo 3 A. Se toman como cruces sin conexión, la única lectura en que vo no se anula.*

??? note "Desarrollo del problema 3.30"

    --8<-- "src/course/respuestas/cap03/desarrollo/problema_3_30.md"

??? example "Código del problema 3.30"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap03/problemas/problema_3_30.cir"
        ```

    === "Python"

        ```python title="problema_3_30.py"
        --8<-- "src/course/respuestas/cap03/problemas/problema_3_30.py"
        ```

    === "Octave"

        ```matlab title="problema_3_30.m"
        --8<-- "src/course/respuestas/cap03/problemas/problema_3_30.m"
        ```

</div>

<div class="problema" id="p3-31" markdown>

[![Figura 3.80 del libro](img/cap03/fig-3-80.png){ align=right width="160" loading="lazy" }](img/cap03/fig-3-80.png)

**3.31** — v1 = 4.97 V; v2 = 4.848 V; v3 = −0.1212 V

Supernodo v1–v2 con v2 − v1 = 4Io = v3 y LCK en v3; vo = v1 − v3.

??? note "Desarrollo del problema 3.31"

    --8<-- "src/course/respuestas/cap03/desarrollo/problema_3_31.md"

??? example "Código del problema 3.31"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap03/problemas/problema_3_31.cir"
        ```

    === "Python"

        ```python title="problema_3_31.py"
        --8<-- "src/course/respuestas/cap03/problemas/problema_3_31.py"
        ```

    === "Octave"

        ```matlab title="problema_3_31.m"
        --8<-- "src/course/respuestas/cap03/problemas/problema_3_31.m"
        ```

</div>

<div class="problema" id="p3-32" markdown>

[![Figura 3.81 del libro](img/cap03/fig-3-81.png){ align=right width="160" loading="lazy" }](img/cap03/fig-3-81.png)

**3.32** — v1 = 2 V; v2 = 12 V; v3 = −8 V

Las tres fuentes de tensión fijan los nodos: v2 = 12, v1 = v2 − 10, v3 = v2 − 20.

??? note "Desarrollo del problema 3.32"

    --8<-- "src/course/respuestas/cap03/desarrollo/problema_3_32.md"

??? example "Código del problema 3.32"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap03/problemas/problema_3_32.cir"
        ```

    === "Python"

        ```python title="problema_3_32.py"
        --8<-- "src/course/respuestas/cap03/problemas/problema_3_32.py"
        ```

    === "Octave"

        ```matlab title="problema_3_32.m"
        --8<-- "src/course/respuestas/cap03/problemas/problema_3_32.m"
        ```

</div>

## Secciones 3.4 y 3.5

<div class="problema" id="p3-33" markdown>

[![Figura 3.82 del libro](img/cap03/fig-3-82.png){ align=right width="160" loading="lazy" }](img/cap03/fig-3-82.png)

**3.33** — a) plano = sí; a) lazos = 4; a) lazos del redibujo = {1 Ω, 5 Ω, 3 Ω}, {4 Ω, 6 Ω, 5 Ω}, {2 Ω, 3 Ω, 6 Ω}, {4 Ω, 2 A}; a) contorno exterior = {1 Ω, 2 A, 2 Ω}; b) plano = sí; b) lazos = 3; b) lazos del redibujo = {3 Ω, 5 Ω, 12 V}, {2 Ω, 1 Ω, 5 Ω}, {4 Ω, 12 V, 1 Ω}; b) contorno exterior = {3 Ω, 2 Ω, 4 Ω}

Los dos tienen 4 nodos (el a, un K4 con una rama doble; el b, un K4): basta llevar una rama fuera del contorno para quitar el cruce. *Nota: Todo grafo de 4 nodos es plano. El redibujo se da por sus lazos, cada uno con los elementos de su contorno.*

??? note "Desarrollo del problema 3.33"

    --8<-- "src/course/respuestas/cap03/desarrollo/problema_3_33.md"

??? example "Código del problema 3.33"

    === "Python"

        ```python title="problema_3_33.py"
        --8<-- "src/course/respuestas/cap03/problemas/problema_3_33.py"
        ```

    === "Octave"

        ```matlab title="problema_3_33.m"
        --8<-- "src/course/respuestas/cap03/problemas/problema_3_33.m"
        ```

</div>

<div class="problema" id="p3-34" markdown>

[![Figura 3.83 del libro](img/cap03/fig-3-83.png){ align=right width="160" loading="lazy" }](img/cap03/fig-3-83.png)

**3.34** — a) plano = sí; a) lazos = 4; a) lazos del redibujo = {1 Ω, 7 Ω, 2 Ω}, {10 V, 5 Ω, 7 Ω}, {4 Ω, 3 Ω, 5 Ω}, {6 Ω, 2 Ω, 3 Ω}; a) contorno exterior = {1 Ω, 10 V, 4 Ω, 6 Ω}; b) plano = sí; b) lazos = 5; b) lazos del redibujo = {8 Ω, 4 Ω, 5 Ω}, {4 A, 7 Ω, 4 Ω}, {1 Ω, 5 Ω, 7 Ω}, {8 Ω, 3 Ω, 6 Ω}, {4 A, 2 Ω, 3 Ω}; b) contorno exterior = {1 Ω, 6 Ω, 2 Ω}

a) es una rueda: B al centro y A–E–C–D en el contorno. b) es un K5 sin la rama M–D: triángulo A–B–C con M adentro y D afuera. *Nota: Con 5 nodos, sólo el K5 completo no es plano, y ninguno de los dos lo es. En b) la línea del 4 Ω toca el lateral derecho sin salto y se toma como unión; si fuera un cruce, el circuito también es plano.*

??? note "Desarrollo del problema 3.34"

    --8<-- "src/course/respuestas/cap03/desarrollo/problema_3_34.md"

??? example "Código del problema 3.34"

    === "Python"

        ```python title="problema_3_34.py"
        --8<-- "src/course/respuestas/cap03/problemas/problema_3_34.py"
        ```

    === "Octave"

        ```matlab title="problema_3_34.m"
        --8<-- "src/course/respuestas/cap03/problemas/problema_3_34.m"
        ```

</div>

<div class="problema" id="p3-35" markdown>

[![Figura 3.54 del libro](img/cap03/fig-3-54.png){ align=right width="160" loading="lazy" }](img/cap03/fig-3-54.png)

**3.35** — vo = 20 V

LTK en los dos lazos: 7k i1 − 5k i2 = 10, −5k i1 + 9k i2 = 20; vo = 4k i2.

??? note "Desarrollo del problema 3.35"

    --8<-- "src/course/respuestas/cap03/desarrollo/problema_3_35.md"

??? example "Código del problema 3.35"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap03/problemas/problema_3_35.cir"
        ```

    === "Python"

        ```python title="problema_3_35.py"
        --8<-- "src/course/respuestas/cap03/problemas/problema_3_35.py"
        ```

    === "Octave"

        ```matlab title="problema_3_35.m"
        --8<-- "src/course/respuestas/cap03/problemas/problema_3_35.m"
        ```

</div>

<div class="problema" id="p3-36" markdown>

[![Figura 3.55 del libro](img/cap03/fig-3-55.png){ align=right width="160" loading="lazy" }](img/cap03/fig-3-55.png)

**3.36** — vo = 8.727 V; I1 = −0.8182 A; I2 = 1.455 A; I3 = −0.6364 A

LTK: 10 i1 − 6 i2 = 12, −6 i1 + 8 i2 = −10; vo = 6(i1 − i2).

??? note "Desarrollo del problema 3.36"

    --8<-- "src/course/respuestas/cap03/desarrollo/problema_3_36.md"

??? example "Código del problema 3.36"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap03/problemas/problema_3_36.cir"
        ```

    === "Python"

        ```python title="problema_3_36.py"
        --8<-- "src/course/respuestas/cap03/problemas/problema_3_36.py"
        ```

    === "Octave"

        ```matlab title="problema_3_36.m"
        --8<-- "src/course/respuestas/cap03/problemas/problema_3_36.m"
        ```

</div>

<div class="problema" id="p3-37" markdown>

[![Figura 3.57 del libro](img/cap03/fig-3-57.png){ align=right width="160" loading="lazy" }](img/cap03/fig-3-57.png)

**3.37** — vo = 1.111 V

LTK con vo = −2 i1: 6 i1 − i2 = −3, −9 i1 + 6 i2 = 3.

??? note "Desarrollo del problema 3.37"

    --8<-- "src/course/respuestas/cap03/desarrollo/problema_3_37.md"

??? example "Código del problema 3.37"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap03/problemas/problema_3_37.cir"
        ```

    === "Python"

        ```python title="problema_3_37.py"
        --8<-- "src/course/respuestas/cap03/problemas/problema_3_37.py"
        ```

    === "Octave"

        ```matlab title="problema_3_37.m"
        --8<-- "src/course/respuestas/cap03/problemas/problema_3_37.m"
        ```

</div>

<div class="problema" id="p3-38" markdown>

[![Figura 3.84 del libro](img/cap03/fig-3-84.png){ align=right width="160" loading="lazy" }](img/cap03/fig-3-84.png)

**3.38** — Io = −1.45 A

Superlazo i1–i2 con i2 − i1 = 4; i3 = −2 por la fuente de 2 A; LTK en i4; Io = i3 − i4.

??? note "Desarrollo del problema 3.38"

    --8<-- "src/course/respuestas/cap03/desarrollo/problema_3_38.md"

??? example "Código del problema 3.38"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap03/problemas/problema_3_38.cir"
        ```

    === "Python"

        ```python title="problema_3_38.py"
        --8<-- "src/course/respuestas/cap03/problemas/problema_3_38.py"
        ```

    === "Octave"

        ```matlab title="problema_3_38.m"
        --8<-- "src/course/respuestas/cap03/problemas/problema_3_38.m"
        ```

</div>

<div class="problema" id="p3-39" markdown>

[![Figura 3.85 del libro](img/cap03/fig-3-85.png){ align=right width="160" loading="lazy" }](img/cap03/fig-3-85.png)

**3.39** — i1 = 0.8 A; i2 = −0.9 A

LTK con Ix = i1 − i2: 8 i1 − 4 i2 = 10, −6 i1 + 8 i2 = −12.

??? note "Desarrollo del problema 3.39"

    --8<-- "src/course/respuestas/cap03/desarrollo/problema_3_39.md"

??? example "Código del problema 3.39"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap03/problemas/problema_3_39.cir"
        ```

    === "Python"

        ```python title="problema_3_39.py"
        --8<-- "src/course/respuestas/cap03/problemas/problema_3_39.py"
        ```

    === "Octave"

        ```matlab title="problema_3_39.m"
        --8<-- "src/course/respuestas/cap03/problemas/problema_3_39.m"
        ```

</div>

<div class="problema" id="p3-40" markdown>

[![Figura 3.86 del libro](img/cap03/fig-3-86.png){ align=right width="160" loading="lazy" }](img/cap03/fig-3-86.png)

**3.40** — io = 4.286 mA

LTK en los tres lazos; io = i1. *Nota: El puente está equilibrado (6/4 = 6/4): el 2 kΩ no conduce e io = 30/(2k + 10k ∥ 10k).*

??? note "Desarrollo del problema 3.40"

    --8<-- "src/course/respuestas/cap03/desarrollo/problema_3_40.md"

??? example "Código del problema 3.40"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap03/problemas/problema_3_40.cir"
        ```

    === "Python"

        ```python title="problema_3_40.py"
        --8<-- "src/course/respuestas/cap03/problemas/problema_3_40.py"
        ```

    === "Octave"

        ```matlab title="problema_3_40.m"
        --8<-- "src/course/respuestas/cap03/problemas/problema_3_40.m"
        ```

</div>

<div class="problema" id="p3-41" markdown>

[![Figura 3.87 del libro](img/cap03/fig-3-87.png){ align=right width="160" loading="lazy" }](img/cap03/fig-3-87.png)

**3.41** — i = 1.188 A

LTK en los tres lazos; i = i3 − i2.

??? note "Desarrollo del problema 3.41"

    --8<-- "src/course/respuestas/cap03/desarrollo/problema_3_41.md"

??? example "Código del problema 3.41"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap03/problemas/problema_3_41.cir"
        ```

    === "Python"

        ```python title="problema_3_41.py"
        --8<-- "src/course/respuestas/cap03/problemas/problema_3_41.py"
        ```

    === "Octave"

        ```matlab title="problema_3_41.m"
        --8<-- "src/course/respuestas/cap03/problemas/problema_3_41.m"
        ```

</div>

<div class="problema" id="p3-42" markdown>

[![Figura 3.88 del libro](img/cap03/fig-3-88.png){ align=right width="160" loading="lazy" }](img/cap03/fig-3-88.png)

**3.42** — i1 = 0.48 A; i2 = 0.4 A; i3 = 0.44 A

LTK en los tres lazos; sistema 3×3.

??? note "Desarrollo del problema 3.42"

    --8<-- "src/course/respuestas/cap03/desarrollo/problema_3_42.md"

??? example "Código del problema 3.42"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap03/problemas/problema_3_42.cir"
        ```

    === "Python"

        ```python title="problema_3_42.py"
        --8<-- "src/course/respuestas/cap03/problemas/problema_3_42.py"
        ```

    === "Octave"

        ```matlab title="problema_3_42.m"
        --8<-- "src/course/respuestas/cap03/problemas/problema_3_42.m"
        ```

</div>

<div class="problema" id="p3-43" markdown>

[![Figura 3.89 del libro](img/cap03/fig-3-89.png){ align=right width="160" loading="lazy" }](img/cap03/fig-3-89.png)

**3.43** — vab = 53.33 V; io = 1.778 A

LTK en los tres lazos; io = i3 y vab = 30 io.

??? note "Desarrollo del problema 3.43"

    --8<-- "src/course/respuestas/cap03/desarrollo/problema_3_43.md"

??? example "Código del problema 3.43"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap03/problemas/problema_3_43.cir"
        ```

    === "Python"

        ```python title="problema_3_43.py"
        --8<-- "src/course/respuestas/cap03/problemas/problema_3_43.py"
        ```

    === "Octave"

        ```matlab title="problema_3_43.m"
        --8<-- "src/course/respuestas/cap03/problemas/problema_3_43.m"
        ```

</div>

<div class="problema" id="p3-44" markdown>

[![Figura 3.90 del libro](img/cap03/fig-3-90.png){ align=right width="160" loading="lazy" }](img/cap03/fig-3-90.png)

**3.44** — io = −1.733 A

Superlazo i2–i3 con i3 − i2 = 3 y LTK en i1; io = i2 − i1.

??? note "Desarrollo del problema 3.44"

    --8<-- "src/course/respuestas/cap03/desarrollo/problema_3_44.md"

??? example "Código del problema 3.44"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap03/problemas/problema_3_44.cir"
        ```

    === "Python"

        ```python title="problema_3_44.py"
        --8<-- "src/course/respuestas/cap03/problemas/problema_3_44.py"
        ```

    === "Octave"

        ```matlab title="problema_3_44.m"
        --8<-- "src/course/respuestas/cap03/problemas/problema_3_44.m"
        ```

</div>

<div class="problema" id="p3-45" markdown>

[![Figura 3.91 del libro](img/cap03/fig-3-91.png){ align=right width="160" loading="lazy" }](img/cap03/fig-3-91.png)

**3.45** — i = 8.561 A

Superlazo i1–i2 con i2 − i1 = 4 y LTK en i3 e i4; i = i3.

??? note "Desarrollo del problema 3.45"

    --8<-- "src/course/respuestas/cap03/desarrollo/problema_3_45.md"

??? example "Código del problema 3.45"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap03/problemas/problema_3_45.cir"
        ```

    === "Python"

        ```python title="problema_3_45.py"
        --8<-- "src/course/respuestas/cap03/problemas/problema_3_45.py"
        ```

    === "Octave"

        ```matlab title="problema_3_45.m"
        --8<-- "src/course/respuestas/cap03/problemas/problema_3_45.m"
        ```

</div>

<div class="problema" id="p3-46" markdown>

[![Figura 3.92 del libro](img/cap03/fig-3-92.png){ align=right width="160" loading="lazy" }](img/cap03/fig-3-92.png)

**3.46** — i1 = 1.217 A; i2 = 0.1739 A

LTK con vo = 3 i1: 11 i1 − 8 i2 = 12, −2 i1 + 14 i2 = 0.

??? note "Desarrollo del problema 3.46"

    --8<-- "src/course/respuestas/cap03/desarrollo/problema_3_46.md"

??? example "Código del problema 3.46"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap03/problemas/problema_3_46.cir"
        ```

    === "Python"

        ```python title="problema_3_46.py"
        --8<-- "src/course/respuestas/cap03/problemas/problema_3_46.py"
        ```

    === "Octave"

        ```matlab title="problema_3_46.m"
        --8<-- "src/course/respuestas/cap03/problemas/problema_3_46.m"
        ```

</div>

<div class="problema" id="p3-47" markdown>

[![Figura 3.68 del libro](img/cap03/fig-3-68.png){ align=right width="160" loading="lazy" }](img/cap03/fig-3-68.png)

**3.47** — v1 = 10 V; v2 = 4.933 V; v3 = 12.27 V

Las dos fuentes de corriente fijan iA = 5 e iB = 3; LTK en iC, iD, iE; tensiones por ley de Ohm.

??? note "Desarrollo del problema 3.47"

    --8<-- "src/course/respuestas/cap03/desarrollo/problema_3_47.md"

??? example "Código del problema 3.47"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap03/problemas/problema_3_47.cir"
        ```

    === "Python"

        ```python title="problema_3_47.py"
        --8<-- "src/course/respuestas/cap03/problemas/problema_3_47.py"
        ```

    === "Octave"

        ```matlab title="problema_3_47.m"
        --8<-- "src/course/respuestas/cap03/problemas/problema_3_47.m"
        ```

</div>

<div class="problema" id="p3-48" markdown>

[![Figura 3.93 del libro](img/cap03/fig-3-93.png){ align=right width="160" loading="lazy" }](img/cap03/fig-3-93.png)

**3.48** — i 10 kΩ = 0.2957 mA

LTK en los cuatro lazos (en kΩ y mA); la corriente que baja es i2 − i3.

??? note "Desarrollo del problema 3.48"

    --8<-- "src/course/respuestas/cap03/desarrollo/problema_3_48.md"

??? example "Código del problema 3.48"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap03/problemas/problema_3_48.cir"
        ```

    === "Python"

        ```python title="problema_3_48.py"
        --8<-- "src/course/respuestas/cap03/problemas/problema_3_48.py"
        ```

    === "Octave"

        ```matlab title="problema_3_48.m"
        --8<-- "src/course/respuestas/cap03/problemas/problema_3_48.m"
        ```

</div>

<div class="problema" id="p3-49" markdown>

[![Figura 3.94 del libro](img/cap03/fig-3-94.png){ align=right width="160" loading="lazy" }](img/cap03/fig-3-94.png)

**3.49** — vo = 33.78 V; io = 10.67 A

Superlazo de los dos lazos inferiores con i2 − i1 = 2io e io = −i1; LTK en el lazo superior.

??? note "Desarrollo del problema 3.49"

    --8<-- "src/course/respuestas/cap03/desarrollo/problema_3_49.md"

??? example "Código del problema 3.49"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap03/problemas/problema_3_49.cir"
        ```

    === "Python"

        ```python title="problema_3_49.py"
        --8<-- "src/course/respuestas/cap03/problemas/problema_3_49.py"
        ```

    === "Octave"

        ```matlab title="problema_3_49.m"
        --8<-- "src/course/respuestas/cap03/problemas/problema_3_49.m"
        ```

</div>

<div class="problema" id="p3-50" markdown>

[![Figura 3.95 del libro](img/cap03/fig-3-95.png){ align=right width="160" loading="lazy" }](img/cap03/fig-3-95.png)

**3.50** — io = 1.731 A

Superlazo i2–i3 con i3 − i2 = 3io y LTK en i1; io = i1.

??? note "Desarrollo del problema 3.50"

    --8<-- "src/course/respuestas/cap03/desarrollo/problema_3_50.md"

??? example "Código del problema 3.50"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap03/problemas/problema_3_50.cir"
        ```

    === "Python"

        ```python title="problema_3_50.py"
        --8<-- "src/course/respuestas/cap03/problemas/problema_3_50.py"
        ```

    === "Octave"

        ```matlab title="problema_3_50.m"
        --8<-- "src/course/respuestas/cap03/problemas/problema_3_50.m"
        ```

</div>

<div class="problema" id="p3-51" markdown>

[![Figura 3.96 del libro](img/cap03/fig-3-96.png){ align=right width="160" loading="lazy" }](img/cap03/fig-3-96.png)

**3.51** — vo = 20 V

i1 = 5 A; LTK en los dos lazos inferiores; vo = 4(i2 − i3).

??? note "Desarrollo del problema 3.51"

    --8<-- "src/course/respuestas/cap03/desarrollo/problema_3_51.md"

??? example "Código del problema 3.51"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap03/problemas/problema_3_51.cir"
        ```

    === "Python"

        ```python title="problema_3_51.py"
        --8<-- "src/course/respuestas/cap03/problemas/problema_3_51.py"
        ```

    === "Octave"

        ```matlab title="problema_3_51.m"
        --8<-- "src/course/respuestas/cap03/problemas/problema_3_51.m"
        ```

</div>

<div class="problema" id="p3-52" markdown>

[![Figura 3.97 del libro](img/cap03/fig-3-97.png){ align=right width="160" loading="lazy" }](img/cap03/fig-3-97.png)

**3.52** — i1 = 3.5 A; i2 = −0.5 A; i3 = 2.5 A

Superlazo i2–i3 con i3 − i2 = 3 y vo = 2(i1 − i2); LTK en i1.

??? note "Desarrollo del problema 3.52"

    --8<-- "src/course/respuestas/cap03/desarrollo/problema_3_52.md"

??? example "Código del problema 3.52"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap03/problemas/problema_3_52.cir"
        ```

    === "Python"

        ```python title="problema_3_52.py"
        --8<-- "src/course/respuestas/cap03/problemas/problema_3_52.py"
        ```

    === "Octave"

        ```matlab title="problema_3_52.m"
        --8<-- "src/course/respuestas/cap03/problemas/problema_3_52.m"
        ```

</div>

<div class="problema" id="p3-53" markdown>

[![Figura 3.98 del libro](img/cap03/fig-3-98.png){ align=right width="160" loading="lazy" }](img/cap03/fig-3-98.png)

**3.53** — I1 = 1.62 mA; I2 = −1.02 mA; I3 = −2.461 mA; I4 = −3 mA; I5 = −2.423 mA

I4 = −3 mA por la fuente del borde; LTK en los otros cuatro lazos (en kΩ y mA).

??? note "Desarrollo del problema 3.53"

    --8<-- "src/course/respuestas/cap03/desarrollo/problema_3_53.md"

??? example "Código del problema 3.53"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap03/problemas/problema_3_53.cir"
        ```

    === "Python"

        ```python title="problema_3_53.py"
        --8<-- "src/course/respuestas/cap03/problemas/problema_3_53.py"
        ```

    === "Octave"

        ```matlab title="problema_3_53.m"
        --8<-- "src/course/respuestas/cap03/problemas/problema_3_53.m"
        ```

</div>

<div class="problema" id="p3-54" markdown>

[![Figura 3.99 del libro](img/cap03/fig-3-99.png){ align=right width="160" loading="lazy" }](img/cap03/fig-3-99.png)

**3.54** — i1 = 5.25 mA; i2 = 8.5 mA; i3 = 10.25 mA

LTK en los tres lazos (en kΩ y mA).

??? note "Desarrollo del problema 3.54"

    --8<-- "src/course/respuestas/cap03/desarrollo/problema_3_54.md"

??? example "Código del problema 3.54"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap03/problemas/problema_3_54.cir"
        ```

    === "Python"

        ```python title="problema_3_54.py"
        --8<-- "src/course/respuestas/cap03/problemas/problema_3_54.py"
        ```

    === "Octave"

        ```matlab title="problema_3_54.m"
        --8<-- "src/course/respuestas/cap03/problemas/problema_3_54.m"
        ```

</div>

<div class="problema" id="p3-55" markdown>

[![Figura 3.100 del libro](img/cap03/fig-3-100.png){ align=right width="160" loading="lazy" }](img/cap03/fig-3-100.png)

**3.55** — I1 = −1 A; I2 = 0 A; I3 = 2 A

Supernodo TL–TR (vTL − vTR = 10), vBL = 8 V y LCK en X: vTR = 4 V, vX = 8 V. *Nota: Las diagonales se cruzan sin salto: se toma el cruce como nodo, al que llegan las cuatro ramas con I1, I2, I3 y la fuente de 1 A. Se resolvió por nodos, más corto que por lazos.*

??? note "Desarrollo del problema 3.55"

    --8<-- "src/course/respuestas/cap03/desarrollo/problema_3_55.md"

??? example "Código del problema 3.55"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap03/problemas/problema_3_55.cir"
        ```

    === "Python"

        ```python title="problema_3_55.py"
        --8<-- "src/course/respuestas/cap03/problemas/problema_3_55.py"
        ```

    === "Octave"

        ```matlab title="problema_3_55.m"
        --8<-- "src/course/respuestas/cap03/problemas/problema_3_55.m"
        ```

</div>

<div class="problema" id="p3-56" markdown>

[![Figura 3.101 del libro](img/cap03/fig-3-101.png){ align=right width="160" loading="lazy" }](img/cap03/fig-3-101.png)

**3.56** — v1 = 6 V; v2 = 6 V

LTK en los tres lazos; v1 = 2 i3, v2 = 2 i2.

??? note "Desarrollo del problema 3.56"

    --8<-- "src/course/respuestas/cap03/desarrollo/problema_3_56.md"

??? example "Código del problema 3.56"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap03/problemas/problema_3_56.cir"
        ```

    === "Python"

        ```python title="problema_3_56.py"
        --8<-- "src/course/respuestas/cap03/problemas/problema_3_56.py"
        ```

    === "Octave"

        ```matlab title="problema_3_56.m"
        --8<-- "src/course/respuestas/cap03/problemas/problema_3_56.m"
        ```

</div>

<div class="problema" id="p3-57" markdown>

[![Figura 3.102 del libro](img/cap03/fig-3-102.png){ align=right width="160" loading="lazy" }](img/cap03/fig-3-102.png)

**3.57** — R = 3.231 kΩ; V1 = 28 V; V2 = 72 V

Un solo lazo: V2 = 4k·io, V1 = 100 − V2 y R ∥ 3k = V1/io.

??? note "Desarrollo del problema 3.57"

    --8<-- "src/course/respuestas/cap03/desarrollo/problema_3_57.md"

??? example "Código del problema 3.57"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap03/problemas/problema_3_57.cir"
        ```

    === "Python"

        ```python title="problema_3_57.py"
        --8<-- "src/course/respuestas/cap03/problemas/problema_3_57.py"
        ```

    === "Octave"

        ```matlab title="problema_3_57.m"
        --8<-- "src/course/respuestas/cap03/problemas/problema_3_57.m"
        ```

</div>

<div class="problema" id="p3-58" markdown>

[![Figura 3.103 del libro](img/cap03/fig-3-103.png){ align=right width="160" loading="lazy" }](img/cap03/fig-3-103.png)

**3.58** — i1 = −3 A; i2 = 0 A; i3 = 3 A

LTK en los tres lazos; por simetría i2 = 0 e i3 = −i1.

??? note "Desarrollo del problema 3.58"

    --8<-- "src/course/respuestas/cap03/desarrollo/problema_3_58.md"

??? example "Código del problema 3.58"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap03/problemas/problema_3_58.cir"
        ```

    === "Python"

        ```python title="problema_3_58.py"
        --8<-- "src/course/respuestas/cap03/problemas/problema_3_58.py"
        ```

    === "Octave"

        ```matlab title="problema_3_58.m"
        --8<-- "src/course/respuestas/cap03/problemas/problema_3_58.m"
        ```

</div>

<div class="problema" id="p3-59" markdown>

[![Figura 3.79 del libro](img/cap03/fig-3-79.png){ align=right width="160" loading="lazy" }](img/cap03/fig-3-79.png)

**3.59** — vo = 480 V; Io = 3 A

LTK en el lazo B: 40 Io = 120; el lazo C lleva 2Io y vo = 80·2Io. *Nota: Igual que en el 3.30, los cruces de los conductores verticales se toman sin conexión.*

??? note "Desarrollo del problema 3.59"

    --8<-- "src/course/respuestas/cap03/desarrollo/problema_3_59.md"

??? example "Código del problema 3.59"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap03/problemas/problema_3_59.cir"
        ```

    === "Python"

        ```python title="problema_3_59.py"
        --8<-- "src/course/respuestas/cap03/problemas/problema_3_59.py"
        ```

    === "Octave"

        ```matlab title="problema_3_59.m"
        --8<-- "src/course/respuestas/cap03/problemas/problema_3_59.m"
        ```

</div>

<div class="problema" id="p3-60" markdown>

[![Figura 3.104 del libro](img/cap03/fig-3-104.png){ align=right width="160" loading="lazy" }](img/cap03/fig-3-104.png)

**3.60** — p 1 Ω = 2.041 W; p 4 Ω = 18.37 W; p 8 Ω = 5.878 W; p 2 Ω = 4.939 W

io = −i1 e i3 = 0.5io; LTK en los dos lazos inferiores; p = Ri².

??? note "Desarrollo del problema 3.60"

    --8<-- "src/course/respuestas/cap03/desarrollo/problema_3_60.md"

??? example "Código del problema 3.60"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap03/problemas/problema_3_60.cir"
        ```

    === "Python"

        ```python title="problema_3_60.py"
        --8<-- "src/course/respuestas/cap03/problemas/problema_3_60.py"
        ```

    === "Octave"

        ```matlab title="problema_3_60.m"
        --8<-- "src/course/respuestas/cap03/problemas/problema_3_60.m"
        ```

</div>

<div class="problema" id="p3-61" markdown>

[![Figura 3.105 del libro](img/cap03/fig-3-105.png){ align=right width="160" loading="lazy" }](img/cap03/fig-3-105.png)

**3.61** — io/is = −0.3

i1 = is; LTK en los otros dos lazos con vo = 30(i1 − i2); io = i3.

??? note "Desarrollo del problema 3.61"

    --8<-- "src/course/respuestas/cap03/desarrollo/problema_3_61.md"

??? example "Código del problema 3.61"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap03/problemas/problema_3_61.cir"
        ```

    === "Python"

        ```python title="problema_3_61.py"
        --8<-- "src/course/respuestas/cap03/problemas/problema_3_61.py"
        ```

    === "Octave"

        ```matlab title="problema_3_61.m"
        --8<-- "src/course/respuestas/cap03/problemas/problema_3_61.m"
        ```

</div>

<div class="problema" id="p3-62" markdown>

[![Figura 3.106 del libro](img/cap03/fig-3-106.png){ align=right width="160" loading="lazy" }](img/cap03/fig-3-106.png)

**3.62** — i1 = 2 mA; i2 = 6 mA; i3 = 2 mA

Un superlazo con los tres lazos: 4 i1 + 8 i2 + 2 i3 = 60, i2 − i1 = 4, i2 − i3 = 2 i1.

??? note "Desarrollo del problema 3.62"

    --8<-- "src/course/respuestas/cap03/desarrollo/problema_3_62.md"

??? example "Código del problema 3.62"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap03/problemas/problema_3_62.cir"
        ```

    === "Python"

        ```python title="problema_3_62.py"
        --8<-- "src/course/respuestas/cap03/problemas/problema_3_62.py"
        ```

    === "Octave"

        ```matlab title="problema_3_62.m"
        --8<-- "src/course/respuestas/cap03/problemas/problema_3_62.m"
        ```

</div>

<div class="problema" id="p3-63" markdown>

[![Figura 3.107 del libro](img/cap03/fig-3-107.png){ align=right width="160" loading="lazy" }](img/cap03/fig-3-107.png)

**3.63** — vx = −4 V; ix = 2.105 A

LCK en N: −vx/2 = 3 + vx/4, vx = −4 V; LCK en T con ix = (50 − vT)/10.

??? note "Desarrollo del problema 3.63"

    --8<-- "src/course/respuestas/cap03/desarrollo/problema_3_63.md"

??? example "Código del problema 3.63"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap03/problemas/problema_3_63.cir"
        ```

    === "Python"

        ```python title="problema_3_63.py"
        --8<-- "src/course/respuestas/cap03/problemas/problema_3_63.py"
        ```

    === "Octave"

        ```matlab title="problema_3_63.m"
        --8<-- "src/course/respuestas/cap03/problemas/problema_3_63.m"
        ```

</div>

<div class="problema" id="p3-64" markdown>

[![Figura 3.108 del libro](img/cap03/fig-3-108.png){ align=right width="160" loading="lazy" }](img/cap03/fig-3-108.png)

**3.64** — vo = 1.176 V; io = 0.1961 A

LCK en A y en el supernodo B–M, con io = (vA − vM)/10 y vo = vA − vB.

??? note "Desarrollo del problema 3.64"

    --8<-- "src/course/respuestas/cap03/desarrollo/problema_3_64.md"

??? example "Código del problema 3.64"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap03/problemas/problema_3_64.cir"
        ```

    === "Python"

        ```python title="problema_3_64.py"
        --8<-- "src/course/respuestas/cap03/problemas/problema_3_64.py"
        ```

    === "Octave"

        ```matlab title="problema_3_64.m"
        --8<-- "src/course/respuestas/cap03/problemas/problema_3_64.m"
        ```

</div>

<div class="problema" id="p3-65" markdown>

[![Figura 3.109 del libro](img/cap03/fig-3-109.png){ align=right width="160" loading="lazy" }](img/cap03/fig-3-109.png)

**3.65** — i1 = 2.17 A; i2 = 1.991 A; i3 = 1.812 A; i4 = 2.094 A; i5 = 2.249 A

LTK en los cinco lazos; sistema 5×5.

??? note "Desarrollo del problema 3.65"

    --8<-- "src/course/respuestas/cap03/desarrollo/problema_3_65.md"

??? example "Código del problema 3.65"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap03/problemas/problema_3_65.cir"
        ```

    === "Python"

        ```python title="problema_3_65.py"
        --8<-- "src/course/respuestas/cap03/problemas/problema_3_65.py"
        ```

    === "Octave"

        ```matlab title="problema_3_65.m"
        --8<-- "src/course/respuestas/cap03/problemas/problema_3_65.m"
        ```

</div>

<div class="problema" id="p3-66" markdown>

[![Figura 3.110 del libro](img/cap03/fig-3-110.png){ align=right width="160" loading="lazy" }](img/cap03/fig-3-110.png)

**3.66** — ecuaciones = 30i1 − 4i2 − 6i3 − 2i4 = −12, −4i1 + 30i2 − 2i4 − 6i5 = −16, −6i1 + 18i3 − 4i4 = 30, −2i1 − 2i2 − 4i3 + 12i4 − 4i5 = 0, −6i2 − 4i4 + 18i5 = −32; i1 = −0.2779 A; i2 = −1.049 A; i3 = 1.468 A; i4 = −0.4761 A; i5 = −2.233 A

LTK en los cinco lazos (Ω y V); se resuelve el sistema 5×5.

??? note "Desarrollo del problema 3.66"

    --8<-- "src/course/respuestas/cap03/desarrollo/problema_3_66.md"

??? example "Código del problema 3.66"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap03/problemas/problema_3_66.cir"
        ```

    === "Python"

        ```python title="problema_3_66.py"
        --8<-- "src/course/respuestas/cap03/problemas/problema_3_66.py"
        ```

    === "Octave"

        ```matlab title="problema_3_66.m"
        --8<-- "src/course/respuestas/cap03/problemas/problema_3_66.m"
        ```

</div>

## Sección 3.6

<div class="problema" id="p3-67" markdown>

[![Figura 3.111 del libro](img/cap03/fig-3-111.png){ align=right width="160" loading="lazy" }](img/cap03/fig-3-111.png)

**3.67** — ecuaciones = 0.35v1 − 0.25v2 = 3Vo − 2, −0.25v1 + 0.95v2 − 0.5v3 = 0, −0.5v2 + 0.5v3 = 6, con Vo = v2 − v3; Vo = −12 V

G por inspección (diagonal: suma de conductancias; fuera: menos la conductancia común); la fuente dependiente se escribe como fuente y luego se reemplaza Vo.

??? note "Desarrollo del problema 3.67"

    --8<-- "src/course/respuestas/cap03/desarrollo/problema_3_67.md"

??? example "Código del problema 3.67"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap03/problemas/problema_3_67.cir"
        ```

    === "Python"

        ```python title="problema_3_67.py"
        --8<-- "src/course/respuestas/cap03/problemas/problema_3_67.py"
        ```

    === "Octave"

        ```matlab title="problema_3_67.m"
        --8<-- "src/course/respuestas/cap03/problemas/problema_3_67.m"
        ```

</div>

<div class="problema" id="p3-68" markdown>

[![Figura 3.112 del libro](img/cap03/fig-3-112.png){ align=right width="160" loading="lazy" }](img/cap03/fig-3-112.png)

**3.68** — Vo = 32.36 V

Nodal por inspección en A y B (la rama 25 Ω–24 V como fuente de Norton).

??? note "Desarrollo del problema 3.68"

    --8<-- "src/course/respuestas/cap03/desarrollo/problema_3_68.md"

??? example "Código del problema 3.68"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap03/problemas/problema_3_68.cir"
        ```

    === "Python"

        ```python title="problema_3_68.py"
        --8<-- "src/course/respuestas/cap03/problemas/problema_3_68.py"
        ```

    === "Octave"

        ```matlab title="problema_3_68.m"
        --8<-- "src/course/respuestas/cap03/problemas/problema_3_68.m"
        ```

</div>

<div class="problema" id="p3-69" markdown>

[![Figura 3.113 del libro](img/cap03/fig-3-113.png){ align=right width="160" loading="lazy" }](img/cap03/fig-3-113.png)

**3.69** — ecuaciones = 1.75v1 − 0.25v2 − v3 = 20, −0.25v1 + v2 − 0.25v3 = 5, −v1 − 0.25v2 + 1.25v3 = 5 (conductancias en mS, corrientes en mA); v1 = 36.43 V; v2 = 23.57 V; v3 = 37.86 V

G por inspección y vector de fuentes de corriente que entran a cada nodo.

??? note "Desarrollo del problema 3.69"

    --8<-- "src/course/respuestas/cap03/desarrollo/problema_3_69.md"

??? example "Código del problema 3.69"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap03/problemas/problema_3_69.cir"
        ```

    === "Python"

        ```python title="problema_3_69.py"
        --8<-- "src/course/respuestas/cap03/problemas/problema_3_69.py"
        ```

    === "Octave"

        ```matlab title="problema_3_69.m"
        --8<-- "src/course/respuestas/cap03/problemas/problema_3_69.m"
        ```

</div>

<div class="problema" id="p3-70" markdown>

[![Figura 3.114 del libro](img/cap03/fig-3-114.png){ align=right width="160" loading="lazy" }](img/cap03/fig-3-114.png)

**3.70** — ecuaciones = 3V1 = 4 + 4ix, 5V2 = −2 − 4ix, con ix = 2V1; V1 = −0.8 V; V2 = 0.88 V

G diagonal por inspección (no hay conductancia entre V1 y V2); se reemplaza ix.

??? note "Desarrollo del problema 3.70"

    --8<-- "src/course/respuestas/cap03/desarrollo/problema_3_70.md"

??? example "Código del problema 3.70"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap03/problemas/problema_3_70.cir"
        ```

    === "Python"

        ```python title="problema_3_70.py"
        --8<-- "src/course/respuestas/cap03/problemas/problema_3_70.py"
        ```

    === "Octave"

        ```matlab title="problema_3_70.m"
        --8<-- "src/course/respuestas/cap03/problemas/problema_3_70.m"
        ```

</div>

<div class="problema" id="p3-71" markdown>

[![Figura 3.115 del libro](img/cap03/fig-3-115.png){ align=right width="160" loading="lazy" }](img/cap03/fig-3-115.png)

**3.71** — ecuaciones = 9i1 − 4i2 − 5i3 = 10, −4i1 + 7i2 − i3 = −5, −5i1 − i2 + 9i3 = 0; i1 = 2.085 A; i2 = 0.6533 A; i3 = 1.231 A

R por inspección y tensiones de fuente de cada lazo.

??? note "Desarrollo del problema 3.71"

    --8<-- "src/course/respuestas/cap03/desarrollo/problema_3_71.md"

??? example "Código del problema 3.71"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap03/problemas/problema_3_71.cir"
        ```

    === "Python"

        ```python title="problema_3_71.py"
        --8<-- "src/course/respuestas/cap03/problemas/problema_3_71.py"
        ```

    === "Octave"

        ```matlab title="problema_3_71.m"
        --8<-- "src/course/respuestas/cap03/problemas/problema_3_71.m"
        ```

</div>

<div class="problema" id="p3-72" markdown>

[![Figura 3.116 del libro](img/cap03/fig-3-116.png){ align=right width="160" loading="lazy" }](img/cap03/fig-3-116.png)

**3.72** — ecuaciones = 7i1 − 2i2 = 8, −2i1 + 6i2 − 4i3 = 4, −4i2 + 5i3 − i4 = −10, −i3 + 5i4 = −4; i1 = 0.7727 A; i2 = −1.295 A; i3 = −3.33 A; i4 = −1.466 A

R por inspección: en la diagonal, la suma de resistencias del lazo; fuera, menos la compartida.

??? note "Desarrollo del problema 3.72"

    --8<-- "src/course/respuestas/cap03/desarrollo/problema_3_72.md"

??? example "Código del problema 3.72"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap03/problemas/problema_3_72.cir"
        ```

    === "Python"

        ```python title="problema_3_72.py"
        --8<-- "src/course/respuestas/cap03/problemas/problema_3_72.py"
        ```

    === "Octave"

        ```matlab title="problema_3_72.m"
        --8<-- "src/course/respuestas/cap03/problemas/problema_3_72.m"
        ```

</div>

<div class="problema" id="p3-73" markdown>

[![Figura 3.117 del libro](img/cap03/fig-3-117.png){ align=right width="160" loading="lazy" }](img/cap03/fig-3-117.png)

**3.73** — ecuaciones = 9i1 − 3i2 − 4i3 = 6, −3i1 + 8i2 = 4, −4i1 + 6i3 − i4 = 2, −i3 + 2i4 = −3; i1 = 1.584 A; i2 = 1.094 A; i3 = 1.243 A; i4 = −0.8787 A

R por inspección (i2 e i4 no comparten resistor: su borde común es un conductor).

??? note "Desarrollo del problema 3.73"

    --8<-- "src/course/respuestas/cap03/desarrollo/problema_3_73.md"

??? example "Código del problema 3.73"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap03/problemas/problema_3_73.cir"
        ```

    === "Python"

        ```python title="problema_3_73.py"
        --8<-- "src/course/respuestas/cap03/problemas/problema_3_73.py"
        ```

    === "Octave"

        ```matlab title="problema_3_73.m"
        --8<-- "src/course/respuestas/cap03/problemas/problema_3_73.m"
        ```

</div>

<div class="problema" id="p3-74" markdown>

[![Figura 3.118 del libro](img/cap03/fig-3-118.png){ align=right width="160" loading="lazy" }](img/cap03/fig-3-118.png)

**3.74** — lazo 1 = (R1 + R4 + R6)i1 − R4i2 − R6i3 = V1; lazo 2 = −R4i1 + (R2 + R4 + R5)i2 − R5i4 = −V2; lazo 3 = −R6i1 + (R6 + R7 + R8)i3 − R8i4 = V3; lazo 4 = −R5i2 − R8i3 + (R3 + R5 + R8)i4 = V2 − V4

R por inspección; cada fuente suma si la corriente horaria sale por su borne +.

??? note "Desarrollo del problema 3.74"

    --8<-- "src/course/respuestas/cap03/desarrollo/problema_3_74.md"

??? example "Código del problema 3.74"

    === "Python"

        ```python title="problema_3_74.py"
        --8<-- "src/course/respuestas/cap03/problemas/problema_3_74.py"
        ```

    === "Octave"

        ```matlab title="problema_3_74.m"
        --8<-- "src/course/respuestas/cap03/problemas/problema_3_74.m"
        ```

</div>

## Sección 3.8

<div class="problema" id="p3-75" markdown>

[![Figura 3.103 del libro](img/cap03/fig-3-103.png){ align=right width="160" loading="lazy" }](img/cap03/fig-3-103.png)

**3.75** — i1 = −3 A; i2 = 0 A; i3 = 3 A

Netlist de ngspice (análisis .op); las corrientes de lazo son las de los arcos de 30 Ω.

??? note "Desarrollo del problema 3.75"

    --8<-- "src/course/respuestas/cap03/desarrollo/problema_3_75.md"

??? example "Código del problema 3.75"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap03/problemas/problema_3_75.cir"
        ```

    === "Python"

        ```python title="problema_3_75.py"
        --8<-- "src/course/respuestas/cap03/problemas/problema_3_75.py"
        ```

    === "Octave"

        ```matlab title="problema_3_75.m"
        --8<-- "src/course/respuestas/cap03/problemas/problema_3_75.m"
        ```

</div>

<div class="problema" id="p3-76" markdown>

[![Figura 3.76 del libro](img/cap03/fig-3-76.png){ align=right width="160" loading="lazy" }](img/cap03/fig-3-76.png)

**3.76** — v1 = 0.8977 V; v2 = 0.375 V; v3 = 1.352 V

Netlist de ngspice; la fuente io = 4v2 es una G (fuente de corriente controlada por tensión).

??? note "Desarrollo del problema 3.76"

    --8<-- "src/course/respuestas/cap03/desarrollo/problema_3_76.md"

??? example "Código del problema 3.76"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap03/problemas/problema_3_76.cir"
        ```

    === "Python"

        ```python title="problema_3_76.py"
        --8<-- "src/course/respuestas/cap03/problemas/problema_3_76.py"
        ```

    === "Octave"

        ```matlab title="problema_3_76.m"
        --8<-- "src/course/respuestas/cap03/problemas/problema_3_76.m"
        ```

</div>

<div class="problema" id="p3-77" markdown>

[![Figura 3.119 del libro](img/cap03/fig-3-119.png){ align=right width="160" loading="lazy" }](img/cap03/fig-3-119.png)

**3.77** — V1 = 3.111 V; V2 = 1.444 V

Netlist de ngspice; 2ix = 2(V1/2) es una G de 1 S controlada por V1.

??? note "Desarrollo del problema 3.77"

    --8<-- "src/course/respuestas/cap03/desarrollo/problema_3_77.md"

??? example "Código del problema 3.77"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap03/problemas/problema_3_77.cir"
        ```

    === "Python"

        ```python title="problema_3_77.py"
        --8<-- "src/course/respuestas/cap03/problemas/problema_3_77.py"
        ```

    === "Octave"

        ```matlab title="problema_3_77.m"
        --8<-- "src/course/respuestas/cap03/problemas/problema_3_77.m"
        ```

</div>

<div class="problema" id="p3-78" markdown>

[![Figura 3.69 del libro](img/cap03/fig-3-69.png){ align=right width="160" loading="lazy" }](img/cap03/fig-3-69.png)

**3.78** — v1 = −3 V; v2 = 4.5 V; v3 = −15 V

Netlist de ngspice; 2i = 2(v3/4) es una E de ganancia 0.5 controlada por v3.

??? note "Desarrollo del problema 3.78"

    --8<-- "src/course/respuestas/cap03/desarrollo/problema_3_78.md"

??? example "Código del problema 3.78"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap03/problemas/problema_3_78.cir"
        ```

    === "Python"

        ```python title="problema_3_78.py"
        --8<-- "src/course/respuestas/cap03/problemas/problema_3_78.py"
        ```

    === "Octave"

        ```matlab title="problema_3_78.m"
        --8<-- "src/course/respuestas/cap03/problemas/problema_3_78.m"
        ```

</div>

<div class="problema" id="p3-79" markdown>

[![Figura 3.77 del libro](img/cap03/fig-3-77.png){ align=right width="160" loading="lazy" }](img/cap03/fig-3-77.png)

**3.79** — va = −5.278 V; vb = 10.28 V; vc = 0.6944 V; vd = −21.87 V

Netlist de ngspice (análisis .op).

??? note "Desarrollo del problema 3.79"

    --8<-- "src/course/respuestas/cap03/desarrollo/problema_3_79.md"

??? example "Código del problema 3.79"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap03/problemas/problema_3_79.cir"
        ```

    === "Python"

        ```python title="problema_3_79.py"
        --8<-- "src/course/respuestas/cap03/problemas/problema_3_79.py"
        ```

    === "Octave"

        ```matlab title="problema_3_79.m"
        --8<-- "src/course/respuestas/cap03/problemas/problema_3_79.m"
        ```

</div>

<div class="problema" id="p3-80" markdown>

[![Figura 3.120 del libro](img/cap03/fig-3-120.png){ align=right width="160" loading="lazy" }](img/cap03/fig-3-120.png)

**3.80** — v1 = 116 V; v2 = 36 V; v3 = 20 V; v4 = −5.333 V

Netlist de ngspice; 6Io = 6(−v4/2) es una E de ganancia −3 controlada por v4.

??? note "Desarrollo del problema 3.80"

    --8<-- "src/course/respuestas/cap03/desarrollo/problema_3_80.md"

??? example "Código del problema 3.80"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap03/problemas/problema_3_80.cir"
        ```

    === "Python"

        ```python title="problema_3_80.py"
        --8<-- "src/course/respuestas/cap03/problemas/problema_3_80.py"
        ```

    === "Octave"

        ```matlab title="problema_3_80.m"
        --8<-- "src/course/respuestas/cap03/problemas/problema_3_80.m"
        ```

</div>

<div class="problema" id="p3-81" markdown>

[![Figura 3.12 del libro](img/cap03/fig-3-12.png){ align=right width="160" loading="lazy" }](img/cap03/fig-3-12.png)

**3.81** — v1 = 26.67 V; v2 = 6.667 V; v3 = 173.3 V; v4 = −46.67 V

Netlist de ngspice; 3vx es una E de ganancia 3 controlada por v1 − v4.

??? note "Desarrollo del problema 3.81"

    --8<-- "src/course/respuestas/cap03/desarrollo/problema_3_81.md"

??? example "Código del problema 3.81"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap03/problemas/problema_3_81.cir"
        ```

    === "Python"

        ```python title="problema_3_81.py"
        --8<-- "src/course/respuestas/cap03/problemas/problema_3_81.py"
        ```

    === "Octave"

        ```matlab title="problema_3_81.m"
        --8<-- "src/course/respuestas/cap03/problemas/problema_3_81.m"
        ```

</div>

<div class="problema" id="p3-82" markdown>

[![Esquema del problema 3.82](img/cap03/esquema-problema-3-82.png){ align=right width="160" loading="lazy" }](img/cap03/esquema-problema-3-82.png)

**3.82** — red = R1 de 1 a 2, R2 de 2 a tierra, R3 de 3 a tierra, R4 de 3 a 4, R5 de 1 a 3; 100 V de 4 a tierra; 4 A que entra a 1; fuente de corriente de 1 a 3 controlada por la corriente del amperímetro de 0 V del nodo 5; fuente de tensión de 3 (+) a 2 (−) controlada por v1 − v3; v1 = $1.15\times 10^{4}$ V; v2 = 4646 V; v3 = 9789 V; v4 = 100 V

Se dibuja un nodo por número y un elemento por línea; las tensiones, por análisis nodal y ngspice. *Nota: El nodo 5 sólo toca la fuente de 0 V: su corriente es nula y la fuente controlada F1 no aporta.*

??? note "Desarrollo del problema 3.82"

    --8<-- "src/course/respuestas/cap03/desarrollo/problema_3_82.md"

??? example "Código del problema 3.82"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap03/problemas/problema_3_82.cir"
        ```

    === "Python"

        ```python title="problema_3_82.py"
        --8<-- "src/course/respuestas/cap03/problemas/problema_3_82.py"
        ```

    === "Octave"

        ```matlab title="problema_3_82.m"
        --8<-- "src/course/respuestas/cap03/problemas/problema_3_82.m"
        ```

</div>

<div class="problema" id="p3-83" markdown>

[![Esquema del problema 3.83](img/cap03/esquema-problema-3-83.png){ align=right width="160" loading="lazy" }](img/cap03/esquema-problema-3-83.png)

**3.83** — red = fuente de 20 V en el nodo 1; 20 Ω de 1 a 2; del nodo 2 a tierra: 50 Ω, la serie 70 Ω–30 Ω (por el nodo 3) y la fuente de 2 A; v2 = −12.5 V

LCK en el nodo 2 con la serie 70 + 30 Ω; ngspice lo confirma.

??? note "Desarrollo del problema 3.83"

    --8<-- "src/course/respuestas/cap03/desarrollo/problema_3_83.md"

??? example "Código del problema 3.83"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap03/problemas/problema_3_83.cir"
        ```

    === "Python"

        ```python title="problema_3_83.py"
        --8<-- "src/course/respuestas/cap03/problemas/problema_3_83.py"
        ```

    === "Octave"

        ```matlab title="problema_3_83.m"
        --8<-- "src/course/respuestas/cap03/problemas/problema_3_83.m"
        ```

</div>

## Sección 3.9

<div class="problema" id="p3-84" markdown>

[![Figura 3.121 del libro](img/cap03/fig-3-121.png){ align=right width="160" loading="lazy" }](img/cap03/fig-3-121.png)

**3.84** — vo = 0.5 V; Io = 0.5 μA

Salida: vo = 50Io·20k = 10⁶ Io; entrada: Io = (vo/100 − 3 mV)/4k; se despeja Io.

??? note "Desarrollo del problema 3.84"

    --8<-- "src/course/respuestas/cap03/desarrollo/problema_3_84.md"

??? example "Código del problema 3.84"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap03/problemas/problema_3_84.cir"
        ```

    === "Python"

        ```python title="problema_3_84.py"
        --8<-- "src/course/respuestas/cap03/problemas/problema_3_84.py"
        ```

    === "Octave"

        ```matlab title="problema_3_84.m"
        --8<-- "src/course/respuestas/cap03/problemas/problema_3_84.m"
        ```

</div>

<div class="problema" id="p3-85" markdown>

[![Esquema del problema 3.85](img/cap03/esquema-problema-3-85.png){ align=right width="160" loading="lazy" }](img/cap03/esquema-problema-3-85.png)

**3.85** — RL = 9 Ω

p = V²RL/(9 + RL)² es máxima cuando dp/dRL = 0, es decir RL = 9 Ω. *Nota: La condición RL = Rth (máxima transferencia de potencia) se demuestra en el capítulo 4.*

??? note "Desarrollo del problema 3.85"

    --8<-- "src/course/respuestas/cap03/desarrollo/problema_3_85.md"

??? example "Código del problema 3.85"

    === "Python"

        ```python title="problema_3_85.py"
        --8<-- "src/course/respuestas/cap03/problemas/problema_3_85.py"
        ```

    === "Octave"

        ```matlab title="problema_3_85.m"
        --8<-- "src/course/respuestas/cap03/problemas/problema_3_85.m"
        ```

</div>

<div class="problema" id="p3-86" markdown>

[![Figura 3.122 del libro](img/cap03/fig-3-122.png){ align=right width="160" loading="lazy" }](img/cap03/fig-3-122.png)

**3.86** — vo = −74.72 mV

LTK de entrada: 30 mV = 1k I + 2k·401 I; vo = −400 I·5k.

??? note "Desarrollo del problema 3.86"

    --8<-- "src/course/respuestas/cap03/desarrollo/problema_3_86.md"

??? example "Código del problema 3.86"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap03/problemas/problema_3_86.cir"
        ```

    === "Python"

        ```python title="problema_3_86.py"
        --8<-- "src/course/respuestas/cap03/problemas/problema_3_86.py"
        ```

    === "Octave"

        ```matlab title="problema_3_86.m"
        --8<-- "src/course/respuestas/cap03/problemas/problema_3_86.m"
        ```

</div>

<div class="problema" id="p3-87" markdown>

[![Figura 3.123 del libro](img/cap03/fig-3-123.png){ align=right width="160" loading="lazy" }](img/cap03/fig-3-123.png)

**3.87** — vo/vs = −8

Dos divisores: v1 = vs·500/2500; vo = −60v1·400/600.

??? note "Desarrollo del problema 3.87"

    --8<-- "src/course/respuestas/cap03/desarrollo/problema_3_87.md"

??? example "Código del problema 3.87"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap03/problemas/problema_3_87.cir"
        ```

    === "Python"

        ```python title="problema_3_87.py"
        --8<-- "src/course/respuestas/cap03/problemas/problema_3_87.py"
        ```

    === "Octave"

        ```matlab title="problema_3_87.m"
        --8<-- "src/course/respuestas/cap03/problemas/problema_3_87.m"
        ```

</div>

<div class="problema" id="p3-88" markdown>

[![Figura 3.124 del libro](img/cap03/fig-3-124.png){ align=right width="160" loading="lazy" }](img/cap03/fig-3-124.png)

**3.88** — vo/vs = −80

LCK en A y en la salida, con Io = (vA − vo/1000)/2k y vo = −40Io·10k.

??? note "Desarrollo del problema 3.88"

    --8<-- "src/course/respuestas/cap03/desarrollo/problema_3_88.md"

??? example "Código del problema 3.88"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap03/problemas/problema_3_88.cir"
        ```

    === "Python"

        ```python title="problema_3_88.py"
        --8<-- "src/course/respuestas/cap03/problemas/problema_3_88.py"
        ```

    === "Octave"

        ```matlab title="problema_3_88.m"
        --8<-- "src/course/respuestas/cap03/problemas/problema_3_88.m"
        ```

</div>

<div class="problema" id="p3-89" markdown>

[![Figura 3.125 del libro](img/cap03/fig-3-125.png){ align=right width="160" loading="lazy" }](img/cap03/fig-3-125.png)

**3.89** — IB = 30 μA; VCE = 12 V

LTK base–emisor: IB = (3 + 0.7 − VBE)/100k; LTK colector–emisor: VCE = 15 − 1k·βIB.

??? note "Desarrollo del problema 3.89"

    --8<-- "src/course/respuestas/cap03/desarrollo/problema_3_89.md"

??? example "Código del problema 3.89"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap03/problemas/problema_3_89.cir"
        ```

    === "Python"

        ```python title="problema_3_89.py"
        --8<-- "src/course/respuestas/cap03/problemas/problema_3_89.py"
        ```

    === "Octave"

        ```matlab title="problema_3_89.m"
        --8<-- "src/course/respuestas/cap03/problemas/problema_3_89.m"
        ```

</div>

<div class="problema" id="p3-90" markdown>

[![Figura 3.126 del libro](img/cap03/fig-3-126.png){ align=right width="160" loading="lazy" }](img/cap03/fig-3-126.png)

**3.90** — vs = 5.23 V

IE = vo/500, IB = IE/(1 + β); LTK de entrada.

??? note "Desarrollo del problema 3.90"

    --8<-- "src/course/respuestas/cap03/desarrollo/problema_3_90.md"

??? example "Código del problema 3.90"

    === "Python"

        ```python title="problema_3_90.py"
        --8<-- "src/course/respuestas/cap03/problemas/problema_3_90.py"
        ```

    === "Octave"

        ```matlab title="problema_3_90.m"
        --8<-- "src/course/respuestas/cap03/problemas/problema_3_90.m"
        ```

</div>

<div class="problema" id="p3-91" markdown>

[![Figura 3.127 del libro](img/cap03/fig-3-127.png){ align=right width="160" loading="lazy" }](img/cap03/fig-3-127.png)

**3.91** — IB = 0.6105 μA; VCE = 8.34 V; vo = 0.04908 V

Thevenin de la base (0.75 V, 1.5 kΩ); LTK de entrada con IE = 201 IB; LTK colector–emisor. *Nota: La pila de 3 V no tiene polaridad marcada: se toma su borne + arriba, como la de 9 V.*

??? note "Desarrollo del problema 3.91"

    --8<-- "src/course/respuestas/cap03/desarrollo/problema_3_91.md"

??? example "Código del problema 3.91"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap03/problemas/problema_3_91.cir"
        ```

    === "Python"

        ```python title="problema_3_91.py"
        --8<-- "src/course/respuestas/cap03/problemas/problema_3_91.py"
        ```

    === "Octave"

        ```matlab title="problema_3_91.m"
        --8<-- "src/course/respuestas/cap03/problemas/problema_3_91.m"
        ```

</div>

<div class="problema" id="p3-92" markdown>

[![Figura 3.128 del libro](img/cap03/fig-3-128.png){ align=right width="160" loading="lazy" }](img/cap03/fig-3-128.png)

**3.92** — IB = 12.3 μA; VC = 5.791 V

LTK 12 V → 5 kΩ → 10 kΩ → base–emisor → 4 kΩ, con 101 IB en el 5 kΩ y en el 4 kΩ.

??? note "Desarrollo del problema 3.92"

    --8<-- "src/course/respuestas/cap03/desarrollo/problema_3_92.md"

??? example "Código del problema 3.92"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap03/problemas/problema_3_92.cir"
        ```

    === "Python"

        ```python title="problema_3_92.py"
        --8<-- "src/course/respuestas/cap03/problemas/problema_3_92.py"
        ```

    === "Octave"

        ```matlab title="problema_3_92.m"
        --8<-- "src/course/respuestas/cap03/problemas/problema_3_92.m"
        ```

</div>

## Mayor extensión

<div class="problema" id="p3-93" markdown>

[![Figura 3.34 del libro](img/cap03/fig-3-34.png){ align=right width="160" loading="lazy" }](img/cap03/fig-3-34.png)

**3.93** — i1 = 1.333 A; i2 = 1.333 A; i3 = 2.667 A

Nodos A y B: (vA − 24)/4 + vA/2 + (vA + 2vB)/2 + (vA − vB) = 0 y (vB − vA) + vB/8 + vB/4 − (vA + 2vB)/2 = 0. *Nota: Se toma el ejercicio 3.11 como el ejemplo 3.11, que el libro resuelve con PSpice; el problema 3.11 ya se resolvió a mano más arriba.*

??? note "Desarrollo del problema 3.93"

    --8<-- "src/course/respuestas/cap03/desarrollo/problema_3_93.md"

??? example "Código del problema 3.93"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap03/problemas/problema_3_93.cir"
        ```

    === "Python"

        ```python title="problema_3_93.py"
        --8<-- "src/course/respuestas/cap03/problemas/problema_3_93.py"
        ```

    === "Octave"

        ```matlab title="problema_3_93.m"
        --8<-- "src/course/respuestas/cap03/problemas/problema_3_93.m"
        ```

</div>
