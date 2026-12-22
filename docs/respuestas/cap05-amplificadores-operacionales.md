# Respuestas del capítulo 5: Amplificadores operacionales

Respuestas de todos los problemas de fin de capítulo, calculadas con las soluciones de
`src/course/respuestas/cap05/soluciones_cap05.py` y verificadas por sus pruebas.
No provienen del apéndice de respuestas del libro.
Las magnitudes van en unidades del SI.
La caja «Código del problema» de cada problema trae su planteo en ngspice (si tiene un circuito), Python
y Octave: tres programas sueltos, que se pueden copiar y correr por separado, y que las pruebas comparan
con estas respuestas.
Los problemas desarrollados tienen además la caja «Desarrollo del problema», con el planteo, las
ecuaciones, la solución y su verificación.

## Sección 5.2

<div class="problema" id="p5-1" markdown>

[![Figura 5.43 del libro](img/cap05/fig-5-43.png){ align=right width="160" loading="lazy" }](img/cap05/fig-5-43.png)

**5.1** — a) Ri = 1.5 MΩ; b) Ro = 60 Ω; c) A = 98.06 dB

Ri y Ro se leen del modelo; la ganancia en decibeles es 20·log10(A).

??? note "Desarrollo del problema 5.1"

    --8<-- "src/course/respuestas/cap05/desarrollo/problema_5_1.md"

??? example "Código del problema 5.1"

    === "Python"

        ```python title="problema_5_1.py"
        --8<-- "src/course/respuestas/cap05/problemas/problema_5_1.py"
        ```

    === "Octave"

        ```matlab title="problema_5_1.m"
        --8<-- "src/course/respuestas/cap05/problemas/problema_5_1.m"
        ```

</div>

<div class="problema" id="p5-2" markdown>

**5.2** — vo = 1 V

vo = A(v2 − v1), con v2 la entrada no inversora.

??? note "Desarrollo del problema 5.2"

    --8<-- "src/course/respuestas/cap05/desarrollo/problema_5_2.md"

??? example "Código del problema 5.2"

    === "Python"

        ```python title="problema_5_2.py"
        --8<-- "src/course/respuestas/cap05/problemas/problema_5_2.py"
        ```

    === "Octave"

        ```matlab title="problema_5_2.m"
        --8<-- "src/course/respuestas/cap05/problemas/problema_5_2.m"
        ```

</div>

<div class="problema" id="p5-3" markdown>

**5.3** — vo = 10 V

vo = A(v2 − v1) = 2×10⁵ · 50 µV. *Nota: Se supone que la alimentación permite 10 V a la salida (el problema no da los rieles).*

??? note "Desarrollo del problema 5.3"

    --8<-- "src/course/respuestas/cap05/desarrollo/problema_5_3.md"

??? example "Código del problema 5.3"

    === "Python"

        ```python title="problema_5_3.py"
        --8<-- "src/course/respuestas/cap05/problemas/problema_5_3.py"
        ```

    === "Octave"

        ```matlab title="problema_5_3.m"
        --8<-- "src/course/respuestas/cap05/problemas/problema_5_3.m"
        ```

</div>

<div class="problema" id="p5-4" markdown>

**5.4** — v1 = 1.002 mV

De vo = A(v2 − v1): v1 = v2 − vo/A.

??? note "Desarrollo del problema 5.4"

    --8<-- "src/course/respuestas/cap05/desarrollo/problema_5_4.md"

??? example "Código del problema 5.4"

    === "Python"

        ```python title="problema_5_4.py"
        --8<-- "src/course/respuestas/cap05/problemas/problema_5_4.py"
        ```

    === "Octave"

        ```matlab title="problema_5_4.m"
        --8<-- "src/course/respuestas/cap05/problemas/problema_5_4.m"
        ```

</div>

<div class="problema" id="p5-5" markdown>

[![Figura 5.44 del libro](img/cap05/fig-5-44.png){ align=right width="160" loading="lazy" }](img/cap05/fig-5-44.png)

**5.5** — vo/vi = 1; desvío del ideal = −10 ppm

Modelo con Ri, Ro y A·vd; LCK en la salida (con vi = 1 V): vo/vi = (A + Ro/Ri)/(1 + A + Ro/Ri).

??? note "Desarrollo del problema 5.5"

    --8<-- "src/course/respuestas/cap05/desarrollo/problema_5_5.md"

??? example "Código del problema 5.5"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap05/problemas/problema_5_5.cir"
        ```

    === "Python"

        ```python title="problema_5_5.py"
        --8<-- "src/course/respuestas/cap05/problemas/problema_5_5.py"
        ```

    === "Octave"

        ```matlab title="problema_5_5.m"
        --8<-- "src/course/respuestas/cap05/problemas/problema_5_5.m"
        ```

</div>

<div class="problema" id="p5-6" markdown>

[![Figura 5.45 del libro](img/cap05/fig-5-45.png){ align=right width="160" loading="lazy" }](img/cap05/fig-5-45.png)

**5.6** — vo = −1 mV; desvío del ideal = −5 ppm

Modelo del 741: LCK en la entrada inversora y en la salida, con vn = vo + 1 mV. *Nota: Con el modelo ideal resulta vo = −1 mV; A, Ri y Ro lo corrigen en la sexta cifra.*

??? note "Desarrollo del problema 5.6"

    --8<-- "src/course/respuestas/cap05/desarrollo/problema_5_6.md"

??? example "Código del problema 5.6"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap05/problemas/problema_5_6.cir"
        ```

    === "Python"

        ```python title="problema_5_6.py"
        --8<-- "src/course/respuestas/cap05/problemas/problema_5_6.py"
        ```

    === "Octave"

        ```matlab title="problema_5_6.m"
        --8<-- "src/course/respuestas/cap05/problemas/problema_5_6.m"
        ```

</div>

<div class="problema" id="p5-7" markdown>

[![Figura 5.46 del libro](img/cap05/fig-5-46.png){ align=right width="160" loading="lazy" }](img/cap05/fig-5-46.png)

**5.7** — vd = 0.1001 µV; vd = v2 − v1 = −0.1001 µV; vo = −9.999 mV

Modelo con Ri, Ro y A·vd: LCK en la entrada inversora y en la salida. *Nota: vd se da con la polaridad de la figura (+ en la entrada inversora), opuesta a la del modelo; con la definición del capítulo, vd = v2 − v1 (no inversora menos inversora), tiene el signo opuesto.*

??? note "Desarrollo del problema 5.7"

    --8<-- "src/course/respuestas/cap05/desarrollo/problema_5_7.md"

??? example "Código del problema 5.7"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap05/problemas/problema_5_7.cir"
        ```

    === "Python"

        ```python title="problema_5_7.py"
        --8<-- "src/course/respuestas/cap05/problemas/problema_5_7.py"
        ```

    === "Octave"

        ```matlab title="problema_5_7.m"
        --8<-- "src/course/respuestas/cap05/problemas/problema_5_7.m"
        ```

</div>

## Sección 5.3

<div class="problema" id="p5-8" markdown>

[![Figura 5.47 del libro](img/cap05/fig-5-47.png){ align=right width="160" loading="lazy" }](img/cap05/fig-5-47.png)

**5.8** — a) vo = −2 V; b) vo = −1 V

a) vn = 0 y la corriente pasa toda por 2 kΩ; b) vn = 1 V y por 10 kΩ no circula corriente.

??? note "Desarrollo del problema 5.8"

    --8<-- "src/course/respuestas/cap05/desarrollo/problema_5_8.md"

??? example "Código del problema 5.8"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap05/problemas/problema_5_8.cir"
        ```

    === "Python"

        ```python title="problema_5_8.py"
        --8<-- "src/course/respuestas/cap05/problemas/problema_5_8.py"
        ```

    === "Octave"

        ```matlab title="problema_5_8.m"
        --8<-- "src/course/respuestas/cap05/problemas/problema_5_8.m"
        ```

</div>

<div class="problema" id="p5-9" markdown>

[![Figura 5.48 del libro](img/cap05/fig-5-48.png){ align=right width="160" loading="lazy" }](img/cap05/fig-5-48.png)

**5.9** — a) vo = 2 V; b) vo = 2 V

vn = vp; a) LCK en la entrada inversora; b) LTK en la fuente de 1 V.

??? note "Desarrollo del problema 5.9"

    --8<-- "src/course/respuestas/cap05/desarrollo/problema_5_9.md"

??? example "Código del problema 5.9"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap05/problemas/problema_5_9.cir"
        ```

    === "Python"

        ```python title="problema_5_9.py"
        --8<-- "src/course/respuestas/cap05/problemas/problema_5_9.py"
        ```

    === "Octave"

        ```matlab title="problema_5_9.m"
        --8<-- "src/course/respuestas/cap05/problemas/problema_5_9.m"
        ```

</div>

<div class="problema" id="p5-10" markdown>

[![Figura 5.49 del libro](img/cap05/fig-5-49.png){ align=right width="160" loading="lazy" }](img/cap05/fig-5-49.png)

**5.10** — vo/vs = 2

No inversor: por 20 kΩ no circula corriente; vo/vs = 1 + 10k/10k.

??? note "Desarrollo del problema 5.10"

    --8<-- "src/course/respuestas/cap05/desarrollo/problema_5_10.md"

??? example "Código del problema 5.10"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap05/problemas/problema_5_10.cir"
        ```

    === "Python"

        ```python title="problema_5_10.py"
        --8<-- "src/course/respuestas/cap05/problemas/problema_5_10.py"
        ```

    === "Octave"

        ```matlab title="problema_5_10.m"
        --8<-- "src/course/respuestas/cap05/problemas/problema_5_10.m"
        ```

</div>

<div class="problema" id="p5-11" markdown>

[![Figura 5.50 del libro](img/cap05/fig-5-50.png){ align=right width="160" loading="lazy" }](img/cap05/fig-5-50.png)

**5.11** — vo = −2 V; io = −1 mA

vp = 2 V por divisor; LCK en n; io = vo/4k + (vo − vn)/8k.

??? note "Desarrollo del problema 5.11"

    --8<-- "src/course/respuestas/cap05/desarrollo/problema_5_11.md"

??? example "Código del problema 5.11"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap05/problemas/problema_5_11.cir"
        ```

    === "Python"

        ```python title="problema_5_11.py"
        --8<-- "src/course/respuestas/cap05/problemas/problema_5_11.py"
        ```

    === "Octave"

        ```matlab title="problema_5_11.m"
        --8<-- "src/course/respuestas/cap05/problemas/problema_5_11.m"
        ```

</div>

<div class="problema" id="p5-12" markdown>

[![Figura 5.51 del libro](img/cap05/fig-5-51.png){ align=right width="160" loading="lazy" }](img/cap05/fig-5-51.png)

**5.12** — vo/vs = −5

Inversor (por 10 kΩ no circula corriente, vp = 0): −25k/5k.

??? note "Desarrollo del problema 5.12"

    --8<-- "src/course/respuestas/cap05/desarrollo/problema_5_12.md"

??? example "Código del problema 5.12"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap05/problemas/problema_5_12.cir"
        ```

    === "Python"

        ```python title="problema_5_12.py"
        --8<-- "src/course/respuestas/cap05/problemas/problema_5_12.py"
        ```

    === "Octave"

        ```matlab title="problema_5_12.m"
        --8<-- "src/course/respuestas/cap05/problemas/problema_5_12.m"
        ```

</div>

<div class="problema" id="p5-13" markdown>

[![Figura 5.52 del libro](img/cap05/fig-5-52.png){ align=right width="160" loading="lazy" }](img/cap05/fig-5-52.png)

**5.13** — vo = 2.7 V; io = 0.288 mA

vp = 0.9 V; no inversor de ganancia 3; io = vo/10k + (vo − vn)/100k.

??? note "Desarrollo del problema 5.13"

    --8<-- "src/course/respuestas/cap05/desarrollo/problema_5_13.md"

??? example "Código del problema 5.13"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap05/problemas/problema_5_13.cir"
        ```

    === "Python"

        ```python title="problema_5_13.py"
        --8<-- "src/course/respuestas/cap05/problemas/problema_5_13.py"
        ```

    === "Octave"

        ```matlab title="problema_5_13.m"
        --8<-- "src/course/respuestas/cap05/problemas/problema_5_13.m"
        ```

</div>

<div class="problema" id="p5-14" markdown>

[![Figura 5.53 del libro](img/cap05/fig-5-53.png){ align=right width="160" loading="lazy" }](img/cap05/fig-5-53.png)

**5.14** — vo = −2.5 V

vn = 0; LCK en A y en n: vA = 5 V y vo = −vA/2. *Nota: El cable de la fuente cruza el del 5 kΩ sin el puente que la figura 5.71 usa para los cruces sin unión: se toma como un nodo.*

??? note "Desarrollo del problema 5.14"

    --8<-- "src/course/respuestas/cap05/desarrollo/problema_5_14.md"

??? example "Código del problema 5.14"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap05/problemas/problema_5_14.cir"
        ```

    === "Python"

        ```python title="problema_5_14.py"
        --8<-- "src/course/respuestas/cap05/problemas/problema_5_14.py"
        ```

    === "Octave"

        ```matlab title="problema_5_14.m"
        --8<-- "src/course/respuestas/cap05/problemas/problema_5_14.m"
        ```

</div>

## Sección 5.4

<div class="problema" id="p5-15" markdown>

[![Figura 5.54 del libro](img/cap05/fig-5-54.png){ align=right width="160" loading="lazy" }](img/cap05/fig-5-54.png)

**5.15** — a) vo/is = $-\left(R_1+R_3+\dfrac{R_1R_3}{R_2}\right)$; b) vo/is = −92 kΩ

vn = 0: is pasa por R1, vT = −is·R1; LCK en T da la corriente de R3.

??? note "Desarrollo del problema 5.15"

    --8<-- "src/course/respuestas/cap05/desarrollo/problema_5_15.md"

??? example "Código del problema 5.15"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap05/problemas/problema_5_15.cir"
        ```

    === "Python"

        ```python title="problema_5_15.py"
        --8<-- "src/course/respuestas/cap05/problemas/problema_5_15.py"
        ```

    === "Octave"

        ```matlab title="problema_5_15.m"
        --8<-- "src/course/respuestas/cap05/problemas/problema_5_15.m"
        ```

</div>

<div class="problema" id="p5-16" markdown>

[![Figura 5.55 del libro](img/cap05/fig-5-55.png){ align=right width="160" loading="lazy" }](img/cap05/fig-5-55.png)

**5.16** — ix = −14.29 µA; iy = 85.71 µA

vp = 0.8vo = vn; LCK en n da vo = 1/1.4 V; iy suma las corrientes de 10 kΩ y de 2 kΩ + 8 kΩ.

??? note "Desarrollo del problema 5.16"

    --8<-- "src/course/respuestas/cap05/desarrollo/problema_5_16.md"

??? example "Código del problema 5.16"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap05/problemas/problema_5_16.cir"
        ```

    === "Python"

        ```python title="problema_5_16.py"
        --8<-- "src/course/respuestas/cap05/problemas/problema_5_16.py"
        ```

    === "Octave"

        ```matlab title="problema_5_16.m"
        --8<-- "src/course/respuestas/cap05/problemas/problema_5_16.m"
        ```

</div>

<div class="problema" id="p5-17" markdown>

[![Figura 5.56 del libro](img/cap05/fig-5-56.png){ align=right width="160" loading="lazy" }](img/cap05/fig-5-56.png)

**5.17** — a) vo/vi = −2.4; b) vo/vi = −16; c) vo/vi = −400

Inversor: vo/vi = −Rf/5k; la carga de 10 kΩ no influye.

??? note "Desarrollo del problema 5.17"

    --8<-- "src/course/respuestas/cap05/desarrollo/problema_5_17.md"

??? example "Código del problema 5.17"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap05/problemas/problema_5_17.cir"
        ```

    === "Python"

        ```python title="problema_5_17.py"
        --8<-- "src/course/respuestas/cap05/problemas/problema_5_17.py"
        ```

    === "Octave"

        ```matlab title="problema_5_17.m"
        --8<-- "src/course/respuestas/cap05/problemas/problema_5_17.m"
        ```

</div>

<div class="problema" id="p5-18" markdown>

[![Figura 5.57 del libro](img/cap05/fig-5-57.png){ align=right width="160" loading="lazy" }](img/cap05/fig-5-57.png)

**5.18** — VTh = −10 mV; RTh = 12 kΩ; p = 1.953 nW

La salida ideal es una fuente de −10 mV (el 8 kΩ no influye): VTh = vo, RTh = 12 kΩ.

??? note "Desarrollo del problema 5.18"

    --8<-- "src/course/respuestas/cap05/desarrollo/problema_5_18.md"

??? example "Código del problema 5.18"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap05/problemas/problema_5_18.cir"
        ```

    === "Python"

        ```python title="problema_5_18.py"
        --8<-- "src/course/respuestas/cap05/problemas/problema_5_18.py"
        ```

    === "Octave"

        ```matlab title="problema_5_18.m"
        --8<-- "src/course/respuestas/cap05/problemas/problema_5_18.m"
        ```

</div>

<div class="problema" id="p5-19" markdown>

[![Figura 5.58 del libro](img/cap05/fig-5-58.png){ align=right width="160" loading="lazy" }](img/cap05/fig-5-58.png)

**5.19** — io = −0.375 mA

vn = 0: LCK en el nodo del divisor (vA = 0.5 V), vo = −10k·vA/4k; io = vo/5k + vo/10k.

??? note "Desarrollo del problema 5.19"

    --8<-- "src/course/respuestas/cap05/desarrollo/problema_5_19.md"

??? example "Código del problema 5.19"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap05/problemas/problema_5_19.cir"
        ```

    === "Python"

        ```python title="problema_5_19.py"
        --8<-- "src/course/respuestas/cap05/problemas/problema_5_19.py"
        ```

    === "Octave"

        ```matlab title="problema_5_19.m"
        --8<-- "src/course/respuestas/cap05/problemas/problema_5_19.m"
        ```

</div>

<div class="problema" id="p5-20" markdown>

[![Figura 5.59 del libro](img/cap05/fig-5-59.png){ align=right width="160" loading="lazy" }](img/cap05/fig-5-59.png)

**5.20** — vo = −1.636 V

vn = 0; LCK en n (vo = −vA/2) y en A: 5.5vA = 18.

??? note "Desarrollo del problema 5.20"

    --8<-- "src/course/respuestas/cap05/desarrollo/problema_5_20.md"

??? example "Código del problema 5.20"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap05/problemas/problema_5_20.cir"
        ```

    === "Python"

        ```python title="problema_5_20.py"
        --8<-- "src/course/respuestas/cap05/problemas/problema_5_20.py"
        ```

    === "Octave"

        ```matlab title="problema_5_20.m"
        --8<-- "src/course/respuestas/cap05/problemas/problema_5_20.m"
        ```

</div>

<div class="problema" id="p5-21" markdown>

[![Figura 5.60 del libro](img/cap05/fig-5-60.png){ align=right width="160" loading="lazy" }](img/cap05/fig-5-60.png)

**5.21** — vo = −4 V

vn = 1 V; LCK en n: (3 − 1)/4k = (1 − vo)/10k.

??? note "Desarrollo del problema 5.21"

    --8<-- "src/course/respuestas/cap05/desarrollo/problema_5_21.md"

??? example "Código del problema 5.21"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap05/problemas/problema_5_21.cir"
        ```

    === "Python"

        ```python title="problema_5_21.py"
        --8<-- "src/course/respuestas/cap05/problemas/problema_5_21.py"
        ```

    === "Octave"

        ```matlab title="problema_5_21.m"
        --8<-- "src/course/respuestas/cap05/problemas/problema_5_21.m"
        ```

</div>

<div class="problema" id="p5-22" markdown>

[![Esquema del problema 5.22](img/cap05/esquema-problema-5-22.png){ align=right width="160" loading="lazy" }](img/cap05/esquema-problema-5-22.png)

**5.22** — R1 = 10 kΩ; Rf = 150 kΩ; vo/vs = −15

Inversor: −Rf/R1 = −15; se elige R1 = 10 kΩ y Rf = 150 kΩ. *Nota: Cualquier par con Rf = 15R1 sirve.*

??? note "Desarrollo del problema 5.22"

    --8<-- "src/course/respuestas/cap05/desarrollo/problema_5_22.md"

??? example "Código del problema 5.22"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap05/problemas/problema_5_22.cir"
        ```

    === "Python"

        ```python title="problema_5_22.py"
        --8<-- "src/course/respuestas/cap05/problemas/problema_5_22.py"
        ```

    === "Octave"

        ```matlab title="problema_5_22.m"
        --8<-- "src/course/respuestas/cap05/problemas/problema_5_22.m"
        ```

</div>

<div class="problema" id="p5-23" markdown>

[![Figura 5.61 del libro](img/cap05/fig-5-61.png){ align=right width="160" loading="lazy" }](img/cap05/fig-5-61.png)

**5.23** — vo/vs = $-\dfrac{R_f}{R_1}$

vn = vp = 0: R2 queda con 0 V en sus bornes y no influye; la corriente de R1 pasa por Rf.

??? note "Desarrollo del problema 5.23"

    --8<-- "src/course/respuestas/cap05/desarrollo/problema_5_23.md"

??? example "Código del problema 5.23"

    === "Python"

        ```python title="problema_5_23.py"
        --8<-- "src/course/respuestas/cap05/problemas/problema_5_23.py"
        ```

    === "Octave"

        ```matlab title="problema_5_23.m"
        --8<-- "src/course/respuestas/cap05/problemas/problema_5_23.m"
        ```

</div>

<div class="problema" id="p5-24" markdown>

[![Figura 5.62 del libro](img/cap05/fig-5-62.png){ align=right width="160" loading="lazy" }](img/cap05/fig-5-62.png)

**5.24** — k = $\dfrac{R_3}{R_3+R_4}\left(1+\dfrac{R_f}{R_1}+\dfrac{R_f}{R_2}\right)-\dfrac{R_f}{R_2}$

vp = vs·R3/(R3 + R4) por divisor (no entra corriente); LCK en el vértice superior con vn = vp.

??? note "Desarrollo del problema 5.24"

    --8<-- "src/course/respuestas/cap05/desarrollo/problema_5_24.md"

??? example "Código del problema 5.24"

    === "Python"

        ```python title="problema_5_24.py"
        --8<-- "src/course/respuestas/cap05/problemas/problema_5_24.py"
        ```

    === "Octave"

        ```matlab title="problema_5_24.m"
        --8<-- "src/course/respuestas/cap05/problemas/problema_5_24.m"
        ```

</div>

## Sección 5.5

<div class="problema" id="p5-25" markdown>

[![Figura 5.63 del libro](img/cap05/fig-5-63.png){ align=right width="160" loading="lazy" }](img/cap05/fig-5-63.png)

**5.25** — vo = 1.25 V

El seguidor fija 2 V en su salida; divisor 20/(12 + 20).

??? note "Desarrollo del problema 5.25"

    --8<-- "src/course/respuestas/cap05/desarrollo/problema_5_25.md"

??? example "Código del problema 5.25"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap05/problemas/problema_5_25.cir"
        ```

    === "Python"

        ```python title="problema_5_25.py"
        --8<-- "src/course/respuestas/cap05/problemas/problema_5_25.py"
        ```

    === "Octave"

        ```matlab title="problema_5_25.m"
        --8<-- "src/course/respuestas/cap05/problemas/problema_5_25.m"
        ```

</div>

<div class="problema" id="p5-26" markdown>

[![Figura 5.64 del libro](img/cap05/fig-5-64.png){ align=right width="160" loading="lazy" }](img/cap05/fig-5-64.png)

**5.26** — io = 0.1 mA

No inversor: vo = 0.4(1 + 2/8) = 0.5 V; io = vo/5k.

??? note "Desarrollo del problema 5.26"

    --8<-- "src/course/respuestas/cap05/desarrollo/problema_5_26.md"

??? example "Código del problema 5.26"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap05/problemas/problema_5_26.cir"
        ```

    === "Python"

        ```python title="problema_5_26.py"
        --8<-- "src/course/respuestas/cap05/problemas/problema_5_26.py"
        ```

    === "Octave"

        ```matlab title="problema_5_26.m"
        --8<-- "src/course/respuestas/cap05/problemas/problema_5_26.m"
        ```

</div>

<div class="problema" id="p5-27" markdown>

[![Figura 5.65 del libro](img/cap05/fig-5-65.png){ align=right width="160" loading="lazy" }](img/cap05/fig-5-65.png)

**5.27** — vo = 1.8 V

Divisor a la entrada (v1 = 3 V), seguidor (v2 = v1) y divisor 12/(8 + 12).

??? note "Desarrollo del problema 5.27"

    --8<-- "src/course/respuestas/cap05/desarrollo/problema_5_27.md"

??? example "Código del problema 5.27"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap05/problemas/problema_5_27.cir"
        ```

    === "Python"

        ```python title="problema_5_27.py"
        --8<-- "src/course/respuestas/cap05/problemas/problema_5_27.py"
        ```

    === "Octave"

        ```matlab title="problema_5_27.m"
        --8<-- "src/course/respuestas/cap05/problemas/problema_5_27.m"
        ```

</div>

<div class="problema" id="p5-28" markdown>

[![Figura 5.66 del libro](img/cap05/fig-5-66.png){ align=right width="160" loading="lazy" }](img/cap05/fig-5-66.png)

**5.28** — io = 0.12 mA

vo = 0.4(1 + 50/10) = 2.4 V; io = vo/20k.

??? note "Desarrollo del problema 5.28"

    --8<-- "src/course/respuestas/cap05/desarrollo/problema_5_28.md"

??? example "Código del problema 5.28"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap05/problemas/problema_5_28.cir"
        ```

    === "Python"

        ```python title="problema_5_28.py"
        --8<-- "src/course/respuestas/cap05/problemas/problema_5_28.py"
        ```

    === "Octave"

        ```matlab title="problema_5_28.m"
        --8<-- "src/course/respuestas/cap05/problemas/problema_5_28.m"
        ```

</div>

<div class="problema" id="p5-29" markdown>

[![Figura 5.67 del libro](img/cap05/fig-5-67.png){ align=right width="160" loading="lazy" }](img/cap05/fig-5-67.png)

**5.29** — vo/vi = $\dfrac{R_2}{R_1}$

vp = vi·R2/(R1 + R2) y vo = vp(1 + R2/R1); el producto se simplifica a R2/R1.

??? note "Desarrollo del problema 5.29"

    --8<-- "src/course/respuestas/cap05/desarrollo/problema_5_29.md"

??? example "Código del problema 5.29"

    === "Python"

        ```python title="problema_5_29.py"
        --8<-- "src/course/respuestas/cap05/problemas/problema_5_29.py"
        ```

    === "Octave"

        ```matlab title="problema_5_29.m"
        --8<-- "src/course/respuestas/cap05/problemas/problema_5_29.m"
        ```

</div>

<div class="problema" id="p5-30" markdown>

[![Figura 5.68 del libro](img/cap05/fig-5-68.png){ align=right width="160" loading="lazy" }](img/cap05/fig-5-68.png)

**5.30** — ix = 10 µA; p = 2 µW

Seguidor: 1.2 V sobre 60k en serie con 30k∥20k = 12k; vx = 0.2 V.

??? note "Desarrollo del problema 5.30"

    --8<-- "src/course/respuestas/cap05/desarrollo/problema_5_30.md"

??? example "Código del problema 5.30"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap05/problemas/problema_5_30.cir"
        ```

    === "Python"

        ```python title="problema_5_30.py"
        --8<-- "src/course/respuestas/cap05/problemas/problema_5_30.py"
        ```

    === "Octave"

        ```matlab title="problema_5_30.m"
        --8<-- "src/course/respuestas/cap05/problemas/problema_5_30.m"
        ```

</div>

<div class="problema" id="p5-31" markdown>

[![Figura 5.69 del libro](img/cap05/fig-5-69.png){ align=right width="160" loading="lazy" }](img/cap05/fig-5-69.png)

**5.31** — ix = 0.7273 mA

Seguidor: vo = vB = vA/2; LCK en A: 4 mA = vA(1/3k + 1/12k + 1/24k). *Nota: El cruce de la fuente con la bajada del 3 kΩ se toma como un nodo (como en 5.14).*

??? note "Desarrollo del problema 5.31"

    --8<-- "src/course/respuestas/cap05/desarrollo/problema_5_31.md"

??? example "Código del problema 5.31"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap05/problemas/problema_5_31.cir"
        ```

    === "Python"

        ```python title="problema_5_31.py"
        --8<-- "src/course/respuestas/cap05/problemas/problema_5_31.py"
        ```

    === "Octave"

        ```matlab title="problema_5_31.m"
        --8<-- "src/course/respuestas/cap05/problemas/problema_5_31.m"
        ```

</div>

<div class="problema" id="p5-32" markdown>

[![Figura 5.70 del libro](img/cap05/fig-5-70.png){ align=right width="160" loading="lazy" }](img/cap05/fig-5-70.png)

**5.32** — ix = 0.6 µA; vo = 12 mV; p = 2.4 nW

Salida del amplificador 24 mV; divisor 20k/(20k + 60k∥30k) = 1/2.

??? note "Desarrollo del problema 5.32"

    --8<-- "src/course/respuestas/cap05/desarrollo/problema_5_32.md"

??? example "Código del problema 5.32"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap05/problemas/problema_5_32.cir"
        ```

    === "Python"

        ```python title="problema_5_32.py"
        --8<-- "src/course/respuestas/cap05/problemas/problema_5_32.py"
        ```

    === "Octave"

        ```matlab title="problema_5_32.m"
        --8<-- "src/course/respuestas/cap05/problemas/problema_5_32.m"
        ```

</div>

<div class="problema" id="p5-33" markdown>

[![Figura 5.71 del libro](img/cap05/fig-5-71.png){ align=right width="160" loading="lazy" }](img/cap05/fig-5-71.png)

**5.33** — ix = −2 mA; p = 12 mW

vp = 4 V; no inversor de ganancia 1.5: vo = 6 V; ix = (vn − vo)/1k. *Nota: ix negativa: la corriente del 1 kΩ va de la salida hacia la entrada inversora.*

??? note "Desarrollo del problema 5.33"

    --8<-- "src/course/respuestas/cap05/desarrollo/problema_5_33.md"

??? example "Código del problema 5.33"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap05/problemas/problema_5_33.cir"
        ```

    === "Python"

        ```python title="problema_5_33.py"
        --8<-- "src/course/respuestas/cap05/problemas/problema_5_33.py"
        ```

    === "Octave"

        ```matlab title="problema_5_33.m"
        --8<-- "src/course/respuestas/cap05/problemas/problema_5_33.m"
        ```

</div>

<div class="problema" id="p5-34" markdown>

[![Figura 5.72 del libro](img/cap05/fig-5-72.png){ align=right width="160" loading="lazy" }](img/cap05/fig-5-72.png)

**5.34** — vo = $\left(1+\dfrac{R_4}{R_3}\right)\dfrac{R_2v_1+R_1v_2}{R_1+R_2}$

Millman en la entrada no inversora (no entra corriente) y ganancia del no inversor.

??? note "Desarrollo del problema 5.34"

    --8<-- "src/course/respuestas/cap05/desarrollo/problema_5_34.md"

??? example "Código del problema 5.34"

    === "Python"

        ```python title="problema_5_34.py"
        --8<-- "src/course/respuestas/cap05/problemas/problema_5_34.py"
        ```

    === "Octave"

        ```matlab title="problema_5_34.m"
        --8<-- "src/course/respuestas/cap05/problemas/problema_5_34.m"
        ```

</div>

<div class="problema" id="p5-35" markdown>

[![Esquema del problema 5.35](img/cap05/esquema-problema-5-35.png){ align=right width="160" loading="lazy" }](img/cap05/esquema-problema-5-35.png)

**5.35** — R1 = 10 kΩ; Rf = 90 kΩ; vo/vi = 10

No inversor: 1 + Rf/R1 = 10; R1 = 10 kΩ a tierra y Rf = 90 kΩ de la salida a la entrada inversora. *Nota: Cualquier par con Rf = 9R1 sirve.*

??? note "Desarrollo del problema 5.35"

    --8<-- "src/course/respuestas/cap05/desarrollo/problema_5_35.md"

??? example "Código del problema 5.35"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap05/problemas/problema_5_35.cir"
        ```

    === "Python"

        ```python title="problema_5_35.py"
        --8<-- "src/course/respuestas/cap05/problemas/problema_5_35.py"
        ```

    === "Octave"

        ```matlab title="problema_5_35.m"
        --8<-- "src/course/respuestas/cap05/problemas/problema_5_35.m"
        ```

</div>

<div class="problema" id="p5-36" markdown>

[![Figura 5.73 del libro](img/cap05/fig-5-73.png){ align=right width="160" loading="lazy" }](img/cap05/fig-5-73.png)

**5.36** — VTh = $\left(1+\dfrac{R_2}{R_1}\right)v_s$; RTh = 0 Ω

VTh es la salida en vacío; con una fuente io en a-b la salida ideal no cambia: RTh = 0.

??? note "Desarrollo del problema 5.36"

    --8<-- "src/course/respuestas/cap05/desarrollo/problema_5_36.md"

??? example "Código del problema 5.36"

    === "Python"

        ```python title="problema_5_36.py"
        --8<-- "src/course/respuestas/cap05/problemas/problema_5_36.py"
        ```

    === "Octave"

        ```matlab title="problema_5_36.m"
        --8<-- "src/course/respuestas/cap05/problemas/problema_5_36.m"
        ```

</div>

## Sección 5.6

<div class="problema" id="p5-37" markdown>

[![Figura 5.74 del libro](img/cap05/fig-5-74.png){ align=right width="160" loading="lazy" }](img/cap05/fig-5-74.png)

**5.37** — vo = −3 V

vo = −30k(1/10k + 2/20k − 3/30k); la fuente de 3 V tiene el + del lado de tierra.

??? note "Desarrollo del problema 5.37"

    --8<-- "src/course/respuestas/cap05/desarrollo/problema_5_37.md"

??? example "Código del problema 5.37"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap05/problemas/problema_5_37.cir"
        ```

    === "Python"

        ```python title="problema_5_37.py"
        --8<-- "src/course/respuestas/cap05/problemas/problema_5_37.py"
        ```

    === "Octave"

        ```matlab title="problema_5_37.m"
        --8<-- "src/course/respuestas/cap05/problemas/problema_5_37.m"
        ```

</div>

<div class="problema" id="p5-38" markdown>

[![Figura 5.75 del libro](img/cap05/fig-5-75.png){ align=right width="160" loading="lazy" }](img/cap05/fig-5-75.png)

**5.38** — vo = −120 mV

vo = −50k·Σ vk/Rk, con el signo de cada fuente según su polaridad.

??? note "Desarrollo del problema 5.38"

    --8<-- "src/course/respuestas/cap05/desarrollo/problema_5_38.md"

??? example "Código del problema 5.38"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap05/problemas/problema_5_38.cir"
        ```

    === "Python"

        ```python title="problema_5_38.py"
        --8<-- "src/course/respuestas/cap05/problemas/problema_5_38.py"
        ```

    === "Octave"

        ```matlab title="problema_5_38.m"
        --8<-- "src/course/respuestas/cap05/problemas/problema_5_38.m"
        ```

</div>

<div class="problema" id="p5-39" markdown>

[![Figura 5.76 del libro](img/cap05/fig-5-76.png){ align=right width="160" loading="lazy" }](img/cap05/fig-5-76.png)

**5.39** — v2 = 3 V

vo = −(5·2 + 2.5v2 − 1) = −16.5 → v2.

??? note "Desarrollo del problema 5.39"

    --8<-- "src/course/respuestas/cap05/desarrollo/problema_5_39.md"

??? example "Código del problema 5.39"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap05/problemas/problema_5_39.cir"
        ```

    === "Python"

        ```python title="problema_5_39.py"
        --8<-- "src/course/respuestas/cap05/problemas/problema_5_39.py"
        ```

    === "Octave"

        ```matlab title="problema_5_39.m"
        --8<-- "src/course/respuestas/cap05/problemas/problema_5_39.m"
        ```

</div>

<div class="problema" id="p5-40" markdown>

[![Figura 5.77 del libro](img/cap05/fig-5-77.png){ align=right width="160" loading="lazy" }](img/cap05/fig-5-77.png)

**5.40** — vo = $\left(1+\dfrac{R_1}{R_2}\right)\dfrac{v_1+v_2+v_3}{3}$

Millman en la entrada no inversora: vp es el promedio; no inversor con R1 arriba y R2 abajo.

??? note "Desarrollo del problema 5.40"

    --8<-- "src/course/respuestas/cap05/desarrollo/problema_5_40.md"

??? example "Código del problema 5.40"

    === "Python"

        ```python title="problema_5_40.py"
        --8<-- "src/course/respuestas/cap05/problemas/problema_5_40.py"
        ```

    === "Octave"

        ```matlab title="problema_5_40.m"
        --8<-- "src/course/respuestas/cap05/problemas/problema_5_40.m"
        ```

</div>

<div class="problema" id="p5-41" markdown>

[![Esquema del problema 5.41](img/cap05/esquema-problema-5-41.png){ align=right width="160" loading="lazy" }](img/cap05/esquema-problema-5-41.png)

**5.41** — R entrada = 40 kΩ; Rf = 10 kΩ; vo con 1, 2, 3, 4 V = −2.5 V

Sumador inversor con Rf/Ri = 1/4: cuatro entradas de 40 kΩ.

??? note "Desarrollo del problema 5.41"

    --8<-- "src/course/respuestas/cap05/desarrollo/problema_5_41.md"

??? example "Código del problema 5.41"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap05/problemas/problema_5_41.cir"
        ```

    === "Python"

        ```python title="problema_5_41.py"
        --8<-- "src/course/respuestas/cap05/problemas/problema_5_41.py"
        ```

    === "Octave"

        ```matlab title="problema_5_41.m"
        --8<-- "src/course/respuestas/cap05/problemas/problema_5_41.m"
        ```

</div>

<div class="problema" id="p5-42" markdown>

[![Esquema del problema 5.42](img/cap05/esquema-problema-5-42.png){ align=right width="160" loading="lazy" }](img/cap05/esquema-problema-5-42.png)

**5.42** — Rf = 10 kΩ

Rf/R = 1/3.

??? note "Desarrollo del problema 5.42"

    --8<-- "src/course/respuestas/cap05/desarrollo/problema_5_42.md"

??? example "Código del problema 5.42"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap05/problemas/problema_5_42.cir"
        ```

    === "Python"

        ```python title="problema_5_42.py"
        --8<-- "src/course/respuestas/cap05/problemas/problema_5_42.py"
        ```

    === "Octave"

        ```matlab title="problema_5_42.m"
        --8<-- "src/course/respuestas/cap05/problemas/problema_5_42.m"
        ```

</div>

<div class="problema" id="p5-43" markdown>

[![Esquema del problema 5.43](img/cap05/esquema-problema-5-43.png){ align=right width="160" loading="lazy" }](img/cap05/esquema-problema-5-43.png)

**5.43** — Rf = 3 kΩ

Rf/R = 1/4.

??? note "Desarrollo del problema 5.43"

    --8<-- "src/course/respuestas/cap05/desarrollo/problema_5_43.md"

??? example "Código del problema 5.43"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap05/problemas/problema_5_43.cir"
        ```

    === "Python"

        ```python title="problema_5_43.py"
        --8<-- "src/course/respuestas/cap05/problemas/problema_5_43.py"
        ```

    === "Octave"

        ```matlab title="problema_5_43.m"
        --8<-- "src/course/respuestas/cap05/problemas/problema_5_43.m"
        ```

</div>

<div class="problema" id="p5-44" markdown>

[![Figura 5.78 del libro](img/cap05/fig-5-78.png){ align=right width="160" loading="lazy" }](img/cap05/fig-5-78.png)

**5.44** — vo = $\dfrac{R_3+R_4}{R_3(R_1+R_2)}(R_2v_1+R_1v_2)$

vp = (R2v1 + R1v2)/(R1 + R2) (Millman, no entra corriente); vo = (1 + R4/R3)vp.

??? note "Desarrollo del problema 5.44"

    --8<-- "src/course/respuestas/cap05/desarrollo/problema_5_44.md"

??? example "Código del problema 5.44"

    === "Python"

        ```python title="problema_5_44.py"
        --8<-- "src/course/respuestas/cap05/problemas/problema_5_44.py"
        ```

    === "Octave"

        ```matlab title="problema_5_44.m"
        --8<-- "src/course/respuestas/cap05/problemas/problema_5_44.m"
        ```

</div>

<div class="problema" id="p5-45" markdown>

[![Esquema del problema 5.45](img/cap05/esquema-problema-5-45.png){ align=right width="160" loading="lazy" }](img/cap05/esquema-problema-5-45.png)

**5.45** — circuito = v1 directo a la entrada no inversora; v2 por 10 kΩ a la inversora; 20 kΩ de realimentación; vo con v1 = v2 = 1 V = 1 V

vo = (1 + 20/10)v1 − (20/10)v2 = 3v1 − 2v2. *Nota: Hay otros diseños válidos (por ejemplo, un sumador de dos etapas).*

??? note "Desarrollo del problema 5.45"

    --8<-- "src/course/respuestas/cap05/desarrollo/problema_5_45.md"

??? example "Código del problema 5.45"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap05/problemas/problema_5_45.cir"
        ```

    === "Python"

        ```python title="problema_5_45.py"
        --8<-- "src/course/respuestas/cap05/problemas/problema_5_45.py"
        ```

    === "Octave"

        ```matlab title="problema_5_45.m"
        --8<-- "src/course/respuestas/cap05/problemas/problema_5_45.m"
        ```

</div>

<div class="problema" id="p5-46" markdown>

[![Esquema del problema 5.46](img/cap05/esquema-problema-5-46.png){ align=right width="160" loading="lazy" }](img/cap05/esquema-problema-5-46.png)

**5.46** — etapa 1 = inversor de v2 con 10 kΩ y 10 kΩ: va = −v2; etapa 2 = sumador inversor con Rf = 10 kΩ; v1 por 30 kΩ, va por 30 kΩ y v3 por 20 kΩ

vo = −(v1/3 + va/3 + v3/2) = −[(v1 − v2)/3 + v3/2]. *Nota: Diseño posible, comprobado en la prueba; hay otros.*

??? note "Desarrollo del problema 5.46"

    --8<-- "src/course/respuestas/cap05/desarrollo/problema_5_46.md"

??? example "Código del problema 5.46"

    === "Python"

        ```python title="problema_5_46.py"
        --8<-- "src/course/respuestas/cap05/problemas/problema_5_46.py"
        ```

    === "Octave"

        ```matlab title="problema_5_46.m"
        --8<-- "src/course/respuestas/cap05/problemas/problema_5_46.m"
        ```

</div>

## Sección 5.7

<div class="problema" id="p5-47" markdown>

[![Figura 5.79 del libro](img/cap05/fig-5-79.png){ align=right width="160" loading="lazy" }](img/cap05/fig-5-79.png)

**5.47** — vo = 14.09 V

vp = 2·20/22 V; vo = (1 + 30/2)vp − (30/2)v1.

??? note "Desarrollo del problema 5.47"

    --8<-- "src/course/respuestas/cap05/desarrollo/problema_5_47.md"

??? example "Código del problema 5.47"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap05/problemas/problema_5_47.cir"
        ```

    === "Python"

        ```python title="problema_5_47.py"
        --8<-- "src/course/respuestas/cap05/problemas/problema_5_47.py"
        ```

    === "Octave"

        ```matlab title="problema_5_47.m"
        --8<-- "src/course/respuestas/cap05/problemas/problema_5_47.m"
        ```

</div>

<div class="problema" id="p5-48" markdown>

[![Figura 5.80 del libro](img/cap05/fig-5-80.png){ align=right width="160" loading="lazy" }](img/cap05/fig-5-80.png)

**5.48** — vo = −3.343 mV

Análisis nodal del conjunto: los 20 kΩ cargan el puente, así que no valen sus tensiones en vacío.

??? note "Desarrollo del problema 5.48"

    --8<-- "src/course/respuestas/cap05/desarrollo/problema_5_48.md"

??? example "Código del problema 5.48"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap05/problemas/problema_5_48.cir"
        ```

    === "Python"

        ```python title="problema_5_48.py"
        --8<-- "src/course/respuestas/cap05/problemas/problema_5_48.py"
        ```

    === "Octave"

        ```matlab title="problema_5_48.m"
        --8<-- "src/course/respuestas/cap05/problemas/problema_5_48.m"
        ```

</div>

<div class="problema" id="p5-49" markdown>

[![Esquema del problema 5.49](img/cap05/esquema-problema-5-49.png){ align=right width="160" loading="lazy" }](img/cap05/esquema-problema-5-49.png)

**5.49** — R1 = R3 = 3.333 kΩ; R2 = R4 = 6.667 kΩ; Rent en modo común = 10 kΩ; con R1 = 10 kΩ: R1 = R3 = 10 kΩ; con R1 = 10 kΩ: R2 = R4 = 20 kΩ

Ganancia R2/R1 = 2; con v1 = v2 cada entrada ve R1 + R2 = 10 kΩ. *Nota: Se toma la resistencia que ve cada fuente cuando las dos entradas valen lo mismo. Si se lee como la resistencia R1 de cada entrada, R1 = R3 = 10 kΩ y R2 = R4 = 20 kΩ, con la misma ganancia.*

??? note "Desarrollo del problema 5.49"

    --8<-- "src/course/respuestas/cap05/desarrollo/problema_5_49.md"

??? example "Código del problema 5.49"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap05/problemas/problema_5_49.cir"
        ```

    === "Python"

        ```python title="problema_5_49.py"
        --8<-- "src/course/respuestas/cap05/problemas/problema_5_49.py"
        ```

    === "Octave"

        ```matlab title="problema_5_49.m"
        --8<-- "src/course/respuestas/cap05/problemas/problema_5_49.m"
        ```

</div>

<div class="problema" id="p5-50" markdown>

[![Esquema del problema 5.50](img/cap05/esquema-problema-5-50a.png){ align=right width="160" loading="lazy" }](img/cap05/esquema-problema-5-50a.png) [![Esquema del problema 5.50](img/cap05/esquema-problema-5-50b.png){ align=right width="160" loading="lazy" }](img/cap05/esquema-problema-5-50b.png)

**5.50** — a) = amplificador de diferencia con R1 = R3 = 10 kΩ y R2 = R4 = 20 kΩ; b) = inversor de v2 (10 kΩ, 10 kΩ) y sumador inversor con v1 y −v2 por 10 kΩ y Rf = 20 kΩ

a) vo = (R2/R1)(v2 − v1); b) vo = −2(v1 − v2) = 2(v2 − v1). *Nota: Diseño posible, comprobado en la prueba; hay otros.*

??? note "Desarrollo del problema 5.50"

    --8<-- "src/course/respuestas/cap05/desarrollo/problema_5_50.md"

??? example "Código del problema 5.50"

    === "Python"

        ```python title="problema_5_50.py"
        --8<-- "src/course/respuestas/cap05/problemas/problema_5_50.py"
        ```

    === "Octave"

        ```matlab title="problema_5_50.m"
        --8<-- "src/course/respuestas/cap05/problemas/problema_5_50.m"
        ```

</div>

<div class="problema" id="p5-51" markdown>

[![Esquema del problema 5.51](img/cap05/esquema-problema-5-51.png){ align=right width="160" loading="lazy" }](img/cap05/esquema-problema-5-51.png)

**5.51** — etapa 1 = inversor de v1 con 10 kΩ y 10 kΩ: va = −v1; etapa 2 = sumador inversor con va y v2 por 10 kΩ y Rf = 10 kΩ

vo = −(va + v2) = v1 − v2. *Nota: Diseño posible, comprobado en la prueba; hay otros.*

??? note "Desarrollo del problema 5.51"

    --8<-- "src/course/respuestas/cap05/desarrollo/problema_5_51.md"

??? example "Código del problema 5.51"

    === "Python"

        ```python title="problema_5_51.py"
        --8<-- "src/course/respuestas/cap05/problemas/problema_5_51.py"
        ```

    === "Octave"

        ```matlab title="problema_5_51.m"
        --8<-- "src/course/respuestas/cap05/problemas/problema_5_51.m"
        ```

</div>

<div class="problema" id="p5-52" markdown>

[![Esquema del problema 5.52](img/cap05/esquema-problema-5-52.png){ align=right width="160" loading="lazy" }](img/cap05/esquema-problema-5-52.png)

**5.52** — etapa 1 = sumador inversor con Rf = 40 Ω; v1 por 20 Ω y v2 por 10 Ω: va = −(2v1 + 4v2); etapa 2 = sumador inversor con Rf = 50 Ω; va por 50 Ω, v3 por 10 Ω y v4 por 50 Ω

vo = −(va + 5v3 + v4) = 2v1 + 4v2 − 5v3 − v4. *Nota: Diseño posible, comprobado en la prueba; hay otros.*

??? note "Desarrollo del problema 5.52"

    --8<-- "src/course/respuestas/cap05/desarrollo/problema_5_52.md"

??? example "Código del problema 5.52"

    === "Python"

        ```python title="problema_5_52.py"
        --8<-- "src/course/respuestas/cap05/problemas/problema_5_52.py"
        ```

    === "Octave"

        ```matlab title="problema_5_52.m"
        --8<-- "src/course/respuestas/cap05/problemas/problema_5_52.m"
        ```

</div>

<div class="problema" id="p5-53" markdown>

[![Figura 5.81 del libro](img/cap05/fig-5-81.png){ align=right width="160" loading="lazy" }](img/cap05/fig-5-81.png)

**5.53** — a) vo/vi = $\dfrac{R_2}{R_1}$; b) vo/vi = $\dfrac{R_2}{R_1}\,\dfrac{1}{1+R_1/(2R_G)}$; c) vo/vi = $-\dfrac{R_2}{R_1}\left(1+\dfrac{R_2}{2R_G}\right)$

a) diferencia con vn = vp; b) Thevenin de cada mitad de entrada con RG/2 al punto medio (simetría); c) LCK en los puntos medios de R2 y en las entradas. *Nota: En c) la figura pone el + de vi en la entrada que va a la entrada inversora, por eso resulta el signo menos; con vi medida al revés (como en a y b) vale la expresión positiva.*

??? note "Desarrollo del problema 5.53"

    --8<-- "src/course/respuestas/cap05/desarrollo/problema_5_53.md"

??? example "Código del problema 5.53"

    === "Python"

        ```python title="problema_5_53.py"
        --8<-- "src/course/respuestas/cap05/problemas/problema_5_53.py"
        ```

    === "Octave"

        ```matlab title="problema_5_53.m"
        --8<-- "src/course/respuestas/cap05/problemas/problema_5_53.m"
        ```

</div>

## Sección 5.8

<div class="problema" id="p5-54" markdown>

[![Figura 5.82 del libro](img/cap05/fig-5-82.png){ align=right width="160" loading="lazy" }](img/cap05/fig-5-82.png)

**5.54** — vo/vs = −0.6667

vo = 2vo1 y LCK en n1: vs + vo1 + vo = 0 (todas por R).

??? note "Desarrollo del problema 5.54"

    --8<-- "src/course/respuestas/cap05/desarrollo/problema_5_54.md"

??? example "Código del problema 5.54"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap05/problemas/problema_5_54.cir"
        ```

    === "Python"

        ```python title="problema_5_54.py"
        --8<-- "src/course/respuestas/cap05/problemas/problema_5_54.py"
        ```

    === "Octave"

        ```matlab title="problema_5_54.m"
        --8<-- "src/course/respuestas/cap05/problemas/problema_5_54.m"
        ```

</div>

<div class="problema" id="p5-55" markdown>

**5.55** — A1 = A2 = 7.956; A3 = 1.989; A1 = A2 = 18.01 dB; A3 = 5.973 dB

A³/4 = 10^(42/20).

??? note "Desarrollo del problema 5.55"

    --8<-- "src/course/respuestas/cap05/desarrollo/problema_5_55.md"

??? example "Código del problema 5.55"

    === "Python"

        ```python title="problema_5_55.py"
        --8<-- "src/course/respuestas/cap05/problemas/problema_5_55.py"
        ```

    === "Octave"

        ```matlab title="problema_5_55.m"
        --8<-- "src/course/respuestas/cap05/problemas/problema_5_55.m"
        ```

</div>

<div class="problema" id="p5-56" markdown>

[![Figura 5.83 del libro](img/cap05/fig-5-83.png){ align=right width="160" loading="lazy" }](img/cap05/fig-5-83.png)

**5.56** — vo/vi = 20

Producto de las ganancias: (−10)(−2).

??? note "Desarrollo del problema 5.56"

    --8<-- "src/course/respuestas/cap05/desarrollo/problema_5_56.md"

??? example "Código del problema 5.56"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap05/problemas/problema_5_56.cir"
        ```

    === "Python"

        ```python title="problema_5_56.py"
        --8<-- "src/course/respuestas/cap05/problemas/problema_5_56.py"
        ```

    === "Octave"

        ```matlab title="problema_5_56.m"
        --8<-- "src/course/respuestas/cap05/problemas/problema_5_56.m"
        ```

</div>

<div class="problema" id="p5-57" markdown>

[![Figura 5.84 del libro](img/cap05/fig-5-84.png){ align=right width="160" loading="lazy" }](img/cap05/fig-5-84.png)

**5.57** — vo = $6v_{s1}-6v_{s2}$

vo1 = −2vs1; vo2 = −(vo1 + 2vs2); vo = 3vo2.

??? note "Desarrollo del problema 5.57"

    --8<-- "src/course/respuestas/cap05/desarrollo/problema_5_57.md"

??? example "Código del problema 5.57"

    === "Python"

        ```python title="problema_5_57.py"
        --8<-- "src/course/respuestas/cap05/problemas/problema_5_57.py"
        ```

    === "Octave"

        ```matlab title="problema_5_57.m"
        --8<-- "src/course/respuestas/cap05/problemas/problema_5_57.m"
        ```

</div>

<div class="problema" id="p5-58" markdown>

[![Figura 5.85 del libro](img/cap05/fig-5-85.png){ align=right width="160" loading="lazy" }](img/cap05/fig-5-85.png)

**5.58** — io = 0.6848 mA

El 5 kΩ carga el nodo A: LCK en A (vA = 0.6/1.533 V); vo = −10k(vA/2k + vA/5k); io = −vo/4k.

??? note "Desarrollo del problema 5.58"

    --8<-- "src/course/respuestas/cap05/desarrollo/problema_5_58.md"

??? example "Código del problema 5.58"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap05/problemas/problema_5_58.cir"
        ```

    === "Python"

        ```python title="problema_5_58.py"
        --8<-- "src/course/respuestas/cap05/problemas/problema_5_58.py"
        ```

    === "Octave"

        ```matlab title="problema_5_58.m"
        --8<-- "src/course/respuestas/cap05/problemas/problema_5_58.m"
        ```

</div>

<div class="problema" id="p5-59" markdown>

[![Figura 5.86 del libro](img/cap05/fig-5-86.png){ align=right width="160" loading="lazy" }](img/cap05/fig-5-86.png)

**5.59** — vo/vs = −12

Producto de las ganancias: 3 · (−4).

??? note "Desarrollo del problema 5.59"

    --8<-- "src/course/respuestas/cap05/desarrollo/problema_5_59.md"

??? example "Código del problema 5.59"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap05/problemas/problema_5_59.cir"
        ```

    === "Python"

        ```python title="problema_5_59.py"
        --8<-- "src/course/respuestas/cap05/problemas/problema_5_59.py"
        ```

    === "Octave"

        ```matlab title="problema_5_59.m"
        --8<-- "src/course/respuestas/cap05/problemas/problema_5_59.m"
        ```

</div>

<div class="problema" id="p5-60" markdown>

[![Figura 5.87 del libro](img/cap05/fig-5-87.png){ align=right width="160" loading="lazy" }](img/cap05/fig-5-87.png)

**5.60** — vo/vi = −0.6

vo = 1.2vo1 y LCK en n1: vi/5k + vo1/10k + vo/4k = 0.

??? note "Desarrollo del problema 5.60"

    --8<-- "src/course/respuestas/cap05/desarrollo/problema_5_60.md"

??? example "Código del problema 5.60"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap05/problemas/problema_5_60.cir"
        ```

    === "Python"

        ```python title="problema_5_60.py"
        --8<-- "src/course/respuestas/cap05/problemas/problema_5_60.py"
        ```

    === "Octave"

        ```matlab title="problema_5_60.m"
        --8<-- "src/course/respuestas/cap05/problemas/problema_5_60.m"
        ```

</div>

<div class="problema" id="p5-61" markdown>

[![Figura 5.88 del libro](img/cap05/fig-5-88.png){ align=right width="160" loading="lazy" }](img/cap05/fig-5-88.png)

**5.61** — vo = 2.4 V

vo1 = −0.8 V; vo = −40k(vo1/20k − 0.2/10k).

??? note "Desarrollo del problema 5.61"

    --8<-- "src/course/respuestas/cap05/desarrollo/problema_5_61.md"

??? example "Código del problema 5.61"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap05/problemas/problema_5_61.cir"
        ```

    === "Python"

        ```python title="problema_5_61.py"
        --8<-- "src/course/respuestas/cap05/problemas/problema_5_61.py"
        ```

    === "Octave"

        ```matlab title="problema_5_61.m"
        --8<-- "src/course/respuestas/cap05/problemas/problema_5_61.m"
        ```

</div>

<div class="problema" id="p5-62" markdown>

[![Figura 5.89 del libro](img/cap05/fig-5-89.png){ align=right width="160" loading="lazy" }](img/cap05/fig-5-89.png)

**5.62** — vo/vi = $-\dfrac{R_2R_4R_f}{R_1\left[(R_3+R_4)R_f+R_2R_4\right]}$

vo = vo1·R4/(R3 + R4); LCK en n1: vi/R1 + vo1/R2 + vo/Rf = 0.

??? note "Desarrollo del problema 5.62"

    --8<-- "src/course/respuestas/cap05/desarrollo/problema_5_62.md"

??? example "Código del problema 5.62"

    === "Python"

        ```python title="problema_5_62.py"
        --8<-- "src/course/respuestas/cap05/problemas/problema_5_62.py"
        ```

    === "Octave"

        ```matlab title="problema_5_62.m"
        --8<-- "src/course/respuestas/cap05/problemas/problema_5_62.m"
        ```

</div>

<div class="problema" id="p5-63" markdown>

[![Figura 5.90 del libro](img/cap05/fig-5-90.png){ align=right width="160" loading="lazy" }](img/cap05/fig-5-90.png)

**5.63** — vo/vi = $\dfrac{R_3R_4(R_2R_6-R_1R_5)}{R_1R_6(R_3R_5-R_2R_4)}$

LCK en las entradas inversoras (a 0 V): vi/R1 + vo1/R2 + vo/R3 = 0 y vo1/R5 + vi/R6 + vo/R4 = 0.

??? note "Desarrollo del problema 5.63"

    --8<-- "src/course/respuestas/cap05/desarrollo/problema_5_63.md"

??? example "Código del problema 5.63"

    === "Python"

        ```python title="problema_5_63.py"
        --8<-- "src/course/respuestas/cap05/problemas/problema_5_63.py"
        ```

    === "Octave"

        ```matlab title="problema_5_63.m"
        --8<-- "src/course/respuestas/cap05/problemas/problema_5_63.m"
        ```

</div>

<div class="problema" id="p5-64" markdown>

[![Figura 5.91 del libro](img/cap05/fig-5-91.png){ align=right width="160" loading="lazy" }](img/cap05/fig-5-91.png)

**5.64** — vo/vs = $\dfrac{G_1-G_2}{G_3-G_4}$

LCK en las entradas inversoras: G1vs + Gvo1 + G4vo = 0 y Gvo1 + G2vs + G3vo = 0; se restan.

??? note "Desarrollo del problema 5.64"

    --8<-- "src/course/respuestas/cap05/desarrollo/problema_5_64.md"

??? example "Código del problema 5.64"

    === "Python"

        ```python title="problema_5_64.py"
        --8<-- "src/course/respuestas/cap05/problemas/problema_5_64.py"
        ```

    === "Octave"

        ```matlab title="problema_5_64.m"
        --8<-- "src/course/respuestas/cap05/problemas/problema_5_64.m"
        ```

</div>

<div class="problema" id="p5-65" markdown>

[![Figura 5.92 del libro](img/cap05/fig-5-92.png){ align=right width="160" loading="lazy" }](img/cap05/fig-5-92.png)

**5.65** — vo = −21.6 mV

Producto de ganancias: 1 · (−3) · 1.2.

??? note "Desarrollo del problema 5.65"

    --8<-- "src/course/respuestas/cap05/desarrollo/problema_5_65.md"

??? example "Código del problema 5.65"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap05/problemas/problema_5_65.cir"
        ```

    === "Python"

        ```python title="problema_5_65.py"
        --8<-- "src/course/respuestas/cap05/problemas/problema_5_65.py"
        ```

    === "Octave"

        ```matlab title="problema_5_65.m"
        --8<-- "src/course/respuestas/cap05/problemas/problema_5_65.m"
        ```

</div>

<div class="problema" id="p5-66" markdown>

[![Figura 5.93 del libro](img/cap05/fig-5-93.png){ align=right width="160" loading="lazy" }](img/cap05/fig-5-93.png)

**5.66** — vo = −4 V

vo1 = −8 V; vo = −100k(6/25k − 8/20k + 2/10k). *Nota: El cable del 25 kΩ cruza la entrada del sumador sin puente: se toma como un nodo.*

??? note "Desarrollo del problema 5.66"

    --8<-- "src/course/respuestas/cap05/desarrollo/problema_5_66.md"

??? example "Código del problema 5.66"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap05/problemas/problema_5_66.cir"
        ```

    === "Python"

        ```python title="problema_5_66.py"
        --8<-- "src/course/respuestas/cap05/problemas/problema_5_66.py"
        ```

    === "Octave"

        ```matlab title="problema_5_66.m"
        --8<-- "src/course/respuestas/cap05/problemas/problema_5_66.m"
        ```

</div>

<div class="problema" id="p5-67" markdown>

[![Figura 5.94 del libro](img/cap05/fig-5-94.png){ align=right width="160" loading="lazy" }](img/cap05/fig-5-94.png)

**5.67** — vo = 2.4 V

vo1 = −1.6 V; vo = −80k(vo1/40k + 0.2/20k).

??? note "Desarrollo del problema 5.67"

    --8<-- "src/course/respuestas/cap05/desarrollo/problema_5_67.md"

??? example "Código del problema 5.67"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap05/problemas/problema_5_67.cir"
        ```

    === "Python"

        ```python title="problema_5_67.py"
        --8<-- "src/course/respuestas/cap05/problemas/problema_5_67.py"
        ```

    === "Octave"

        ```matlab title="problema_5_67.m"
        --8<-- "src/course/respuestas/cap05/problemas/problema_5_67.m"
        ```

</div>

<div class="problema" id="p5-68" markdown>

[![Figura 5.95 del libro](img/cap05/fig-5-95.png){ align=right width="160" loading="lazy" }](img/cap05/fig-5-95.png)

**5.68** — vo = −120 mV

Producto de ganancias: (−3) · 4 · 10 mV.

??? note "Desarrollo del problema 5.68"

    --8<-- "src/course/respuestas/cap05/desarrollo/problema_5_68.md"

??? example "Código del problema 5.68"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap05/problemas/problema_5_68.cir"
        ```

    === "Python"

        ```python title="problema_5_68.py"
        --8<-- "src/course/respuestas/cap05/problemas/problema_5_68.py"
        ```

    === "Octave"

        ```matlab title="problema_5_68.m"
        --8<-- "src/course/respuestas/cap05/problemas/problema_5_68.m"
        ```

</div>

<div class="problema" id="p5-69" markdown>

[![Figura 5.95 del libro](img/cap05/fig-5-95.png){ align=right width="160" loading="lazy" }](img/cap05/fig-5-95.png)

**5.69** — vo = −17.14 mV

vo = 4vo1 y LCK en n1: 10 mV/5k + vo1/15k + vo/10k = 0. *Nota: El cable de Rf cruza la salida sin puente: se toma unido a ella.*

??? note "Desarrollo del problema 5.69"

    --8<-- "src/course/respuestas/cap05/desarrollo/problema_5_69.md"

??? example "Código del problema 5.69"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap05/problemas/problema_5_69.cir"
        ```

    === "Python"

        ```python title="problema_5_69.py"
        --8<-- "src/course/respuestas/cap05/problemas/problema_5_69.py"
        ```

    === "Octave"

        ```matlab title="problema_5_69.m"
        --8<-- "src/course/respuestas/cap05/problemas/problema_5_69.m"
        ```

</div>

<div class="problema" id="p5-70" markdown>

[![Figura 5.96 del libro](img/cap05/fig-5-96.png){ align=right width="160" loading="lazy" }](img/cap05/fig-5-96.png)

**5.70** — vo = 12 V

voA = −9 V, voB = −14 V; C: vp = −2 V y vo = 3vp − 2voA.

??? note "Desarrollo del problema 5.70"

    --8<-- "src/course/respuestas/cap05/desarrollo/problema_5_70.md"

??? example "Código del problema 5.70"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap05/problemas/problema_5_70.cir"
        ```

    === "Python"

        ```python title="problema_5_70.py"
        --8<-- "src/course/respuestas/cap05/problemas/problema_5_70.py"
        ```

    === "Octave"

        ```matlab title="problema_5_70.m"
        --8<-- "src/course/respuestas/cap05/problemas/problema_5_70.m"
        ```

</div>

<div class="problema" id="p5-71" markdown>

[![Figura 5.97 del libro](img/cap05/fig-5-97.png){ align=right width="160" loading="lazy" }](img/cap05/fig-5-97.png)

**5.71** — vo = 10 V

vo1 = −8 V, vo2 = 3(1 + 50/30) = 8 V; vo = −100k(vo1/40k + vo2/80k).

??? note "Desarrollo del problema 5.71"

    --8<-- "src/course/respuestas/cap05/desarrollo/problema_5_71.md"

??? example "Código del problema 5.71"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap05/problemas/problema_5_71.cir"
        ```

    === "Python"

        ```python title="problema_5_71.py"
        --8<-- "src/course/respuestas/cap05/problemas/problema_5_71.py"
        ```

    === "Octave"

        ```matlab title="problema_5_71.m"
        --8<-- "src/course/respuestas/cap05/problemas/problema_5_71.m"
        ```

</div>

<div class="problema" id="p5-72" markdown>

[![Figura 5.98 del libro](img/cap05/fig-5-98.png){ align=right width="160" loading="lazy" }](img/cap05/fig-5-98.png)

**5.72** — vL = −1 V

vL = −(250/100) · 0.4 V.

??? note "Desarrollo del problema 5.72"

    --8<-- "src/course/respuestas/cap05/desarrollo/problema_5_72.md"

??? example "Código del problema 5.72"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap05/problemas/problema_5_72.cir"
        ```

    === "Python"

        ```python title="problema_5_72.py"
        --8<-- "src/course/respuestas/cap05/problemas/problema_5_72.py"
        ```

    === "Octave"

        ```matlab title="problema_5_72.m"
        --8<-- "src/course/respuestas/cap05/problemas/problema_5_72.m"
        ```

</div>

<div class="problema" id="p5-73" markdown>

[![Figura 5.99 del libro](img/cap05/fig-5-99.png){ align=right width="160" loading="lazy" }](img/cap05/fig-5-99.png)

**5.73** — vL = 10.8 V

vL = (1 + 50/10) · 1.8 V; el seguidor no cambia la tensión.

??? note "Desarrollo del problema 5.73"

    --8<-- "src/course/respuestas/cap05/desarrollo/problema_5_73.md"

??? example "Código del problema 5.73"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap05/problemas/problema_5_73.cir"
        ```

    === "Python"

        ```python title="problema_5_73.py"
        --8<-- "src/course/respuestas/cap05/problemas/problema_5_73.py"
        ```

    === "Octave"

        ```matlab title="problema_5_73.m"
        --8<-- "src/course/respuestas/cap05/problemas/problema_5_73.m"
        ```

</div>

<div class="problema" id="p5-74" markdown>

[![Figura 5.100 del libro](img/cap05/fig-5-100.png){ align=right width="160" loading="lazy" }](img/cap05/fig-5-100.png)

**5.74** — io = 0.1 mA

vo1 = −6 V, vo2 = −8 V; io = (vo1 − vo2)/20k.

??? note "Desarrollo del problema 5.74"

    --8<-- "src/course/respuestas/cap05/desarrollo/problema_5_74.md"

??? example "Código del problema 5.74"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap05/problemas/problema_5_74.cir"
        ```

    === "Python"

        ```python title="problema_5_74.py"
        --8<-- "src/course/respuestas/cap05/problemas/problema_5_74.py"
        ```

    === "Octave"

        ```matlab title="problema_5_74.m"
        --8<-- "src/course/respuestas/cap05/problemas/problema_5_74.m"
        ```

</div>

## Sección 5.9

<div class="problema" id="p5-75" markdown>

[![Figura 5.6 del libro](img/cap05/fig-5-6.png){ align=right width="160" loading="lazy" }](img/cap05/fig-5-6.png)

**5.75** — vo/vs = −2; vo = −4 V; i = 0.2 mA; desvío del ideal = −30.17 ppm

Modelo lineal del amplificador (Ri, Ro, A·vd) y análisis nodal; i va de la entrada inversora a la salida por 20 kΩ. *Nota: ngspice no trae el macromodelo del LM324: se usa un modelo lineal con A = 10⁵ (100 V/mV, típica de la hoja de datos), Ri = 2 MΩ y Ro = 50 Ω; las cifras casi no dependen de Ri y Ro. El libro pide PSpice; se usa ngspice: la prueba simula la netlist problema-5-75.cir.*

??? note "Desarrollo del problema 5.75"

    --8<-- "src/course/respuestas/cap05/desarrollo/problema_5_75.md"

??? example "Código del problema 5.75"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap05/problemas/problema_5_75.cir"
        ```

    === "Python"

        ```python title="problema_5_75.py"
        --8<-- "src/course/respuestas/cap05/problemas/problema_5_75.py"
        ```

    === "Octave"

        ```matlab title="problema_5_75.m"
        --8<-- "src/course/respuestas/cap05/problemas/problema_5_75.m"
        ```

</div>

<div class="problema" id="p5-76" markdown>

[![Figura 5.58 del libro](img/cap05/fig-5-58.png){ align=right width="160" loading="lazy" }](img/cap05/fig-5-58.png)

**5.76** — io = −0.375 mA; desvío del ideal = −12.92 ppm

Modelo del 741 (A = 2×10⁵, Ri = 2 MΩ, Ro = 50 Ω); io es la corriente por Ro hacia la salida. *Nota: El libro pide PSpice; se usa ngspice: la prueba simula la netlist problema-5-76.cir.*

??? note "Desarrollo del problema 5.76"

    --8<-- "src/course/respuestas/cap05/desarrollo/problema_5_76.md"

??? example "Código del problema 5.76"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap05/problemas/problema_5_76.cir"
        ```

    === "Python"

        ```python title="problema_5_76.py"
        --8<-- "src/course/respuestas/cap05/problemas/problema_5_76.py"
        ```

    === "Octave"

        ```matlab title="problema_5_76.m"
        --8<-- "src/course/respuestas/cap05/problemas/problema_5_76.m"
        ```

</div>

<div class="problema" id="p5-77" markdown>

[![Figura 5.80 del libro](img/cap05/fig-5-80.png){ align=right width="160" loading="lazy" }](img/cap05/fig-5-80.png)

**5.77** — vo = −3.343 mV; desvío del ideal = −40.08 ppm

Análisis nodal con el modelo lineal del amplificador. *Nota: ngspice no trae el macromodelo del LM324: se usa un modelo lineal con A = 10⁵ (100 V/mV, típica de la hoja de datos), Ri = 2 MΩ y Ro = 50 Ω; las cifras casi no dependen de Ri y Ro. El libro pide PSpice; se usa ngspice: la prueba simula la netlist problema-5-77.cir.*

??? note "Desarrollo del problema 5.77"

    --8<-- "src/course/respuestas/cap05/desarrollo/problema_5_77.md"

??? example "Código del problema 5.77"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap05/problemas/problema_5_77.cir"
        ```

    === "Python"

        ```python title="problema_5_77.py"
        --8<-- "src/course/respuestas/cap05/problemas/problema_5_77.py"
        ```

    === "Octave"

        ```matlab title="problema_5_77.m"
        --8<-- "src/course/respuestas/cap05/problemas/problema_5_77.m"
        ```

</div>

<div class="problema" id="p5-78" markdown>

[![Figura 5.101 del libro](img/cap05/fig-5-101.png){ align=right width="160" loading="lazy" }](img/cap05/fig-5-101.png)

**5.78** — vo = 0.6667 V

vo1 = 3 V; LCK en n2 (a 2 V): (3 − 2)/30k = (2 − vo)/40k. *Nota: El libro pide PSpice; se usa ngspice: la prueba simula la netlist problema-5-78.cir.*

??? note "Desarrollo del problema 5.78"

    --8<-- "src/course/respuestas/cap05/desarrollo/problema_5_78.md"

??? example "Código del problema 5.78"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap05/problemas/problema_5_78.cir"
        ```

    === "Python"

        ```python title="problema_5_78.py"
        --8<-- "src/course/respuestas/cap05/problemas/problema_5_78.py"
        ```

    === "Octave"

        ```matlab title="problema_5_78.m"
        --8<-- "src/course/respuestas/cap05/problemas/problema_5_78.m"
        ```

</div>

<div class="problema" id="p5-79" markdown>

[![Figura 5.102 del libro](img/cap05/fig-5-102.png){ align=right width="160" loading="lazy" }](img/cap05/fig-5-102.png)

**5.79** — vo = −5 V

vX = vp1 = 5/3 V; LCK en X da vY = 2 V; el inversor de salida da vo = −vY/0.4. *Nota: El lazo pasa por dos inversiones y llega a la entrada inversora: la realimentación total es positiva, así que el punto hallado es inestable en un circuito real: un amplificador real llega a la saturación negativa, cerca de −15 V con alimentación de ±15 V. El libro pide PSpice; se usa ngspice: la prueba simula la netlist problema-5-79.cir.*

??? note "Desarrollo del problema 5.79"

    --8<-- "src/course/respuestas/cap05/desarrollo/problema_5_79.md"

??? example "Código del problema 5.79"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap05/problemas/problema_5_79.cir"
        ```

    === "Python"

        ```python title="problema_5_79.py"
        --8<-- "src/course/respuestas/cap05/problemas/problema_5_79.py"
        ```

    === "Octave"

        ```matlab title="problema_5_79.m"
        --8<-- "src/course/respuestas/cap05/problemas/problema_5_79.m"
        ```

</div>

<div class="problema" id="p5-80" markdown>

[![Figura 5.88 del libro](img/cap05/fig-5-88.png){ align=right width="160" loading="lazy" }](img/cap05/fig-5-88.png)

**5.80** — vo = 2.4 V

Análisis nodal con amplificadores ideales. *Nota: El libro pide PSpice; se usa ngspice: la prueba simula la netlist problema-5-80.cir.*

??? note "Desarrollo del problema 5.80"

    --8<-- "src/course/respuestas/cap05/desarrollo/problema_5_80.md"

??? example "Código del problema 5.80"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap05/problemas/problema_5_80.cir"
        ```

    === "Python"

        ```python title="problema_5_80.py"
        --8<-- "src/course/respuestas/cap05/problemas/problema_5_80.py"
        ```

    === "Octave"

        ```matlab title="problema_5_80.m"
        --8<-- "src/course/respuestas/cap05/problemas/problema_5_80.m"
        ```

</div>

<div class="problema" id="p5-81" markdown>

[![Figura 5.29 del libro](img/cap05/fig-5-29.png){ align=right width="160" loading="lazy" }](img/cap05/fig-5-29.png)

**5.81** — vo = 350 mV; io = 25 µA; desvío de vo respecto del ideal = −85.4 ppm

Análisis nodal con el modelo lineal; con amplificadores ideales sería vo = 5 · 3.5 · 20 mV. *Nota: ngspice no trae el macromodelo del LM324: se usa un modelo lineal con A = 10⁵ (100 V/mV, típica de la hoja de datos), Ri = 2 MΩ y Ro = 50 Ω; las cifras casi no dependen de Ri y Ro. El libro pide PSpice; se usa ngspice: la prueba simula la netlist problema-5-81.cir.*

??? note "Desarrollo del problema 5.81"

    --8<-- "src/course/respuestas/cap05/desarrollo/problema_5_81.md"

??? example "Código del problema 5.81"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap05/problemas/problema_5_81.cir"
        ```

    === "Python"

        ```python title="problema_5_81.py"
        --8<-- "src/course/respuestas/cap05/problemas/problema_5_81.py"
        ```

    === "Octave"

        ```matlab title="problema_5_81.m"
        --8<-- "src/course/respuestas/cap05/problemas/problema_5_81.m"
        ```

</div>

## Sección 5.10

<div class="problema" id="p5-82" markdown>

**5.82** — bit menos significativo = 0.25 V; pesos del MSB al LSB = 4, 2, 1, 0.5, 0.25 V

La salida máxima corresponde a 11111 = 31 escalones: 7.75/31 por escalón.

??? note "Desarrollo del problema 5.82"

    --8<-- "src/course/respuestas/cap05/desarrollo/problema_5_82.md"

??? example "Código del problema 5.82"

    === "Python"

        ```python title="problema_5_82.py"
        --8<-- "src/course/respuestas/cap05/problemas/problema_5_82.py"
        ```

    === "Octave"

        ```matlab title="problema_5_82.m"
        --8<-- "src/course/respuestas/cap05/problemas/problema_5_82.m"
        ```

</div>

<div class="problema" id="p5-83" markdown>

[![Esquema del problema 5.83](img/cap05/esquema-problema-5-83.png){ align=right width="160" loading="lazy" }](img/cap05/esquema-problema-5-83.png)

**5.83** — diseño = sumador inversor con Rf = 10 kΩ y entradas de 10, 20, 40, 80, 160 y 320 kΩ; bits de 0 o 1 V; a) palabra V1…V6 = 100110; b) −Vo = 0.8438 V; c) −Vo máx = 1.969 V

−Vo = V1 + V2/2 + V3/4 + V4/8 + V5/16 + V6/32. *Nota: Con otra escala (otro Rf o bits de otra tensión) cambian las palabras y los valores.*

??? note "Desarrollo del problema 5.83"

    --8<-- "src/course/respuestas/cap05/desarrollo/problema_5_83.md"

??? example "Código del problema 5.83"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap05/problemas/problema_5_83.cir"
        ```

    === "Python"

        ```python title="problema_5_83.py"
        --8<-- "src/course/respuestas/cap05/problemas/problema_5_83.py"
        ```

    === "Octave"

        ```matlab title="problema_5_83.m"
        --8<-- "src/course/respuestas/cap05/problemas/problema_5_83.m"
        ```

</div>

<div class="problema" id="p5-84" markdown>

[![Figura 5.103 del libro](img/cap05/fig-5-103.png){ align=right width="160" loading="lazy" }](img/cap05/fig-5-103.png)

**5.84** — a) −Vo (figura) = $\dfrac{R_f}{R}\left(\dfrac{V_1}{2}+\dfrac{21V_2}{85}+\dfrac{10V_3}{85}+\dfrac{4V_4}{85}\right)$; b) −Vo 1011, figura = 0.7976 V; b) −Vo 0101, figura = 0.3529 V; b) −Vo 1011, con 2R al final = 0.825 V; b) −Vo 0101, con 2R al final = 0.375 V

Superposición: cada bit por separado, con la entrada inversora a 0 V; reducción serie-paralelo de la escalera. *Nota: La fórmula de pesos 1/2, 1/4, 1/8, 1/16 sólo vale si el último resistor a tierra es 2R; con el R de la figura los pesos son los de a). La palabra de b) se imprime con seis bits [0101]: se toma la de cuatro.*

??? note "Desarrollo del problema 5.84"

    --8<-- "src/course/respuestas/cap05/desarrollo/problema_5_84.md"

??? example "Código del problema 5.84"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap05/problemas/problema_5_84.cir"
        ```

    === "Python"

        ```python title="problema_5_84.py"
        --8<-- "src/course/respuestas/cap05/problemas/problema_5_84.py"
        ```

    === "Octave"

        ```matlab title="problema_5_84.m"
        --8<-- "src/course/respuestas/cap05/problemas/problema_5_84.m"
        ```

</div>

<div class="problema" id="p5-85" markdown>

[![Figura 5.104 del libro](img/cap05/fig-5-104.png){ align=right width="160" loading="lazy" }](img/cap05/fig-5-104.png)

**5.85** — R = 160 kΩ

vo² /10k = 10 mW da vo = 10 V; 1 + R/40k = 5.

??? note "Desarrollo del problema 5.85"

    --8<-- "src/course/respuestas/cap05/desarrollo/problema_5_85.md"

??? example "Código del problema 5.85"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap05/problemas/problema_5_85.cir"
        ```

    === "Python"

        ```python title="problema_5_85.py"
        --8<-- "src/course/respuestas/cap05/problemas/problema_5_85.py"
        ```

    === "Octave"

        ```matlab title="problema_5_85.m"
        --8<-- "src/course/respuestas/cap05/problemas/problema_5_85.m"
        ```

</div>

<div class="problema" id="p5-86" markdown>

**5.86** — a) vo = −3.2 V; b) vo = 1.8 V

vo = 200(v2 − v1).

??? note "Desarrollo del problema 5.86"

    --8<-- "src/course/respuestas/cap05/desarrollo/problema_5_86.md"

??? example "Código del problema 5.86"

    === "Python"

        ```python title="problema_5_86.py"
        --8<-- "src/course/respuestas/cap05/problemas/problema_5_86.py"
        ```

    === "Octave"

        ```matlab title="problema_5_86.m"
        --8<-- "src/course/respuestas/cap05/problemas/problema_5_86.m"
        ```

</div>

<div class="problema" id="p5-87" markdown>

[![Figura 5.105 del libro](img/cap05/fig-5-105.png){ align=right width="160" loading="lazy" }](img/cap05/fig-5-105.png)

**5.87** — vo = $\left(1+\dfrac{R_4}{R_3}\right)v_2-\dfrac{R_4}{R_3}\left(1+\dfrac{R_2}{R_1}\right)v_1$; como restador = $\dfrac{R_4}{R_3}=\dfrac{R_1}{R_2}$, que da $v_o=\left(1+\dfrac{R_1}{R_2}\right)(v_2-v_1)$

vo1 = (1 + R2/R1)v1; la segunda etapa es un amplificador de diferencia con vp = v2.

??? note "Desarrollo del problema 5.87"

    --8<-- "src/course/respuestas/cap05/desarrollo/problema_5_87.md"

??? example "Código del problema 5.87"

    === "Python"

        ```python title="problema_5_87.py"
        --8<-- "src/course/respuestas/cap05/problemas/problema_5_87.py"
        ```

    === "Octave"

        ```matlab title="problema_5_87.m"
        --8<-- "src/course/respuestas/cap05/problemas/problema_5_87.m"
        ```

</div>

<div class="problema" id="p5-88" markdown>

[![Figura 5.106 del libro](img/cap05/fig-5-106.png){ align=right width="160" loading="lazy" }](img/cap05/fig-5-106.png)

**5.88** — vo/vi = 14.67

Las entradas no cargan el puente: vT = 0.6vi, vB = (2/3)vi; vo = (500/25)(1 + 2·10/2)(vB − vT).

??? note "Desarrollo del problema 5.88"

    --8<-- "src/course/respuestas/cap05/desarrollo/problema_5_88.md"

??? example "Código del problema 5.88"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap05/problemas/problema_5_88.cir"
        ```

    === "Python"

        ```python title="problema_5_88.py"
        --8<-- "src/course/respuestas/cap05/problemas/problema_5_88.py"
        ```

    === "Octave"

        ```matlab title="problema_5_88.m"
        --8<-- "src/course/respuestas/cap05/problemas/problema_5_88.m"
        ```

</div>

## Mayor extensión

<div class="problema" id="p5-89" markdown>

[![Esquema del problema 5.89](img/cap05/esquema-problema-5-89.png){ align=right width="160" loading="lazy" }](img/cap05/esquema-problema-5-89.png)

**5.89** — etapa 1 = inversor de vs con 10 kΩ y 120 kΩ: va = −12vs; etapa 2 = sumador inversor con Rf = 10 kΩ; va por 10 kΩ y la batería de 6 V por 6 kΩ

vo = −(va + 10/6 · 6) = 12vs − 10. *Nota: Diseño posible, comprobado en la prueba; hay otros.*

??? note "Desarrollo del problema 5.89"

    --8<-- "src/course/respuestas/cap05/desarrollo/problema_5_89.md"

??? example "Código del problema 5.89"

    === "Python"

        ```python title="problema_5_89.py"
        --8<-- "src/course/respuestas/cap05/problemas/problema_5_89.py"
        ```

    === "Octave"

        ```matlab title="problema_5_89.m"
        --8<-- "src/course/respuestas/cap05/problemas/problema_5_89.m"
        ```

</div>

<div class="problema" id="p5-90" markdown>

[![Figura 5.107 del libro](img/cap05/fig-5-107.png){ align=right width="160" loading="lazy" }](img/cap05/fig-5-107.png)

**5.90** — io/is = 5

vA = vB; LCK en B (vo = 3vB) y en A: is = vB/5k − 2vB/20k.

??? note "Desarrollo del problema 5.90"

    --8<-- "src/course/respuestas/cap05/desarrollo/problema_5_90.md"

??? example "Código del problema 5.90"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap05/problemas/problema_5_90.cir"
        ```

    === "Python"

        ```python title="problema_5_90.py"
        --8<-- "src/course/respuestas/cap05/problemas/problema_5_90.py"
        ```

    === "Octave"

        ```matlab title="problema_5_90.m"
        --8<-- "src/course/respuestas/cap05/problemas/problema_5_90.m"
        ```

</div>

<div class="problema" id="p5-91" markdown>

[![Figura 5.108 del libro](img/cap05/fig-5-108.png){ align=right width="160" loading="lazy" }](img/cap05/fig-5-108.png)

**5.91** — io/is = 9

vo = vA; LCK en A y en C: io = is(1 + R1/R2).

??? note "Desarrollo del problema 5.91"

    --8<-- "src/course/respuestas/cap05/desarrollo/problema_5_91.md"

??? example "Código del problema 5.91"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap05/problemas/problema_5_91.cir"
        ```

    === "Python"

        ```python title="problema_5_91.py"
        --8<-- "src/course/respuestas/cap05/problemas/problema_5_91.py"
        ```

    === "Octave"

        ```matlab title="problema_5_91.m"
        --8<-- "src/course/respuestas/cap05/problemas/problema_5_91.m"
        ```

</div>

<div class="problema" id="p5-92" markdown>

[![Figura 5.109 del libro](img/cap05/fig-5-109.png){ align=right width="160" loading="lazy" }](img/cap05/fig-5-109.png)

**5.92** — vo/vi = 5.5

vo = vo1 − vo2 = 3vi − (−2.5vi); RL no influye.

??? note "Desarrollo del problema 5.92"

    --8<-- "src/course/respuestas/cap05/desarrollo/problema_5_92.md"

??? example "Código del problema 5.92"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap05/problemas/problema_5_92.cir"
        ```

    === "Python"

        ```python title="problema_5_92.py"
        --8<-- "src/course/respuestas/cap05/problemas/problema_5_92.py"
        ```

    === "Octave"

        ```matlab title="problema_5_92.m"
        --8<-- "src/course/respuestas/cap05/problemas/problema_5_92.m"
        ```

</div>

<div class="problema" id="p5-93" markdown>

[![Figura 5.110 del libro](img/cap05/fig-5-110.png){ align=right width="160" loading="lazy" }](img/cap05/fig-5-110.png)

**5.93** — A = $-\dfrac{1}{R_2}$ S; iL en general = $\dfrac{R_3v_i/R_1}{R_L\left(R_3/R_1-R_4/R_2\right)-R_4}$

vn = vB = iL·RL; LCK en la entrada inversora y en B. iL no depende de RL si R3/R1 = R4/R2, y entonces iL = −vi/R2. *Nota: La condición que anula RL es R1R4 = R2R3; la impresa, R1R2 = R3R4, no la anula salvo que además R2 = R4. Se da A con la condición correcta.*

??? note "Desarrollo del problema 5.93"

    --8<-- "src/course/respuestas/cap05/desarrollo/problema_5_93.md"

??? example "Código del problema 5.93"

    === "Python"

        ```python title="problema_5_93.py"
        --8<-- "src/course/respuestas/cap05/problemas/problema_5_93.py"
        ```

    === "Octave"

        ```matlab title="problema_5_93.m"
        --8<-- "src/course/respuestas/cap05/problemas/problema_5_93.m"
        ```

</div>
