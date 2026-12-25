# Respuestas del capítulo 11: Análisis de potencia de ca

Respuestas de todos los problemas de fin de capítulo, calculadas con las soluciones de
`src/course/respuestas/cap11/soluciones_cap11.py` y verificadas por sus pruebas.
No provienen del apéndice de respuestas del libro.
Las magnitudes van en unidades del SI y los fasores en forma polar (módulo∠ángulo).
La caja «Código del problema» de cada problema trae su planteo en ngspice (si tiene un circuito), Python
y Octave: tres programas sueltos, que se pueden copiar y correr por separado, y que las pruebas comparan
con estas respuestas.
Los problemas desarrollados tienen además la caja «Desarrollo del problema», con el planteo, las
ecuaciones, la solución y su verificación.

## Sección 11.2

<div class="problema" id="p11-1" markdown>

**11.1** — p(t) = $800 + 1600\cos(100t + 60^\circ)$ W; P = 800 W

i = 20 cos(50t + 60°); p = vi = ½VmIm[cos(θv − θi) + cos(2ωt + θv + θi)].

??? note "Desarrollo del problema 11.1"

    --8<-- "src/course/respuestas/cap11/desarrollo/problema_11_1.md"

??? example "Código del problema 11.1"

    === "Python"

        ```python title="problema_11_1.py"
        --8<-- "src/course/respuestas/cap11/problemas/problema_11_1.py"
        ```

    === "Octave"

        ```matlab title="problema_11_1.m"
        --8<-- "src/course/respuestas/cap11/problemas/problema_11_1.m"
        ```

</div>

<div class="problema" id="p11-2" markdown>

[![Figura 11.35 del libro](img/cap11/fig-11-35.png){ align=right width="160" loading="lazy" }](img/cap11/fig-11-35.png)

**11.2** — P fuente, entregada = 2.647 W; P 5 Ω = 2.647 W; P inductor = 0 W; P capacitor = 0 W

Nodal con fasores de pico; P = ½Re(VI∗) en cada elemento; L y C no absorben potencia promedio.

??? note "Desarrollo del problema 11.2"

    --8<-- "src/course/respuestas/cap11/desarrollo/problema_11_2.md"

??? example "Código del problema 11.2"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap11/problemas/problema_11_2.cir"
        ```

    === "Python"

        ```python title="problema_11_2.py"
        --8<-- "src/course/respuestas/cap11/problemas/problema_11_2.py"
        ```

    === "Octave"

        ```matlab title="problema_11_2.m"
        --8<-- "src/course/respuestas/cap11/problemas/problema_11_2.m"
        ```

</div>

<div class="problema" id="p11-3" markdown>

[![Esquema del problema 11.3](img/cap11/esquema-problema-11-3.png){ align=right width="160" loading="lazy" }](img/cap11/esquema-problema-11-3.png)

**11.3** — P = 13.33 W

P = ½Re(V I∗) con I = V/Z; sólo el resistor consume: ½·40²/60.

??? note "Desarrollo del problema 11.3"

    --8<-- "src/course/respuestas/cap11/desarrollo/problema_11_3.md"

??? example "Código del problema 11.3"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap11/problemas/problema_11_3.cir"
        ```

    === "Python"

        ```python title="problema_11_3.py"
        --8<-- "src/course/respuestas/cap11/problemas/problema_11_3.py"
        ```

    === "Octave"

        ```matlab title="problema_11_3.m"
        --8<-- "src/course/respuestas/cap11/problemas/problema_11_3.m"
        ```

</div>

<div class="problema" id="p11-4" markdown>

[![Figura 11.36 del libro](img/cap11/fig-11-36.png){ align=right width="160" loading="lazy" }](img/cap11/fig-11-36.png)

**11.4** — P 5 Ω = 14.85 W; P 8 Ω = 5.59 W; P fuente, entregada = 20.44 W

Nodal en b con fasores de pico; P = ½|I|²R; la fuente entrega la suma (conservación).

??? note "Desarrollo del problema 11.4"

    --8<-- "src/course/respuestas/cap11/desarrollo/problema_11_4.md"

??? example "Código del problema 11.4"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap11/problemas/problema_11_4.cir"
        ```

    === "Python"

        ```python title="problema_11_4.py"
        --8<-- "src/course/respuestas/cap11/problemas/problema_11_4.py"
        ```

    === "Octave"

        ```matlab title="problema_11_4.m"
        --8<-- "src/course/respuestas/cap11/problemas/problema_11_4.m"
        ```

</div>

<div class="problema" id="p11-5" markdown>

[![Figura 11.37 del libro](img/cap11/fig-11-37.png){ align=right width="160" loading="lazy" }](img/cap11/fig-11-37.png)

**11.5** — P 1 Ω = 1.416 W; P 3 H = 0 W; P 2 Ω = 5.097 W; P 0.25 F = 0 W

A ω = 2: j6 Ω y −j2 Ω; nodal con fasores de pico, P = ½|I|²R.

??? note "Desarrollo del problema 11.5"

    --8<-- "src/course/respuestas/cap11/desarrollo/problema_11_5.md"

??? example "Código del problema 11.5"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap11/problemas/problema_11_5.cir"
        ```

    === "Python"

        ```python title="problema_11_5.py"
        --8<-- "src/course/respuestas/cap11/problemas/problema_11_5.py"
        ```

    === "Octave"

        ```matlab title="problema_11_5.m"
        --8<-- "src/course/respuestas/cap11/problemas/problema_11_5.m"
        ```

</div>

<div class="problema" id="p11-6" markdown>

[![Figura 11.38 del libro](img/cap11/fig-11-38.png){ align=right width="160" loading="lazy" }](img/cap11/fig-11-38.png)

**11.6** — P 50 Ω = 276.9 W

MNA con fasores de pico (−j25 Ω, j20 Ω); P = ½|Ix|²·50.

??? note "Desarrollo del problema 11.6"

    --8<-- "src/course/respuestas/cap11/desarrollo/problema_11_6.md"

??? example "Código del problema 11.6"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap11/problemas/problema_11_6.cir"
        ```

    === "Python"

        ```python title="problema_11_6.py"
        --8<-- "src/course/respuestas/cap11/problemas/problema_11_6.py"
        ```

    === "Octave"

        ```matlab title="problema_11_6.m"
        --8<-- "src/course/respuestas/cap11/problemas/problema_11_6.m"
        ```

</div>

<div class="problema" id="p11-7" markdown>

[![Figura 11.39 del libro](img/cap11/fig-11-39.png){ align=right width="160" loading="lazy" }](img/cap11/fig-11-39.png)

**11.7** — P 10 Ω = 160 W

Io = (8∠20° − 0.1Vo)/4; nodal en c y d con fasores de pico; P = ½|Vo|²/10. *Nota: La fuente 8Io se escribe como 8·(Va − Vb)/4, la corriente del 4 Ω.*

??? note "Desarrollo del problema 11.7"

    --8<-- "src/course/respuestas/cap11/desarrollo/problema_11_7.md"

??? example "Código del problema 11.7"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap11/problemas/problema_11_7.cir"
        ```

    === "Python"

        ```python title="problema_11_7.py"
        --8<-- "src/course/respuestas/cap11/problemas/problema_11_7.py"
        ```

    === "Octave"

        ```matlab title="problema_11_7.m"
        --8<-- "src/course/respuestas/cap11/problemas/problema_11_7.m"
        ```

</div>

<div class="problema" id="p11-8" markdown>

[![Figura 11.40 del libro](img/cap11/fig-11-40.png){ align=right width="160" loading="lazy" }](img/cap11/fig-11-40.png)

**11.8** — P 40 Ω = 43.78 W

Nodal en a y b con Io = (Va − Vb)/(−j20); P = ½|Vb|²/40.

??? note "Desarrollo del problema 11.8"

    --8<-- "src/course/respuestas/cap11/desarrollo/problema_11_8.md"

??? example "Código del problema 11.8"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap11/problemas/problema_11_8.cir"
        ```

    === "Python"

        ```python title="problema_11_8.py"
        --8<-- "src/course/respuestas/cap11/problemas/problema_11_8.py"
        ```

    === "Octave"

        ```matlab title="problema_11_8.m"
        --8<-- "src/course/respuestas/cap11/problemas/problema_11_8.m"
        ```

</div>

<div class="problema" id="p11-9" markdown>

[![Figura 11.41 del libro](img/cap11/fig-11-41.png){ align=right width="160" loading="lazy" }](img/cap11/fig-11-41.png)

**11.9** — Vo rms = 34.93∠6.37° V; P 20 kΩ = 0.04485 W

Vo = Vs[1 + (10 + j6)/(2 + j4)]; I = Vo/(20 − j12) kΩ; P = |Irms|²·20 kΩ. *Nota: Vs es eficaz, así que P = Re(Vrms Irms∗), sin el ½.*

??? note "Desarrollo del problema 11.9"

    --8<-- "src/course/respuestas/cap11/desarrollo/problema_11_9.md"

??? example "Código del problema 11.9"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap11/problemas/problema_11_9.cir"
        ```

    === "Python"

        ```python title="problema_11_9.py"
        --8<-- "src/course/respuestas/cap11/problemas/problema_11_9.py"
        ```

    === "Octave"

        ```matlab title="problema_11_9.m"
        --8<-- "src/course/respuestas/cap11/problemas/problema_11_9.m"
        ```

</div>

<div class="problema" id="p11-10" markdown>

[![Figura 11.42 del libro](img/cap11/fig-11-42.png){ align=right width="160" loading="lazy" }](img/cap11/fig-11-42.png)

**11.10** — P total resistores = 0 W

Con amplificadores ideales la salida del seguidor, la entrada − y la salida del segundo valen Vo cos ωt: ninguna R tiene tensión, P = 0 para todo R, Vo y ω. *Nota: Lectura de la figura: la R de arriba une la entrada + del segundo amplificador (que es la fuente) con su salida; la R del medio va de la salida del seguidor a la entrada −, y la de abajo de la entrada − a la salida.*

??? note "Desarrollo del problema 11.10"

    --8<-- "src/course/respuestas/cap11/desarrollo/problema_11_10.md"

??? example "Código del problema 11.10"

    === "Python"

        ```python title="problema_11_10.py"
        --8<-- "src/course/respuestas/cap11/problemas/problema_11_10.py"
        ```

    === "Octave"

        ```matlab title="problema_11_10.m"
        --8<-- "src/course/respuestas/cap11/problemas/problema_11_10.m"
        ```

</div>

<div class="problema" id="p11-11" markdown>

[![Figura 11.43 del libro](img/cap11/fig-11-43.png){ align=right width="160" loading="lazy" }](img/cap11/fig-11-43.png)

**11.11** — P = 0.01275 W

P = ½Im²Re(Zab), con Re(Zab) = R/(1 + ω²R²C²). *Nota: La fase de la corriente no influye; Im = 2 mA es de pico.*

??? note "Desarrollo del problema 11.11"

    --8<-- "src/course/respuestas/cap11/desarrollo/problema_11_11.md"

??? example "Código del problema 11.11"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap11/problemas/problema_11_11.cir"
        ```

    === "Python"

        ```python title="problema_11_11.py"
        --8<-- "src/course/respuestas/cap11/problemas/problema_11_11.py"
        ```

    === "Octave"

        ```matlab title="problema_11_11.m"
        --8<-- "src/course/respuestas/cap11/problemas/problema_11_11.m"
        ```

</div>

## Sección 11.3

<div class="problema" id="p11-12" markdown>

[![Figura 11.44 del libro](img/cap11/fig-11-44.png){ align=right width="160" loading="lazy" }](img/cap11/fig-11-44.png)

**11.12** — ZTh = 1.194∠−46.39° Ω; ZL = 1.194∠46.39° Ω; Pmáx = 248.6 W

Thévenin en los bornes de la carga (fasores de pico); ZL = ZTh∗, Pmáx = |VTh|²/(8RTh).

??? note "Desarrollo del problema 11.12"

    --8<-- "src/course/respuestas/cap11/desarrollo/problema_11_12.md"

??? example "Código del problema 11.12"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap11/problemas/problema_11_12.cir"
        ```

    === "Python"

        ```python title="problema_11_12.py"
        --8<-- "src/course/respuestas/cap11/problemas/problema_11_12.py"
        ```

    === "Octave"

        ```matlab title="problema_11_12.m"
        --8<-- "src/course/respuestas/cap11/problemas/problema_11_12.m"
        ```

</div>

<div class="problema" id="p11-13" markdown>

**11.13** — ZL = 134.2∠−26.57° Ω; Pmáx = 12.6 W

ZL = ZTh∗; Pmáx = |VTh|²/(8RTh) con VTh de pico.

??? note "Desarrollo del problema 11.13"

    --8<-- "src/course/respuestas/cap11/desarrollo/problema_11_13.md"

??? example "Código del problema 11.13"

    === "Python"

        ```python title="problema_11_13.py"
        --8<-- "src/course/respuestas/cap11/problemas/problema_11_13.py"
        ```

    === "Octave"

        ```matlab title="problema_11_13.m"
        --8<-- "src/course/respuestas/cap11/problemas/problema_11_13.m"
        ```

</div>

<div class="problema" id="p11-14" markdown>

[![Figura 11.45 del libro](img/cap11/fig-11-45.png){ align=right width="160" loading="lazy" }](img/cap11/fig-11-45.png)

**11.14** — ZTh = 8.014∠−2.33° Ω; ZL = 8.014∠2.33° Ω; Pmáx = 0.0351 W

Thévenin en los bornes de la carga (fasores de pico); ZL = ZTh∗, Pmáx = |VTh|²/(8RTh).

??? note "Desarrollo del problema 11.14"

    --8<-- "src/course/respuestas/cap11/desarrollo/problema_11_14.md"

??? example "Código del problema 11.14"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap11/problemas/problema_11_14.cir"
        ```

    === "Python"

        ```python title="problema_11_14.py"
        --8<-- "src/course/respuestas/cap11/problemas/problema_11_14.py"
        ```

    === "Octave"

        ```matlab title="problema_11_14.m"
        --8<-- "src/course/respuestas/cap11/problemas/problema_11_14.m"
        ```

</div>

<div class="problema" id="p11-15" markdown>

[![Figura 11.46 del libro](img/cap11/fig-11-46.png){ align=right width="160" loading="lazy" }](img/cap11/fig-11-46.png)

**11.15** — ZTh = 0.7071∠45.00° Ω; ZL = 0.7071∠−45.00° Ω; Pmáx = 90 W

Thévenin en los bornes de la carga (fasores de pico); ZL = ZTh∗, Pmáx = |VTh|²/(8RTh).

??? note "Desarrollo del problema 11.15"

    --8<-- "src/course/respuestas/cap11/desarrollo/problema_11_15.md"

??? example "Código del problema 11.15"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap11/problemas/problema_11_15.cir"
        ```

    === "Python"

        ```python title="problema_11_15.py"
        --8<-- "src/course/respuestas/cap11/problemas/problema_11_15.py"
        ```

    === "Octave"

        ```matlab title="problema_11_15.m"
        --8<-- "src/course/respuestas/cap11/problemas/problema_11_15.m"
        ```

</div>

<div class="problema" id="p11-16" markdown>

[![Figura 11.47 del libro](img/cap11/fig-11-47.png){ align=right width="160" loading="lazy" }](img/cap11/fig-11-47.png)

**11.16** — ZTh = 4.013∠65.40° Ω; ZL = 4.013∠−65.40° Ω; Pmáx = 10.57 W

Thévenin en los bornes de la carga (fasores de pico); ZL = ZTh∗, Pmáx = |VTh|²/(8RTh).

??? note "Desarrollo del problema 11.16"

    --8<-- "src/course/respuestas/cap11/desarrollo/problema_11_16.md"

??? example "Código del problema 11.16"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap11/problemas/problema_11_16.cir"
        ```

    === "Python"

        ```python title="problema_11_16.py"
        --8<-- "src/course/respuestas/cap11/problemas/problema_11_16.py"
        ```

    === "Octave"

        ```matlab title="problema_11_16.m"
        --8<-- "src/course/respuestas/cap11/problemas/problema_11_16.m"
        ```

</div>

<div class="problema" id="p11-17" markdown>

[![Figura 11.48 del libro](img/cap11/fig-11-48.png){ align=right width="160" loading="lazy" }](img/cap11/fig-11-48.png)

**11.17** — ZTh = 20 Ω; ZL = 20 Ω; Pmáx = 31.25 W

Thévenin en los bornes de la carga (fasores de pico); ZL = ZTh∗, Pmáx = |VTh|²/(8RTh).

??? note "Desarrollo del problema 11.17"

    --8<-- "src/course/respuestas/cap11/desarrollo/problema_11_17.md"

??? example "Código del problema 11.17"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap11/problemas/problema_11_17.cir"
        ```

    === "Python"

        ```python title="problema_11_17.py"
        --8<-- "src/course/respuestas/cap11/problemas/problema_11_17.py"
        ```

    === "Octave"

        ```matlab title="problema_11_17.m"
        --8<-- "src/course/respuestas/cap11/problemas/problema_11_17.m"
        ```

</div>

<div class="problema" id="p11-18" markdown>

[![Figura 11.49 del libro](img/cap11/fig-11-49.png){ align=right width="160" loading="lazy" }](img/cap11/fig-11-49.png)

**11.18** — ZTh = 23.53∠25.56° Ω; ZL = 23.53∠−25.56° Ω; Pmáx = 80.12 W

Thévenin en los bornes de la carga (fasores de pico); ZL = ZTh∗, Pmáx = |VTh|²/(8RTh). *Nota: En el centro de la figura la rama vertical de las fuentes y la horizontal de 40 Ω y 80 Ω se cruzan en línea recta: es un nodo.*

??? note "Desarrollo del problema 11.18"

    --8<-- "src/course/respuestas/cap11/desarrollo/problema_11_18.md"

??? example "Código del problema 11.18"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap11/problemas/problema_11_18.cir"
        ```

    === "Python"

        ```python title="problema_11_18.py"
        --8<-- "src/course/respuestas/cap11/problemas/problema_11_18.py"
        ```

    === "Octave"

        ```matlab title="problema_11_18.m"
        --8<-- "src/course/respuestas/cap11/problemas/problema_11_18.m"
        ```

</div>

<div class="problema" id="p11-19" markdown>

[![Figura 11.50 del libro](img/cap11/fig-11-50.png){ align=right width="160" loading="lazy" }](img/cap11/fig-11-50.png)

**11.19** — ZTh = 2.576∠−37.30° Ω; R = 2.576 Ω; Pmáx = 3.797 W

Carga sólo resistiva: R = |ZTh|; P = ½|VTh/(ZTh + R)|²·R con VTh de pico.

??? note "Desarrollo del problema 11.19"

    --8<-- "src/course/respuestas/cap11/desarrollo/problema_11_19.md"

??? example "Código del problema 11.19"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap11/problemas/problema_11_19.cir"
        ```

    === "Python"

        ```python title="problema_11_19.py"
        --8<-- "src/course/respuestas/cap11/problemas/problema_11_19.py"
        ```

    === "Octave"

        ```matlab title="problema_11_19.m"
        --8<-- "src/course/respuestas/cap11/problemas/problema_11_19.m"
        ```

</div>

<div class="problema" id="p11-20" markdown>

[![Figura 11.51 del libro](img/cap11/fig-11-51.png){ align=right width="160" loading="lazy" }](img/cap11/fig-11-51.png)

**11.20** — ZTh = 6.793∠−81.12° Ω; RL = 6.793 Ω; Pmáx = 11.38 W

Carga sólo resistiva: RL = |ZTh|; P = ½|VTh/(ZTh + RL)|²·RL con VTh de pico.

??? note "Desarrollo del problema 11.20"

    --8<-- "src/course/respuestas/cap11/desarrollo/problema_11_20.md"

??? example "Código del problema 11.20"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap11/problemas/problema_11_20.cir"
        ```

    === "Python"

        ```python title="problema_11_20.py"
        --8<-- "src/course/respuestas/cap11/problemas/problema_11_20.py"
        ```

    === "Octave"

        ```matlab title="problema_11_20.m"
        --8<-- "src/course/respuestas/cap11/problemas/problema_11_20.m"
        ```

</div>

<div class="problema" id="p11-21" markdown>

[![Figura 11.52 del libro](img/cap11/fig-11-52.png){ align=right width="160" loading="lazy" }](img/cap11/fig-11-52.png)

**11.21** — ZTh = 19.58∠5.07° Ω; R = 19.58 Ω; Pmáx = 26.47 W

Carga sólo resistiva: R = |ZTh|; P = ½|VTh/(ZTh + R)|²·R con VTh de pico.

??? note "Desarrollo del problema 11.21"

    --8<-- "src/course/respuestas/cap11/desarrollo/problema_11_21.md"

??? example "Código del problema 11.21"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap11/problemas/problema_11_21.cir"
        ```

    === "Python"

        ```python title="problema_11_21.py"
        --8<-- "src/course/respuestas/cap11/problemas/problema_11_21.py"
        ```

    === "Octave"

        ```matlab title="problema_11_21.m"
        --8<-- "src/course/respuestas/cap11/problemas/problema_11_21.m"
        ```

</div>

## Sección 11.4

<div class="problema" id="p11-22" markdown>

[![Figura 11.53 del libro](img/cap11/fig-11-53.png){ align=right width="160" loading="lazy" }](img/cap11/fig-11-53.png)

**11.22** — Irms = 2.828 A

i² = 16 sen²t tiene el mismo promedio que la senoide completa: Irms = 4/√2. *Nota: Se lee la figura como |4 sen t| (arcos de 0 a 4 A cada π s); la rectificación no cambia el rms.*

??? note "Desarrollo del problema 11.22"

    --8<-- "src/course/respuestas/cap11/desarrollo/problema_11_22.md"

??? example "Código del problema 11.22"

    === "Python"

        ```python title="problema_11_22.py"
        --8<-- "src/course/respuestas/cap11/problemas/problema_11_22.py"
        ```

    === "Octave"

        ```matlab title="problema_11_22.m"
        --8<-- "src/course/respuestas/cap11/problemas/problema_11_22.m"
        ```

</div>

<div class="problema" id="p11-23" markdown>

[![Figura 11.54 del libro](img/cap11/fig-11-54.png){ align=right width="160" loading="lazy" }](img/cap11/fig-11-54.png)

**11.23** — Vrms = 5.774 V

Vrms² = (1/3)·10²·1.

??? note "Desarrollo del problema 11.23"

    --8<-- "src/course/respuestas/cap11/desarrollo/problema_11_23.md"

??? example "Código del problema 11.23"

    === "Python"

        ```python title="problema_11_23.py"
        --8<-- "src/course/respuestas/cap11/problemas/problema_11_23.py"
        ```

    === "Octave"

        ```matlab title="problema_11_23.m"
        --8<-- "src/course/respuestas/cap11/problemas/problema_11_23.m"
        ```

</div>

<div class="problema" id="p11-24" markdown>

[![Figura 11.55 del libro](img/cap11/fig-11-55.png){ align=right width="160" loading="lazy" }](img/cap11/fig-11-55.png)

**11.24** — Vrms = 5 V

x² = 25 en todo instante: Vrms = 5.

??? note "Desarrollo del problema 11.24"

    --8<-- "src/course/respuestas/cap11/desarrollo/problema_11_24.md"

??? example "Código del problema 11.24"

    === "Python"

        ```python title="problema_11_24.py"
        --8<-- "src/course/respuestas/cap11/problemas/problema_11_24.py"
        ```

    === "Octave"

        ```matlab title="problema_11_24.m"
        --8<-- "src/course/respuestas/cap11/problemas/problema_11_24.m"
        ```

</div>

<div class="problema" id="p11-25" markdown>

[![Figura 11.56 del libro](img/cap11/fig-11-56.png){ align=right width="160" loading="lazy" }](img/cap11/fig-11-56.png)

**11.25** — Frms = 3.266

Frms² = (16 + 16 + 0)/3.

??? note "Desarrollo del problema 11.25"

    --8<-- "src/course/respuestas/cap11/desarrollo/problema_11_25.md"

??? example "Código del problema 11.25"

    === "Python"

        ```python title="problema_11_25.py"
        --8<-- "src/course/respuestas/cap11/problemas/problema_11_25.py"
        ```

    === "Octave"

        ```matlab title="problema_11_25.m"
        --8<-- "src/course/respuestas/cap11/problemas/problema_11_25.m"
        ```

</div>

<div class="problema" id="p11-26" markdown>

[![Figura 11.57 del libro](img/cap11/fig-11-57.png){ align=right width="160" loading="lazy" }](img/cap11/fig-11-57.png)

**11.26** — Vrms = 7.906 V

Vrms² = (25·2 + 100·2)/4.

??? note "Desarrollo del problema 11.26"

    --8<-- "src/course/respuestas/cap11/desarrollo/problema_11_26.md"

??? example "Código del problema 11.26"

    === "Python"

        ```python title="problema_11_26.py"
        --8<-- "src/course/respuestas/cap11/problemas/problema_11_26.py"
        ```

    === "Octave"

        ```matlab title="problema_11_26.m"
        --8<-- "src/course/respuestas/cap11/problemas/problema_11_26.m"
        ```

</div>

<div class="problema" id="p11-27" markdown>

[![Figura 11.58 del libro](img/cap11/fig-11-58.png){ align=right width="160" loading="lazy" }](img/cap11/fig-11-58.png)

**11.27** — Irms = 2.887 A

i = t en 0 < t < 5: Irms² = (1/5)∫t²dt = 25/3; Irms = 5/√3.

??? note "Desarrollo del problema 11.27"

    --8<-- "src/course/respuestas/cap11/desarrollo/problema_11_27.md"

??? example "Código del problema 11.27"

    === "Python"

        ```python title="problema_11_27.py"
        --8<-- "src/course/respuestas/cap11/problemas/problema_11_27.py"
        ```

    === "Octave"

        ```matlab title="problema_11_27.m"
        --8<-- "src/course/respuestas/cap11/problemas/problema_11_27.m"
        ```

</div>

<div class="problema" id="p11-28" markdown>

[![Figura 11.59 del libro](img/cap11/fig-11-59.png){ align=right width="160" loading="lazy" }](img/cap11/fig-11-59.png)

**11.28** — Vrms = 2.921 V; P 2 Ω = 4.267 W

v = 4t en 0 < t < 2: Vrms² = (1/5)∫16t²dt = 128/15; P = Vrms²/R.

??? note "Desarrollo del problema 11.28"

    --8<-- "src/course/respuestas/cap11/desarrollo/problema_11_28.md"

??? example "Código del problema 11.28"

    === "Python"

        ```python title="problema_11_28.py"
        --8<-- "src/course/respuestas/cap11/problemas/problema_11_28.py"
        ```

    === "Octave"

        ```matlab title="problema_11_28.m"
        --8<-- "src/course/respuestas/cap11/problemas/problema_11_28.m"
        ```

</div>

<div class="problema" id="p11-29" markdown>

[![Figura 11.60 del libro](img/cap11/fig-11-60.png){ align=right width="160" loading="lazy" }](img/cap11/fig-11-60.png)

**11.29** — Irms = 5.774 A; P 12 Ω = 400 W

Cada tramo es una recta de pendiente ±2 A/s: Irms = 10/√3; P = Irms²R.

??? note "Desarrollo del problema 11.29"

    --8<-- "src/course/respuestas/cap11/desarrollo/problema_11_29.md"

??? example "Código del problema 11.29"

    === "Python"

        ```python title="problema_11_29.py"
        --8<-- "src/course/respuestas/cap11/problemas/problema_11_29.py"
        ```

    === "Octave"

        ```matlab title="problema_11_29.m"
        --8<-- "src/course/respuestas/cap11/problemas/problema_11_29.m"
        ```

</div>

<div class="problema" id="p11-30" markdown>

[![Figura 11.61 del libro](img/cap11/fig-11-61.png){ align=right width="160" loading="lazy" }](img/cap11/fig-11-61.png)

**11.30** — Vrms = 1.08 V

Vrms² = (1/4)[∫t²dt (0 a 2) + 1·2] = (8/3 + 2)/4.

??? note "Desarrollo del problema 11.30"

    --8<-- "src/course/respuestas/cap11/desarrollo/problema_11_30.md"

??? example "Código del problema 11.30"

    === "Python"

        ```python title="problema_11_30.py"
        --8<-- "src/course/respuestas/cap11/problemas/problema_11_30.py"
        ```

    === "Octave"

        ```matlab title="problema_11_30.m"
        --8<-- "src/course/respuestas/cap11/problemas/problema_11_30.m"
        ```

</div>

<div class="problema" id="p11-31" markdown>

[![Figura 11.62 del libro](img/cap11/fig-11-62.png){ align=right width="160" loading="lazy" }](img/cap11/fig-11-62.png)

**11.31** — Vrms = 2.944 V

Vrms² = (1/2)[∫4t²dt (0 a 1) + 16] = (4/3 + 16)/2.

??? note "Desarrollo del problema 11.31"

    --8<-- "src/course/respuestas/cap11/desarrollo/problema_11_31.md"

??? example "Código del problema 11.31"

    === "Python"

        ```python title="problema_11_31.py"
        --8<-- "src/course/respuestas/cap11/problemas/problema_11_31.py"
        ```

    === "Octave"

        ```matlab title="problema_11_31.m"
        --8<-- "src/course/respuestas/cap11/problemas/problema_11_31.m"
        ```

</div>

<div class="problema" id="p11-32" markdown>

[![Figura 11.63 del libro](img/cap11/fig-11-63.png){ align=right width="160" loading="lazy" }](img/cap11/fig-11-63.png)

**11.32** — Irms = 3.162 A

Irms² = (1/2)∫100t⁴dt (0 a 1) = 10; Irms = √10.

??? note "Desarrollo del problema 11.32"

    --8<-- "src/course/respuestas/cap11/desarrollo/problema_11_32.md"

??? example "Código del problema 11.32"

    === "Python"

        ```python title="problema_11_32.py"
        --8<-- "src/course/respuestas/cap11/problemas/problema_11_32.py"
        ```

    === "Octave"

        ```matlab title="problema_11_32.m"
        --8<-- "src/course/respuestas/cap11/problemas/problema_11_32.m"
        ```

</div>

<div class="problema" id="p11-33" markdown>

[![Figura 11.64 del libro](img/cap11/fig-11-64.png){ align=right width="160" loading="lazy" }](img/cap11/fig-11-64.png)

**11.33** — Irms = 3.333 A

Irms² = (1/6)[2·∫25t²dt (0 a 1) + 25·2] = (50/3 + 50)/6.

??? note "Desarrollo del problema 11.33"

    --8<-- "src/course/respuestas/cap11/desarrollo/problema_11_33.md"

??? example "Código del problema 11.33"

    === "Python"

        ```python title="problema_11_33.py"
        --8<-- "src/course/respuestas/cap11/problemas/problema_11_33.py"
        ```

    === "Octave"

        ```matlab title="problema_11_33.m"
        --8<-- "src/course/respuestas/cap11/problemas/problema_11_33.m"
        ```

</div>

<div class="problema" id="p11-34" markdown>

[![Figura 11.65 del libro](img/cap11/fig-11-65.png){ align=right width="160" loading="lazy" }](img/cap11/fig-11-65.png)

**11.34** — Frms = 4.472

Frms² = (1/3)[∫9t²dt (0 a 2) + 36] = (24 + 36)/3 = 20.

??? note "Desarrollo del problema 11.34"

    --8<-- "src/course/respuestas/cap11/desarrollo/problema_11_34.md"

??? example "Código del problema 11.34"

    === "Python"

        ```python title="problema_11_34.py"
        --8<-- "src/course/respuestas/cap11/problemas/problema_11_34.py"
        ```

    === "Octave"

        ```matlab title="problema_11_34.m"
        --8<-- "src/course/respuestas/cap11/problemas/problema_11_34.m"
        ```

</div>

<div class="problema" id="p11-35" markdown>

[![Figura 11.66 del libro](img/cap11/fig-11-66.png){ align=right width="160" loading="lazy" }](img/cap11/fig-11-66.png)

**11.35** — Vrms = 21.6 V

Vrms² = (100 + 400 + 900 + 900 + 400 + 100)/6.

??? note "Desarrollo del problema 11.35"

    --8<-- "src/course/respuestas/cap11/desarrollo/problema_11_35.md"

??? example "Código del problema 11.35"

    === "Python"

        ```python title="problema_11_35.py"
        --8<-- "src/course/respuestas/cap11/problemas/problema_11_35.py"
        ```

    === "Octave"

        ```matlab title="problema_11_35.m"
        --8<-- "src/course/respuestas/cap11/problemas/problema_11_35.m"
        ```

</div>

<div class="problema" id="p11-36" markdown>

**11.36** — a) Irms = 10 A; b) Vrms = 4.528 V; c) Irms = 9.055 A; d) Vrms = 4.528 V

Constante y senoide de otra frecuencia (cero es otra frecuencia) se suman en cuadratura: Xrms² = X0² + Xm²/2; en d) las dos son de la misma frecuencia y forman una senoide de √41 de pico.

??? note "Desarrollo del problema 11.36"

    --8<-- "src/course/respuestas/cap11/desarrollo/problema_11_36.md"

??? example "Código del problema 11.36"

    === "Python"

        ```python title="problema_11_36.py"
        --8<-- "src/course/respuestas/cap11/problemas/problema_11_36.py"
        ```

    === "Octave"

        ```matlab title="problema_11_36.m"
        --8<-- "src/course/respuestas/cap11/problemas/problema_11_36.m"
        ```

</div>

<div class="problema" id="p11-37" markdown>

**11.37** — Irms = 9.487 A

Tres frecuencias distintas (0, 1 y 2 rad/s): Irms² = 64 + 16/2 + 36/2 = 90.

??? note "Desarrollo del problema 11.37"

    --8<-- "src/course/respuestas/cap11/desarrollo/problema_11_37.md"

??? example "Código del problema 11.37"

    === "Python"

        ```python title="problema_11_37.py"
        --8<-- "src/course/respuestas/cap11/problemas/problema_11_37.py"
        ```

    === "Octave"

        ```matlab title="problema_11_37.m"
        --8<-- "src/course/respuestas/cap11/problemas/problema_11_37.m"
        ```

</div>

## Sección 11.5

<div class="problema" id="p11-38" markdown>

[![Figura 11.67 del libro](img/cap11/fig-11-67.png){ align=right width="160" loading="lazy" }](img/cap11/fig-11-67.png)

**11.38** — a) P = 1635 W; b) Q = −913.5 VAR; c) fp = 0.873; fp es = adelantado

S = Σ Vrms²/Z∗ de cada rama; fp = P/|S|.

??? note "Desarrollo del problema 11.38"

    --8<-- "src/course/respuestas/cap11/desarrollo/problema_11_38.md"

??? example "Código del problema 11.38"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap11/problemas/problema_11_38.cir"
        ```

    === "Python"

        ```python title="problema_11_38.py"
        --8<-- "src/course/respuestas/cap11/problemas/problema_11_38.py"
        ```

    === "Octave"

        ```matlab title="problema_11_38.m"
        --8<-- "src/course/respuestas/cap11/problemas/problema_11_38.m"
        ```

</div>

<div class="problema" id="p11-39" markdown>

[![Esquema del problema 11.39](img/cap11/esquema-problema-11-39.png){ align=right width="160" loading="lazy" }](img/cap11/esquema-problema-11-39.png)

**11.39** — a) fp = 0.7593; fp es = atrasado; P = 6643 W; Q = 5694 VAR; b) C = 0.0003121 F

S = Vrms²/Z∗; el capacitor debe aportar Qc = Q: C = Q/(ωVrms²).

??? note "Desarrollo del problema 11.39"

    --8<-- "src/course/respuestas/cap11/desarrollo/problema_11_39.md"

??? example "Código del problema 11.39"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap11/problemas/problema_11_39.cir"
        ```

    === "Python"

        ```python title="problema_11_39.py"
        --8<-- "src/course/respuestas/cap11/problemas/problema_11_39.py"
        ```

    === "Octave"

        ```matlab title="problema_11_39.m"
        --8<-- "src/course/respuestas/cap11/problemas/problema_11_39.m"
        ```

</div>

<div class="problema" id="p11-40" markdown>

**11.40** — Qc = $4.303\times 10^{4}$ VAR; C = 0.002358 F

Qc = P(tan θ1 − tan θ2); C = Qc/(ωVrms²). *Nota: Se supone que el fp final sigue atrasado (el capacitor mínimo).*

??? note "Desarrollo del problema 11.40"

    --8<-- "src/course/respuestas/cap11/desarrollo/problema_11_40.md"

??? example "Código del problema 11.40"

    === "Python"

        ```python title="problema_11_40.py"
        --8<-- "src/course/respuestas/cap11/problemas/problema_11_40.py"
        ```

    === "Octave"

        ```matlab title="problema_11_40.m"
        --8<-- "src/course/respuestas/cap11/problemas/problema_11_40.m"
        ```

</div>

<div class="problema" id="p11-41" markdown>

[![Figura 11.68 del libro](img/cap11/fig-11-68.png){ align=right width="160" loading="lazy" }](img/cap11/fig-11-68.png)

**11.41** — a) Z = 7.211∠−56.31° Ω; a) fp = 0.5547; a) fp es = adelantado; b) Z = 0.4793∠21.50° Ω; b) fp = 0.9304; b) fp es = atrasado

fp = cos(∠Z): adelantado si la reactancia es capacitiva (∠Z < 0), atrasado si es inductiva.

??? note "Desarrollo del problema 11.41"

    --8<-- "src/course/respuestas/cap11/desarrollo/problema_11_41.md"

??? example "Código del problema 11.41"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap11/problemas/problema_11_41.cir"
        ```

    === "Python"

        ```python title="problema_11_41.py"
        --8<-- "src/course/respuestas/cap11/problemas/problema_11_41.py"
        ```

    === "Octave"

        ```matlab title="problema_11_41.m"
        --8<-- "src/course/respuestas/cap11/problemas/problema_11_41.m"
        ```

</div>

## Sección 11.6

<div class="problema" id="p11-42" markdown>

**11.42** — a) S = 120∠45.01° VA; b) Irms = 1.091 A; c) Z = 100.8∠45.01° Ω; d) R = 71.29 Ω; d) L = 0.1892 H

S = |S|∠cos⁻¹0.707; Irms = |S|/Vrms; Z = Vrms²/S∗; L = X/ω.

??? note "Desarrollo del problema 11.42"

    --8<-- "src/course/respuestas/cap11/desarrollo/problema_11_42.md"

??? example "Código del problema 11.42"

    === "Python"

        ```python title="problema_11_42.py"
        --8<-- "src/course/respuestas/cap11/problemas/problema_11_42.py"
        ```

    === "Octave"

        ```matlab title="problema_11_42.m"
        --8<-- "src/course/respuestas/cap11/problemas/problema_11_42.m"
        ```

</div>

<div class="problema" id="p11-43" markdown>

**11.43** — a) Vrms = 5.477 V; b) P = 3 W

Componentes de distinta frecuencia: Vrms² = 25 + 9/2 + 1/2 = 30; P = Vrms²/R.

??? note "Desarrollo del problema 11.43"

    --8<-- "src/course/respuestas/cap11/desarrollo/problema_11_43.md"

??? example "Código del problema 11.43"

    === "Python"

        ```python title="problema_11_43.py"
        --8<-- "src/course/respuestas/cap11/problemas/problema_11_43.py"
        ```

    === "Octave"

        ```matlab title="problema_11_43.m"
        --8<-- "src/course/respuestas/cap11/problemas/problema_11_43.m"
        ```

</div>

<div class="problema" id="p11-44" markdown>

[![Figura 11.69 del libro](img/cap11/fig-11-69.png){ align=right width="160" loading="lazy" }](img/cap11/fig-11-69.png)

**11.44** — S entregada = 98.77∠−11.25° VA

MNA con fasores eficaces (Vs = 100/√2, −j12.5 Ω, j120 Ω); S = Vs Is∗.

??? note "Desarrollo del problema 11.44"

    --8<-- "src/course/respuestas/cap11/desarrollo/problema_11_44.md"

??? example "Código del problema 11.44"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap11/problemas/problema_11_44.cir"
        ```

    === "Python"

        ```python title="problema_11_44.py"
        --8<-- "src/course/respuestas/cap11/problemas/problema_11_44.py"
        ```

    === "Octave"

        ```matlab title="problema_11_44.m"
        --8<-- "src/course/respuestas/cap11/problemas/problema_11_44.m"
        ```

</div>

<div class="problema" id="p11-45" markdown>

**11.45** — a) Vrms = 46.9 V; a) Irms = 1.061 A; b) P = 20 W

Rms en cuadratura; P = V0·I0 + ½VmIm cos(θv − θi), con −0.5 sen 100t = 0.5 cos(100t + 90°): la parte alterna no aporta.

??? note "Desarrollo del problema 11.45"

    --8<-- "src/course/respuestas/cap11/desarrollo/problema_11_45.md"

??? example "Código del problema 11.45"

    === "Python"

        ```python title="problema_11_45.py"
        --8<-- "src/course/respuestas/cap11/problemas/problema_11_45.py"
        ```

    === "Octave"

        ```matlab title="problema_11_45.m"
        --8<-- "src/course/respuestas/cap11/problemas/problema_11_45.m"
        ```

</div>

<div class="problema" id="p11-46" markdown>

**11.46** — a) S = 110∠−30.00° VA; a) |S| = 110 VA; a) P = 95.26 W; a) Q = −55 VAR; a) fp = 0.8660, adelantado; b) S = 1550∠15.00° VA; b) |S| = 1550 VA; b) P = 1497 W; b) Q = 401.2 VAR; b) fp = 0.9659, atrasado; c) S = 288∠15.00° VA; c) |S| = 288 VA; c) P = 278.2 W; c) Q = 74.54 VAR; c) fp = 0.9659, atrasado; d) S = 1360∠−45.00° VA; d) |S| = 1360 VA; d) P = 961.7 W; d) Q = −961.7 VAR; d) fp = 0.7071, adelantado

S = Vrms Irms∗; fp = cos(θv − θi), atrasado si la corriente atrasa (Q > 0).

??? note "Desarrollo del problema 11.46"

    --8<-- "src/course/respuestas/cap11/desarrollo/problema_11_46.md"

??? example "Código del problema 11.46"

    === "Python"

        ```python title="problema_11_46.py"
        --8<-- "src/course/respuestas/cap11/problemas/problema_11_46.py"
        ```

    === "Octave"

        ```matlab title="problema_11_46.m"
        --8<-- "src/course/respuestas/cap11/problemas/problema_11_46.m"
        ```

</div>

<div class="problema" id="p11-47" markdown>

**11.47** — a) S = 224∠60.00° VA; a) P = 112 W; a) Q = 194 VAR; b) S = 320∠−45.00° VA; b) P = 226.3 W; b) Q = −226.3 VAR; c) S = 128∠30.00° VA; c) P = 110.9 W; c) Q = 64 VAR; d) S = $1\times 10^{4}$∠45.00° VA; d) P = 7071 W; d) Q = 7071 VAR

a) y b): amplitudes de pico, S = ½VI∗; c) S = Vrms²/Z∗; d) S = Irms²Z.

??? note "Desarrollo del problema 11.47"

    --8<-- "src/course/respuestas/cap11/desarrollo/problema_11_47.md"

??? example "Código del problema 11.47"

    === "Python"

        ```python title="problema_11_47.py"
        --8<-- "src/course/respuestas/cap11/problemas/problema_11_47.py"
        ```

    === "Octave"

        ```matlab title="problema_11_47.m"
        --8<-- "src/course/respuestas/cap11/problemas/problema_11_47.m"
        ```

</div>

<div class="problema" id="p11-48" markdown>

**11.48** — a) S = 308∠−29.14° VA; b) S = 4588∠−25.84° VA; c) S = 600∠48.59° VA; d) S = 1210∠34.26° VA

S = P + jQ, con Q < 0 si es capacitiva o adelantada; b) P = |Q|/tan θ; c) P = √(S² − Q²); d) |S| = Vrms²/|Z|.

??? note "Desarrollo del problema 11.48"

    --8<-- "src/course/respuestas/cap11/desarrollo/problema_11_48.md"

??? example "Código del problema 11.48"

    === "Python"

        ```python title="problema_11_48.py"
        --8<-- "src/course/respuestas/cap11/problemas/problema_11_48.py"
        ```

    === "Octave"

        ```matlab title="problema_11_48.m"
        --8<-- "src/course/respuestas/cap11/problemas/problema_11_48.m"
        ```

</div>

<div class="problema" id="p11-49" markdown>

**11.49** — a) S = 4651∠30.68° VA; b) S = 2000∠−36.87° VA; c) S = 1352∠70.00° VA; d) S = 199.7∠56.31° VA

a) Q = P tan θ; b) Q = −√(S² − P²); c) S = Vrms Irms∗; d) S = Vrms²/Z∗.

??? note "Desarrollo del problema 11.49"

    --8<-- "src/course/respuestas/cap11/desarrollo/problema_11_49.md"

??? example "Código del problema 11.49"

    === "Python"

        ```python title="problema_11_49.py"
        --8<-- "src/course/respuestas/cap11/problemas/problema_11_49.py"
        ```

    === "Octave"

        ```matlab title="problema_11_49.m"
        --8<-- "src/course/respuestas/cap11/problemas/problema_11_49.m"
        ```

</div>

<div class="problema" id="p11-50" markdown>

**11.50** — a) Z = 38.72∠−36.87° Ω; b) Z = 17.36∠53.13° Ω; c) Z = 3.2∠60.00° Ω

Z = Vrms²/S∗ cuando se conoce la tensión; Z = S/Irms² cuando se conoce la corriente. *Nota: En c) la tensión se toma eficaz, como en toda la sección.*

??? note "Desarrollo del problema 11.50"

    --8<-- "src/course/respuestas/cap11/desarrollo/problema_11_50.md"

??? example "Código del problema 11.50"

    === "Python"

        ```python title="problema_11_50.py"
        --8<-- "src/course/respuestas/cap11/problemas/problema_11_50.py"
        ```

    === "Octave"

        ```matlab title="problema_11_50.m"
        --8<-- "src/course/respuestas/cap11/problemas/problema_11_50.m"
        ```

</div>

<div class="problema" id="p11-51" markdown>

[![Figura 11.70 del libro](img/cap11/fig-11-70.png){ align=right width="160" loading="lazy" }](img/cap11/fig-11-70.png)

**11.51** — a) fp = 0.9956; fp es = atrasado; b) P = 31.12 W; c) Q = 2.936 VAR; d) |S| = 31.26 VA; e) S = 31.26∠5.39° VA; con fasor de pico: b) P = 15.56 W; con fasor de pico: c) Q = 1.468 VAR; con fasor de pico: d) |S| = 15.63 VA; con fasor de pico: e) S = 15.63∠5.39° VA

Z = 2 + (10 − j5) ∥ (8 + j6); S = Vrms²/Z∗ = Vs Is∗. *Nota: El enunciado no indica si el fasor de la fuente es de pico o eficaz, y admite las dos lecturas. La respuesta principal lo toma eficaz, como hace el libro desde la sección 11.4 (S = VI∗); los valores marcados «con fasor de pico» lo toman de pico (S = ½VI∗), y entonces las potencias son la mitad.*

??? note "Desarrollo del problema 11.51"

    --8<-- "src/course/respuestas/cap11/desarrollo/problema_11_51.md"

??? example "Código del problema 11.51"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap11/problemas/problema_11_51.cir"
        ```

    === "Python"

        ```python title="problema_11_51.py"
        --8<-- "src/course/respuestas/cap11/problemas/problema_11_51.py"
        ```

    === "Octave"

        ```matlab title="problema_11_51.m"
        --8<-- "src/course/respuestas/cap11/problemas/problema_11_51.m"
        ```

</div>

<div class="problema" id="p11-52" markdown>

[![Figura 11.71 del libro](img/cap11/fig-11-71.png){ align=right width="160" loading="lazy" }](img/cap11/fig-11-71.png)

**11.52** — S total = 4266∠−10.12° VA; a) fp = 0.9844; fp es = adelantado; b) I rms = 35.55∠55.12° A

S = SA + SB + SC (conservación, sea cual sea la conexión); I = (S/V)∗.

??? note "Desarrollo del problema 11.52"

    --8<-- "src/course/respuestas/cap11/desarrollo/problema_11_52.md"

??? example "Código del problema 11.52"

    === "Python"

        ```python title="problema_11_52.py"
        --8<-- "src/course/respuestas/cap11/problemas/problema_11_52.py"
        ```

    === "Octave"

        ```matlab title="problema_11_52.m"
        --8<-- "src/course/respuestas/cap11/problemas/problema_11_52.m"
        ```

</div>

<div class="problema" id="p11-53" markdown>

[![Figura 11.72 del libro](img/cap11/fig-11-72.png){ align=right width="160" loading="lazy" }](img/cap11/fig-11-72.png)

**11.53** — S total = 5640∠0.20° VA; a) I rms = 47∠29.80° A; con fasor de pico: a) I = 94∠29.80° A; b) fp = 1; fp es = atrasado

S = SA + SB + SC; I = (S/V)∗. *Nota: El enunciado no indica si el fasor de la fuente es de pico o eficaz, y admite las dos lecturas. La respuesta principal lo toma eficaz, como hace el libro desde la sección 11.4 (S = VI∗); los valores marcados «con fasor de pico» lo toman de pico (S = ½VI∗), y como las cargas fijan las mismas potencias, la corriente es el doble: I = (2S/V)∗.*

??? note "Desarrollo del problema 11.53"

    --8<-- "src/course/respuestas/cap11/desarrollo/problema_11_53.md"

??? example "Código del problema 11.53"

    === "Python"

        ```python title="problema_11_53.py"
        --8<-- "src/course/respuestas/cap11/problemas/problema_11_53.py"
        ```

    === "Octave"

        ```matlab title="problema_11_53.m"
        --8<-- "src/course/respuestas/cap11/problemas/problema_11_53.m"
        ```

</div>

## Sección 11.7

<div class="problema" id="p11-54" markdown>

[![Figura 11.73 del libro](img/cap11/fig-11-73.png){ align=right width="160" loading="lazy" }](img/cap11/fig-11-73.png)

**11.54** — S fuente = 11.45∠−153.43° VA; S −j3 Ω = 7.68∠−90.00° VA; S 4 Ω = 10.24 VA; S j5 Ω = 12.8∠90.00° VA

S = V I∗ de cada elemento (absorbida, convención pasiva); la suma es cero. *Nota: El fasor sin rótulo se toma eficaz, como hace el libro desde la sección 11.4; si fuera de pico, las potencias serían la mitad.*

??? note "Desarrollo del problema 11.54"

    --8<-- "src/course/respuestas/cap11/desarrollo/problema_11_54.md"

??? example "Código del problema 11.54"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap11/problemas/problema_11_54.cir"
        ```

    === "Python"

        ```python title="problema_11_54.py"
        --8<-- "src/course/respuestas/cap11/problemas/problema_11_54.py"
        ```

    === "Octave"

        ```matlab title="problema_11_54.m"
        --8<-- "src/course/respuestas/cap11/problemas/problema_11_54.m"
        ```

</div>

<div class="problema" id="p11-55" markdown>

[![Figura 11.74 del libro](img/cap11/fig-11-74.png){ align=right width="160" loading="lazy" }](img/cap11/fig-11-74.png)

**11.55** — S 40 V = 141.4∠171.87° VA; S −j20 Ω = 250∠−90.00° VA; S 20 Ω = 290 VA; S j10 Ω = 130∠90.00° VA; S 50 V = 180.3∠146.31° VA

Nodal en b con fasores eficaces; S absorbida = V I∗ (las fuentes, negativas si entregan).

??? note "Desarrollo del problema 11.55"

    --8<-- "src/course/respuestas/cap11/desarrollo/problema_11_55.md"

??? example "Código del problema 11.55"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap11/problemas/problema_11_55.cir"
        ```

    === "Python"

        ```python title="problema_11_55.py"
        --8<-- "src/course/respuestas/cap11/problemas/problema_11_55.py"
        ```

    === "Octave"

        ```matlab title="problema_11_55.m"
        --8<-- "src/course/respuestas/cap11/problemas/problema_11_55.m"
        ```

</div>

<div class="problema" id="p11-56" markdown>

[![Figura 11.75 del libro](img/cap11/fig-11-75.png){ align=right width="160" loading="lazy" }](img/cap11/fig-11-75.png)

**11.56** — S entregada = 9.506∠17.08° VA

Z vista = 5 ∥ [3 + j4 + (−j2 ∥ 6)]; S = Irms²·Z = Va Is∗. *Nota: El fasor sin rótulo se toma eficaz, como hace el libro desde la sección 11.4; si fuera de pico, las potencias serían la mitad.*

??? note "Desarrollo del problema 11.56"

    --8<-- "src/course/respuestas/cap11/desarrollo/problema_11_56.md"

??? example "Código del problema 11.56"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap11/problemas/problema_11_56.cir"
        ```

    === "Python"

        ```python title="problema_11_56.py"
        --8<-- "src/course/respuestas/cap11/problemas/problema_11_56.py"
        ```

    === "Octave"

        ```matlab title="problema_11_56.m"
        --8<-- "src/course/respuestas/cap11/problemas/problema_11_56.m"
        ```

</div>

<div class="problema" id="p11-57" markdown>

[![Figura 11.76 del libro](img/cap11/fig-11-76.png){ align=right width="160" loading="lazy" }](img/cap11/fig-11-76.png)

**11.57** — P entregada = 50.45 W; Q entregada = −33.64 VAR; S entregada = 60.64∠−33.69° VA; con fasor de pico: P entregada = 25.23 W; con fasor de pico: Q entregada = −16.82 VAR; con fasor de pico: S entregada = 30.32∠−33.69° VA

Nodal en b, c y d; S entregada por la fuente controlada = Vd·(2Vo)∗. *Nota: El enunciado no indica si el fasor de la fuente es de pico o eficaz, y admite las dos lecturas. La respuesta principal lo toma eficaz, como hace el libro desde la sección 11.4 (S = VI∗); los valores marcados «con fasor de pico» lo toman de pico (S = ½VI∗), y entonces las potencias son la mitad.*

??? note "Desarrollo del problema 11.57"

    --8<-- "src/course/respuestas/cap11/desarrollo/problema_11_57.md"

??? example "Código del problema 11.57"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap11/problemas/problema_11_57.cir"
        ```

    === "Python"

        ```python title="problema_11_57.py"
        --8<-- "src/course/respuestas/cap11/problemas/problema_11_57.py"
        ```

    === "Octave"

        ```matlab title="problema_11_57.m"
        --8<-- "src/course/respuestas/cap11/problemas/problema_11_57.m"
        ```

</div>

<div class="problema" id="p11-58" markdown>

[![Figura 11.77 del libro](img/cap11/fig-11-77.png){ align=right width="160" loading="lazy" }](img/cap11/fig-11-77.png)

**11.58** — S 10 kΩ = 0.0512 VA

Io = 0.2/500; la fuente 20Io alimenta 4 kΩ ∥ (10 − j2) kΩ; S = Irms²·10 kΩ. *Nota: En la figura el extremo derecho del 500 Ω baja directamente a la línea inferior: Io es la corriente de cortocircuito de la fuente de 0.2 V a través del 500 Ω.*

??? note "Desarrollo del problema 11.58"

    --8<-- "src/course/respuestas/cap11/desarrollo/problema_11_58.md"

??? example "Código del problema 11.58"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap11/problemas/problema_11_58.cir"
        ```

    === "Python"

        ```python title="problema_11_58.py"
        --8<-- "src/course/respuestas/cap11/problemas/problema_11_58.py"
        ```

    === "Octave"

        ```matlab title="problema_11_58.m"
        --8<-- "src/course/respuestas/cap11/problemas/problema_11_58.m"
        ```

</div>

<div class="problema" id="p11-59" markdown>

[![Figura 11.78 del libro](img/cap11/fig-11-78.png){ align=right width="160" loading="lazy" }](img/cap11/fig-11-78.png)

**11.59** — Q inductor = 339.2 VAR; Q capacitor = −1413 VAR; con fasor de pico: Q inductor = 169.6 VAR; con fasor de pico: Q capacitor = −706.6 VAR

Nodal en b con fasores eficaces; Q = Irms²X del inductor, −Vrms²/|X| del capacitor. *Nota: El enunciado no indica si el fasor de la fuente es de pico o eficaz, y admite las dos lecturas. La respuesta principal lo toma eficaz, como hace el libro desde la sección 11.4 (S = VI∗); los valores marcados «con fasor de pico» lo toman de pico (S = ½VI∗), y entonces las potencias son la mitad.*

??? note "Desarrollo del problema 11.59"

    --8<-- "src/course/respuestas/cap11/desarrollo/problema_11_59.md"

??? example "Código del problema 11.59"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap11/problemas/problema_11_59.cir"
        ```

    === "Python"

        ```python title="problema_11_59.py"
        --8<-- "src/course/respuestas/cap11/problemas/problema_11_59.py"
        ```

    === "Octave"

        ```matlab title="problema_11_59.m"
        --8<-- "src/course/respuestas/cap11/problemas/problema_11_59.m"
        ```

</div>

<div class="problema" id="p11-60" markdown>

[![Figura 11.79 del libro](img/cap11/fig-11-79.png){ align=right width="160" loading="lazy" }](img/cap11/fig-11-79.png)

**11.60** — Vo rms = 7098∠32.29° V; fp = 0.8454; fp es = atrasado

S = S1 + S2 = Vo I∗, con I = 6∠0°: Vo = S/6.

??? note "Desarrollo del problema 11.60"

    --8<-- "src/course/respuestas/cap11/desarrollo/problema_11_60.md"

??? example "Código del problema 11.60"

    === "Python"

        ```python title="problema_11_60.py"
        --8<-- "src/course/respuestas/cap11/problemas/problema_11_60.py"
        ```

    === "Octave"

        ```matlab title="problema_11_60.m"
        --8<-- "src/course/respuestas/cap11/problemas/problema_11_60.m"
        ```

</div>

<div class="problema" id="p11-61" markdown>

[![Figura 11.80 del libro](img/cap11/fig-11-80.png){ align=right width="160" loading="lazy" }](img/cap11/fig-11-80.png)

**11.61** — Io rms = 66.2∠92.40° A; con fasor de pico: Io = 132.4∠92.40° A; S total = 6620∠−2.40° VA

La potencia compleja se conserva sea cual sea la conexión: S = Σ Sk; Io = (S/V)∗. *Nota: El enunciado no indica si el fasor de la fuente es de pico o eficaz, y admite las dos lecturas. La respuesta principal lo toma eficaz, como hace el libro desde la sección 11.4 (S = VI∗); los valores marcados «con fasor de pico» lo toman de pico (S = ½VI∗), y como las cargas fijan las mismas potencias, la corriente es el doble: I = (2S/V)∗.*

??? note "Desarrollo del problema 11.61"

    --8<-- "src/course/respuestas/cap11/desarrollo/problema_11_61.md"

??? example "Código del problema 11.61"

    === "Python"

        ```python title="problema_11_61.py"
        --8<-- "src/course/respuestas/cap11/problemas/problema_11_61.py"
        ```

    === "Octave"

        ```matlab title="problema_11_61.m"
        --8<-- "src/course/respuestas/cap11/problemas/problema_11_61.m"
        ```

</div>

<div class="problema" id="p11-62" markdown>

[![Figura 11.81 del libro](img/cap11/fig-11-81.png){ align=right width="160" loading="lazy" }](img/cap11/fig-11-81.png)

**11.62** — Vs rms = 120.1∠0.03° V

De la carga hacia la fuente: I2 = (S2/V2)∗, V1 = V2 + I2(0.3 + j0.15), I1 = (S1/V1)∗, Vs = V1 + (I1 + I2)(0.2 + j0.04). *Nota: Ángulo referido a la tensión de la carga, 120∠0° V.*

??? note "Desarrollo del problema 11.62"

    --8<-- "src/course/respuestas/cap11/desarrollo/problema_11_62.md"

??? example "Código del problema 11.62"

    === "Python"

        ```python title="problema_11_62.py"
        --8<-- "src/course/respuestas/cap11/problemas/problema_11_62.py"
        ```

    === "Octave"

        ```matlab title="problema_11_62.m"
        --8<-- "src/course/respuestas/cap11/problemas/problema_11_62.m"
        ```

</div>

<div class="problema" id="p11-63" markdown>

[![Figura 11.82 del libro](img/cap11/fig-11-82.png){ align=right width="160" loading="lazy" }](img/cap11/fig-11-82.png)

**11.63** — Io rms = 221.6∠−28.13° A; con fasor de pico: Io = 443.3∠−28.13° A

S = Σ Sk (la tercera: P = Q/tan θ = 15 kW); Io = (S/V)∗. *Nota: El enunciado no indica si el fasor de la fuente es de pico o eficaz, y admite las dos lecturas. La respuesta principal lo toma eficaz, como hace el libro desde la sección 11.4 (S = VI∗); los valores marcados «con fasor de pico» lo toman de pico (S = ½VI∗), y como las cargas fijan las mismas potencias, la corriente es el doble: I = (2S/V)∗.*

??? note "Desarrollo del problema 11.63"

    --8<-- "src/course/respuestas/cap11/desarrollo/problema_11_63.md"

??? example "Código del problema 11.63"

    === "Python"

        ```python title="problema_11_63.py"
        --8<-- "src/course/respuestas/cap11/problemas/problema_11_63.py"
        ```

    === "Octave"

        ```matlab title="problema_11_63.m"
        --8<-- "src/course/respuestas/cap11/problemas/problema_11_63.m"
        ```

</div>

<div class="problema" id="p11-64" markdown>

[![Figura 11.83 del libro](img/cap11/fig-11-83.png){ align=right width="160" loading="lazy" }](img/cap11/fig-11-83.png)

**11.64** — Is rms = 19.19∠−147.69° A

Conservación: S(Is) + S(Vs) = S(carga) = Vrms²/Z∗; Is = [(Scarga − SVs)/V]∗. *Nota: Adelantada se lee como Q entregada negativa: SVs = 2500 − j400 VA. El fasor sin rótulo se toma eficaz, como hace el libro desde la sección 11.4; si fuera de pico, las potencias serían la mitad.*

??? note "Desarrollo del problema 11.64"

    --8<-- "src/course/respuestas/cap11/desarrollo/problema_11_64.md"

??? example "Código del problema 11.64"

    === "Python"

        ```python title="problema_11_64.py"
        --8<-- "src/course/respuestas/cap11/problemas/problema_11_64.py"
        ```

    === "Octave"

        ```matlab title="problema_11_64.m"
        --8<-- "src/course/respuestas/cap11/problemas/problema_11_64.m"
        ```

</div>

<div class="problema" id="p11-65" markdown>

[![Figura 11.84 del libro](img/cap11/fig-11-84.png){ align=right width="160" loading="lazy" }](img/cap11/fig-11-84.png)

**11.65** — P 50 kΩ = $8\times 10^{-5}$ W

ωRC = 1: Vb = Vs/(1 + j), el seguidor la copia; P = Vrms²/50 kΩ con Vs rms = 4/√2.

??? note "Desarrollo del problema 11.65"

    --8<-- "src/course/respuestas/cap11/desarrollo/problema_11_65.md"

??? example "Código del problema 11.65"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap11/problemas/problema_11_65.cir"
        ```

    === "Python"

        ```python title="problema_11_65.py"
        --8<-- "src/course/respuestas/cap11/problemas/problema_11_65.py"
        ```

    === "Octave"

        ```matlab title="problema_11_65.m"
        --8<-- "src/course/respuestas/cap11/problemas/problema_11_65.m"
        ```

</div>

<div class="problema" id="p11-66" markdown>

[![Figura 11.85 del libro](img/cap11/fig-11-85.png){ align=right width="160" loading="lazy" }](img/cap11/fig-11-85.png)

**11.66** — P 6 kΩ = 0.00192 W

Vo = −Vs(2 + j4)/(4 + j3); I = Vo/(6 − j2) kΩ; P = Irms²·6 kΩ. *Nota: El fasor sin rótulo se toma eficaz, como hace el libro desde la sección 11.4; si fuera de pico, las potencias serían la mitad.*

??? note "Desarrollo del problema 11.66"

    --8<-- "src/course/respuestas/cap11/desarrollo/problema_11_66.md"

??? example "Código del problema 11.66"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap11/problemas/problema_11_66.cir"
        ```

    === "Python"

        ```python title="problema_11_66.py"
        --8<-- "src/course/respuestas/cap11/problemas/problema_11_66.py"
        ```

    === "Octave"

        ```matlab title="problema_11_66.m"
        --8<-- "src/course/respuestas/cap11/problemas/problema_11_66.m"
        ```

</div>

<div class="problema" id="p11-67" markdown>

[![Figura 11.86 del libro](img/cap11/fig-11-86.png){ align=right width="160" loading="lazy" }](img/cap11/fig-11-86.png)

**11.67** — a) S fuente = 0.018∠36.87° VA; b) P 12 Ω = 0.003 W

Vs = (0.6/√2)∠−70° V rms; la entrada − es tierra virtual: I = Vs/(8 + j6), Vo = −I·(10 ∥ −j5); S = Vs I∗, P = Vo²/12.

??? note "Desarrollo del problema 11.67"

    --8<-- "src/course/respuestas/cap11/desarrollo/problema_11_67.md"

??? example "Código del problema 11.67"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap11/problemas/problema_11_67.cir"
        ```

    === "Python"

        ```python title="problema_11_67.py"
        --8<-- "src/course/respuestas/cap11/problemas/problema_11_67.py"
        ```

    === "Octave"

        ```matlab title="problema_11_67.m"
        --8<-- "src/course/respuestas/cap11/problemas/problema_11_67.m"
        ```

</div>

<div class="problema" id="p11-68" markdown>

[![Figura 11.87 del libro](img/cap11/fig-11-87.png){ align=right width="160" loading="lazy" }](img/cap11/fig-11-87.png)

**11.68** — S = $\tfrac{1}{2}I_o^2\,[R + j(\omega L - 1/\omega C)]$ VA

S = ½Io²·Z con Z = R + jωL + 1/(jωC) (Io de pico).

??? note "Desarrollo del problema 11.68"

    --8<-- "src/course/respuestas/cap11/desarrollo/problema_11_68.md"

??? example "Código del problema 11.68"

    === "Python"

        ```python title="problema_11_68.py"
        --8<-- "src/course/respuestas/cap11/problemas/problema_11_68.py"
        ```

    === "Octave"

        ```matlab title="problema_11_68.m"
        --8<-- "src/course/respuestas/cap11/problemas/problema_11_68.m"
        ```

</div>

## Sección 11.8

<div class="problema" id="p11-69" markdown>

[![Figura 11.88 del libro](img/cap11/fig-11-88.png){ align=right width="160" loading="lazy" }](img/cap11/fig-11-88.png)

**11.69** — a) fp = 0.6402; fp es = atrasado; b) P = 590.2 W; c) C = 0.0001305 F

S = Vrms²/Z∗; el capacitor aporta Qc = Q: C = Q/(ωVrms²).

??? note "Desarrollo del problema 11.69"

    --8<-- "src/course/respuestas/cap11/desarrollo/problema_11_69.md"

??? example "Código del problema 11.69"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap11/problemas/problema_11_69.cir"
        ```

    === "Python"

        ```python title="problema_11_69.py"
        --8<-- "src/course/respuestas/cap11/problemas/problema_11_69.py"
        ```

    === "Octave"

        ```matlab title="problema_11_69.m"
        --8<-- "src/course/respuestas/cap11/problemas/problema_11_69.m"
        ```

</div>

<div class="problema" id="p11-70" markdown>

**11.70** — Qc = 528 VAR; C = $3.472\times 10^{-5}$ F

Q = |S| sen θ = 528 VAR; C = Q/(ωVrms²).

??? note "Desarrollo del problema 11.70"

    --8<-- "src/course/respuestas/cap11/desarrollo/problema_11_70.md"

??? example "Código del problema 11.70"

    === "Python"

        ```python title="problema_11_70.py"
        --8<-- "src/course/respuestas/cap11/problemas/problema_11_70.py"
        ```

    === "Octave"

        ```matlab title="problema_11_70.m"
        --8<-- "src/course/respuestas/cap11/problemas/problema_11_70.m"
        ```

</div>

<div class="problema" id="p11-71" markdown>

[![Esquema del problema 11.71](img/cap11/esquema-problema-11-71.png){ align=right width="160" loading="lazy" }](img/cap11/esquema-problema-11-71.png)

**11.71** — S total = $2.87\times 10^{5}$∠2.00° VA; a) Zeq = 0.05018∠2.00° Ω; b) fp = 0.9994; fp es = atrasado; c) I rms = 2392∠−2.00° A

S = Σ Sk (la primera: P = Q/tan θ); Zeq = Vrms²/S∗; I = (S/V)∗.

??? note "Desarrollo del problema 11.71"

    --8<-- "src/course/respuestas/cap11/desarrollo/problema_11_71.md"

??? example "Código del problema 11.71"

    === "Python"

        ```python title="problema_11_71.py"
        --8<-- "src/course/respuestas/cap11/problemas/problema_11_71.py"
        ```

    === "Octave"

        ```matlab title="problema_11_71.m"
        --8<-- "src/course/respuestas/cap11/problemas/problema_11_71.m"
        ```

</div>

<div class="problema" id="p11-72" markdown>

[![Esquema del problema 11.72](img/cap11/esquema-problema-11-72.png){ align=right width="160" loading="lazy" }](img/cap11/esquema-problema-11-72.png)

**11.72** — a) S2 = 948.5∠18.41° VA; a) fp2 = 0.9488; fp2 es = atrasado; b) Qc = 637.6 VAR; b) C = 0.0001175 F

S2 = S − S1; para fp 0.9 atrasado el elemento en paralelo es un capacitor con Qc = P(tan θ1 − tan θ2), C = Qc/(ωVrms²).

??? note "Desarrollo del problema 11.72"

    --8<-- "src/course/respuestas/cap11/desarrollo/problema_11_72.md"

??? example "Código del problema 11.72"

    === "Python"

        ```python title="problema_11_72.py"
        --8<-- "src/course/respuestas/cap11/problemas/problema_11_72.py"
        ```

    === "Octave"

        ```matlab title="problema_11_72.m"
        --8<-- "src/course/respuestas/cap11/problemas/problema_11_72.m"
        ```

</div>

<div class="problema" id="p11-73" markdown>

**11.73** — a) |S| = $1.221\times 10^{4}$ VA; b) I rms = 50.86 A; c) Qc = 4083 VAR; c) C = 0.000188 F; d) I rms = 43.4 A

S = 10 + j7 kVA; Qc = 7 kVAR − P tan(cos⁻¹0.96); C = Qc/(ωVrms²); I = |S|/Vrms.

??? note "Desarrollo del problema 11.73"

    --8<-- "src/course/respuestas/cap11/desarrollo/problema_11_73.md"

??? example "Código del problema 11.73"

    === "Python"

        ```python title="problema_11_73.py"
        --8<-- "src/course/respuestas/cap11/problemas/problema_11_73.py"
        ```

    === "Octave"

        ```matlab title="problema_11_73.m"
        --8<-- "src/course/respuestas/cap11/problemas/problema_11_73.m"
        ```

</div>

<div class="problema" id="p11-74" markdown>

[![Figura 11.89 del libro](img/cap11/fig-11-89.png){ align=right width="160" loading="lazy" }](img/cap11/fig-11-89.png)

**11.74** — a) fp = 0.8992; fp es = atrasado; b) C = 0.005738 F

S = S1 + S2; fp = P/|S|; C = Q/(ωVrms²).

??? note "Desarrollo del problema 11.74"

    --8<-- "src/course/respuestas/cap11/desarrollo/problema_11_74.md"

??? example "Código del problema 11.74"

    === "Python"

        ```python title="problema_11_74.py"
        --8<-- "src/course/respuestas/cap11/problemas/problema_11_74.py"
        ```

    === "Octave"

        ```matlab title="problema_11_74.m"
        --8<-- "src/course/respuestas/cap11/problemas/problema_11_74.m"
        ```

</div>

<div class="problema" id="p11-75" markdown>

[![Figura 11.90 del libro](img/cap11/fig-11-90.png){ align=right width="160" loading="lazy" }](img/cap11/fig-11-90.png)

**11.75** — a) S = 1839∠−3.57° VA; b) fp = 0.9981; fp es = adelantado

S = Σ Vrms²/Z∗; fp = P/|S|.

??? note "Desarrollo del problema 11.75"

    --8<-- "src/course/respuestas/cap11/desarrollo/problema_11_75.md"

??? example "Código del problema 11.75"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap11/problemas/problema_11_75.cir"
        ```

    === "Python"

        ```python title="problema_11_75.py"
        --8<-- "src/course/respuestas/cap11/problemas/problema_11_75.py"
        ```

    === "Octave"

        ```matlab title="problema_11_75.m"
        --8<-- "src/course/respuestas/cap11/problemas/problema_11_75.m"
        ```

</div>

## Sección 11.9

<div class="problema" id="p11-76" markdown>

[![Figura 11.91 del libro](img/cap11/fig-11-91.png){ align=right width="160" loading="lazy" }](img/cap11/fig-11-91.png)

**11.76** — P wattímetro = −18.95 W

Ibc = −3∠30° (la única salida de c es la fuente); nodal en b; P = Re(Vb Ibc∗). *Nota: El wattímetro lee Re(V I∗) con la tensión de su bobina de tensión y la corriente que entra por la marca ± de la bobina de corriente. La lectura es negativa porque la fuente de corriente entrega potencia hacia b. El fasor sin rótulo se toma eficaz, como hace el libro desde la sección 11.4; si fuera de pico, las potencias serían la mitad.*

??? note "Desarrollo del problema 11.76"

    --8<-- "src/course/respuestas/cap11/desarrollo/problema_11_76.md"

??? example "Código del problema 11.76"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap11/problemas/problema_11_76.cir"
        ```

    === "Python"

        ```python title="problema_11_76.py"
        --8<-- "src/course/respuestas/cap11/problemas/problema_11_76.py"
        ```

    === "Octave"

        ```matlab title="problema_11_76.m"
        --8<-- "src/course/respuestas/cap11/problemas/problema_11_76.m"
        ```

</div>

<div class="problema" id="p11-77" markdown>

[![Figura 11.92 del libro](img/cap11/fig-11-92.png){ align=right width="160" loading="lazy" }](img/cap11/fig-11-92.png)

**11.77** — P wattímetro = 157.7 W

Fasores eficaces (120/√2 V, j8 Ω, −j5 Ω): mide la potencia de 15 Ω ∥ −j5 Ω. *Nota: El wattímetro lee Re(V I∗) con la tensión de su bobina de tensión y la corriente que entra por la marca ± de la bobina de corriente.*

??? note "Desarrollo del problema 11.77"

    --8<-- "src/course/respuestas/cap11/desarrollo/problema_11_77.md"

??? example "Código del problema 11.77"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap11/problemas/problema_11_77.cir"
        ```

    === "Python"

        ```python title="problema_11_77.py"
        --8<-- "src/course/respuestas/cap11/problemas/problema_11_77.py"
        ```

    === "Octave"

        ```matlab title="problema_11_77.m"
        --8<-- "src/course/respuestas/cap11/problemas/problema_11_77.m"
        ```

</div>

<div class="problema" id="p11-78" markdown>

[![Figura 11.93 del libro](img/cap11/fig-11-93.png){ align=right width="160" loading="lazy" }](img/cap11/fig-11-93.png)

**11.78** — P wattímetro = 4.69 W

Fasores eficaces (j4 Ω, −j3 Ω): mide la potencia de 5 + j4 + (4 ∥ −j3) Ω. *Nota: El wattímetro lee Re(V I∗) con la tensión de su bobina de tensión y la corriente que entra por la marca ± de la bobina de corriente.*

??? note "Desarrollo del problema 11.78"

    --8<-- "src/course/respuestas/cap11/desarrollo/problema_11_78.md"

??? example "Código del problema 11.78"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap11/problemas/problema_11_78.cir"
        ```

    === "Python"

        ```python title="problema_11_78.py"
        --8<-- "src/course/respuestas/cap11/problemas/problema_11_78.py"
        ```

    === "Octave"

        ```matlab title="problema_11_78.m"
        --8<-- "src/course/respuestas/cap11/problemas/problema_11_78.m"
        ```

</div>

<div class="problema" id="p11-79" markdown>

[![Figura 11.94 del libro](img/cap11/fig-11-94.png){ align=right width="160" loading="lazy" }](img/cap11/fig-11-94.png)

**11.79** — P wattímetro = −0.05 W

MNA con fasores eficaces (j1 Ω, −j20 Ω); P = Re(Vc Ibc∗). *Nota: El wattímetro lee Re(V I∗) con la tensión de su bobina de tensión y la corriente que entra por la marca ± de la bobina de corriente. La línea vertical de la fuente 2io cruza en recto la del 10 mH: es un nodo.*

??? note "Desarrollo del problema 11.79"

    --8<-- "src/course/respuestas/cap11/desarrollo/problema_11_79.md"

??? example "Código del problema 11.79"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap11/problemas/problema_11_79.cir"
        ```

    === "Python"

        ```python title="problema_11_79.py"
        --8<-- "src/course/respuestas/cap11/problemas/problema_11_79.py"
        ```

    === "Octave"

        ```matlab title="problema_11_79.m"
        --8<-- "src/course/respuestas/cap11/problemas/problema_11_79.m"
        ```

</div>

<div class="problema" id="p11-80" markdown>

[![Figura 11.95 del libro](img/cap11/fig-11-95.png){ align=right width="160" loading="lazy" }](img/cap11/fig-11-95.png)

**11.80** — a) I rms = 17.19 A; b) P wattímetro = 1560 W

Irms = Vrms/|Z|; P = Vrms Irms fp. *Nota: 6.4 Ω se lee como el módulo de ZL; el ángulo es ±cos⁻¹0.825 = ±34.41° y no cambia la lectura.*

??? note "Desarrollo del problema 11.80"

    --8<-- "src/course/respuestas/cap11/desarrollo/problema_11_80.md"

??? example "Código del problema 11.80"

    === "Python"

        ```python title="problema_11_80.py"
        --8<-- "src/course/respuestas/cap11/problemas/problema_11_80.py"
        ```

    === "Octave"

        ```matlab title="problema_11_80.m"
        --8<-- "src/course/respuestas/cap11/problemas/problema_11_80.m"
        ```

</div>

<div class="problema" id="p11-81" markdown>

**11.81** — I rms = 5.435 A

Irms = P/(Vrms fp).

??? note "Desarrollo del problema 11.81"

    --8<-- "src/course/respuestas/cap11/desarrollo/problema_11_81.md"

??? example "Código del problema 11.81"

    === "Python"

        ```python title="problema_11_81.py"
        --8<-- "src/course/respuestas/cap11/problemas/problema_11_81.py"
        ```

    === "Octave"

        ```matlab title="problema_11_81.m"
        --8<-- "src/course/respuestas/cap11/problemas/problema_11_81.m"
        ```

</div>

<div class="problema" id="p11-82" markdown>

[![Esquema del problema 11.82](img/cap11/esquema-problema-11-82.png){ align=right width="160" loading="lazy" }](img/cap11/esquema-problema-11-82.png)

**11.82** — a) |S| = $3.422\times 10^{4}$ VA; b) Q = $1.717\times 10^{4}$ VAR; c) Qc = 2835 VAR; d) C = 0.0001306 F

S = 5 kW + 30 kVA∠cos⁻¹0.82; Qc = Q − P tan(cos⁻¹0.9); C = Qc/(ωVrms²). *Nota: El fp del motor se toma atrasado (motor de inducción).*

??? note "Desarrollo del problema 11.82"

    --8<-- "src/course/respuestas/cap11/desarrollo/problema_11_82.md"

??? example "Código del problema 11.82"

    === "Python"

        ```python title="problema_11_82.py"
        --8<-- "src/course/respuestas/cap11/problemas/problema_11_82.py"
        ```

    === "Octave"

        ```matlab title="problema_11_82.m"
        --8<-- "src/course/respuestas/cap11/problemas/problema_11_82.m"
        ```

</div>

<div class="problema" id="p11-83" markdown>

**11.83** — a) P = 688.1 W; b) |S| = 840 VA; c) Q = 481.8 VAR; d) fp = 0.8192; fp es = atrasado

S = ½V I∗ con amplitudes de pico. *Nota: Un osciloscopio muestra amplitudes: se toman de pico. Si fueran eficaces, P, S y Q se duplican.*

??? note "Desarrollo del problema 11.83"

    --8<-- "src/course/respuestas/cap11/desarrollo/problema_11_83.md"

??? example "Código del problema 11.83"

    === "Python"

        ```python title="problema_11_83.py"
        --8<-- "src/course/respuestas/cap11/problemas/problema_11_83.py"
        ```

    === "Octave"

        ```matlab title="problema_11_83.m"
        --8<-- "src/course/respuestas/cap11/problemas/problema_11_83.m"
        ```

</div>

<div class="problema" id="p11-84" markdown>

**11.84** — a) costo anual = $1.2\times 10^{5}$ USD; b) tarifa única = 0.1 USD/kWh

Costo = 30·2400 + 0.04·1.2×10⁶; la tarifa única que recauda el mismo importe es costo/energía.

??? note "Desarrollo del problema 11.84"

    --8<-- "src/course/respuestas/cap11/desarrollo/problema_11_84.md"

??? example "Código del problema 11.84"

    === "Python"

        ```python title="problema_11_84.py"
        --8<-- "src/course/respuestas/cap11/problemas/problema_11_84.py"
        ```

    === "Octave"

        ```matlab title="problema_11_84.m"
        --8<-- "src/course/respuestas/cap11/problemas/problema_11_84.m"
        ```

</div>

<div class="problema" id="p11-85" markdown>

[![Figura 11.96 del libro](img/cap11/fig-11-96.png){ align=right width="160" loading="lazy" }](img/cap11/fig-11-96.png)

**11.85** — a) I1 rms = 20 A; a) I2 rms = 17.85∠163.26° A; a) In rms = 5.907∠−119.49° A; b) S = 4494∠7.89° VA; c) fp = 0.9905; fp es = atrasado

Nodal con fasores eficaces (j5.655 Ω); S = suma de lo que entregan las dos fuentes. *Nota: Las tres corrientes se toman con el sentido de las flechas (hacia las cargas en los tres hilos), así que I1 + In + I2 = 0.*

??? note "Desarrollo del problema 11.85"

    --8<-- "src/course/respuestas/cap11/desarrollo/problema_11_85.md"

??? example "Código del problema 11.85"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap11/problemas/problema_11_85.cir"
        ```

    === "Python"

        ```python title="problema_11_85.py"
        --8<-- "src/course/respuestas/cap11/problemas/problema_11_85.py"
        ```

    === "Octave"

        ```matlab title="problema_11_85.m"
        --8<-- "src/course/respuestas/cap11/problemas/problema_11_85.m"
        ```

</div>

## Mayor extensión

<div class="problema" id="p11-86" markdown>

**11.86** — Zint = 127.9∠−54.08° Ω; C equivalente = $3.731\times 10^{-10}$ F

Máxima transferencia: Zint = ZL∗ = 75 − jωL; la reactancia −j103.5 Ω equivale a un capacitor C = 1/(ωX) a esa frecuencia.

??? note "Desarrollo del problema 11.86"

    --8<-- "src/course/respuestas/cap11/desarrollo/problema_11_86.md"

??? example "Código del problema 11.86"

    === "Python"

        ```python title="problema_11_86.py"
        --8<-- "src/course/respuestas/cap11/problemas/problema_11_86.py"
        ```

    === "Octave"

        ```matlab title="problema_11_86.m"
        --8<-- "src/course/respuestas/cap11/problemas/problema_11_86.m"
        ```

</div>

<div class="problema" id="p11-87" markdown>

**11.87** — R = 1600 Ω; fp = 0.5333

R = VR/I = 1.6 kΩ; fp = R/|Z|.

??? note "Desarrollo del problema 11.87"

    --8<-- "src/course/respuestas/cap11/desarrollo/problema_11_87.md"

??? example "Código del problema 11.87"

    === "Python"

        ```python title="problema_11_87.py"
        --8<-- "src/course/respuestas/cap11/problemas/problema_11_87.py"
        ```

    === "Octave"

        ```matlab title="problema_11_87.m"
        --8<-- "src/course/respuestas/cap11/problemas/problema_11_87.m"
        ```

</div>

<div class="problema" id="p11-88" markdown>

**11.88** — a) P = 126.2 W; b) |S| = 220 VA

P = Vrms Irms cos θ; |S| = Vrms Irms. *Nota: Los 110 V de la línea se toman eficaces, como la corriente.*

??? note "Desarrollo del problema 11.88"

    --8<-- "src/course/respuestas/cap11/desarrollo/problema_11_88.md"

??? example "Código del problema 11.88"

    === "Python"

        ```python title="problema_11_88.py"
        --8<-- "src/course/respuestas/cap11/problemas/problema_11_88.py"
        ```

    === "Octave"

        ```matlab title="problema_11_88.m"
        --8<-- "src/course/respuestas/cap11/problemas/problema_11_88.m"
        ```

</div>

<div class="problema" id="p11-89" markdown>

**11.89** — a) |S| = $1.2\times 10^{4}$ VA; a) S = $1.2\times 10^{4}$∠38.74° VA; b) Z = 3.675∠38.74° Ω

S = 12 kVA∠cos⁻¹0.78; Z = Vrms²/S∗.

??? note "Desarrollo del problema 11.89"

    --8<-- "src/course/respuestas/cap11/desarrollo/problema_11_89.md"

??? example "Código del problema 11.89"

    === "Python"

        ```python title="problema_11_89.py"
        --8<-- "src/course/respuestas/cap11/problemas/problema_11_89.py"
        ```

    === "Octave"

        ```matlab title="problema_11_89.m"
        --8<-- "src/course/respuestas/cap11/problemas/problema_11_89.m"
        ```

</div>

<div class="problema" id="p11-90" markdown>

**11.90** — S nominal = $2.353\times 10^{6}$ VA; Q sin capacitores = $1.464\times 10^{6}$ VAR; Qc = $9.682\times 10^{5}$ VAR

Capacidad = 2000/0.85 kVA; con P = 2300 kW la Q admisible es √(S² − P²) = 496.3 kVAR; los capacitores compensan el resto. *Nota: Se toma como límite de sobrecarga los kVA nominales (2353 kVA); la carga agregada se supone atrasada.*

??? note "Desarrollo del problema 11.90"

    --8<-- "src/course/respuestas/cap11/desarrollo/problema_11_90.md"

??? example "Código del problema 11.90"

    === "Python"

        ```python title="problema_11_90.py"
        --8<-- "src/course/respuestas/cap11/problemas/problema_11_90.py"
        ```

    === "Octave"

        ```matlab title="problema_11_90.m"
        --8<-- "src/course/respuestas/cap11/problemas/problema_11_90.m"
        ```

</div>

<div class="problema" id="p11-91" markdown>

**11.91** — fp = 0.8182; C = 0.000104 F

fp = P/(Vrms Irms); Q = √(S² − P²); C = Q/(ωVrms²).

??? note "Desarrollo del problema 11.91"

    --8<-- "src/course/respuestas/cap11/desarrollo/problema_11_91.md"

??? example "Código del problema 11.91"

    === "Python"

        ```python title="problema_11_91.py"
        --8<-- "src/course/respuestas/cap11/problemas/problema_11_91.py"
        ```

    === "Octave"

        ```matlab title="problema_11_91.m"
        --8<-- "src/course/respuestas/cap11/problemas/problema_11_91.m"
        ```

</div>

<div class="problema" id="p11-92" markdown>

[![Figura 11.97 del libro](img/cap11/fig-11-97.png){ align=right width="160" loading="lazy" }](img/cap11/fig-11-97.png)

**11.92** — a) Q = $3.292\times 10^{4}$ VAR; a) |S| = $8.651\times 10^{4}$ VA; b) fp = 0.9248; fp es = atrasado; c) I = 157.3 A

S = Σ Sk; I = |S|/V. *Nota: Alimentación monofásica y 550 V eficaces.*

??? note "Desarrollo del problema 11.92"

    --8<-- "src/course/respuestas/cap11/desarrollo/problema_11_92.md"

??? example "Código del problema 11.92"

    === "Python"

        ```python title="problema_11_92.py"
        --8<-- "src/course/respuestas/cap11/problemas/problema_11_92.py"
        ```

    === "Octave"

        ```matlab title="problema_11_92.m"
        --8<-- "src/course/respuestas/cap11/problemas/problema_11_92.m"
        ```

</div>

<div class="problema" id="p11-93" markdown>

**11.93** — a) P = 7328 W; a) Q = 1196 VAR; b) fp = 0.9869; fp es = atrasado

S = Σ Sk; motor síncrono: P = |Q|/tan θ = 1.2 kW. *Nota: Los 5 hp se toman como potencia eléctrica absorbida (rendimiento 1).*

??? note "Desarrollo del problema 11.93"

    --8<-- "src/course/respuestas/cap11/desarrollo/problema_11_93.md"

??? example "Código del problema 11.93"

    === "Python"

        ```python title="problema_11_93.py"
        --8<-- "src/course/respuestas/cap11/problemas/problema_11_93.py"
        ```

    === "Octave"

        ```matlab title="problema_11_93.m"
        --8<-- "src/course/respuestas/cap11/problemas/problema_11_93.m"
        ```

</div>

<div class="problema" id="p11-94" markdown>

**11.94** — a) capacitores = 484.1 kVAR; a) costo capacitores = $1.452\times 10^{4}$ USD; b) capacidad liberada = 263.2 kVA; b) ahorro = $3.158\times 10^{4}$ USD; c) conviene = sí: el ahorro supera al costo

P = 700 kW fija; Qc = P(tan θ1 − tan θ2); la carga pasa a P/0.95 kVA y libera el resto.

??? note "Desarrollo del problema 11.94"

    --8<-- "src/course/respuestas/cap11/desarrollo/problema_11_94.md"

??? example "Código del problema 11.94"

    === "Python"

        ```python title="problema_11_94.py"
        --8<-- "src/course/respuestas/cap11/problemas/problema_11_94.py"
        ```

    === "Octave"

        ```matlab title="problema_11_94.m"
        --8<-- "src/course/respuestas/cap11/problemas/problema_11_94.m"
        ```

</div>

<div class="problema" id="p11-95" markdown>

[![Figura 11.98 del libro](img/cap11/fig-11-98.png){ align=right width="160" loading="lazy" }](img/cap11/fig-11-98.png)

**11.95** — a) f = 2813 Hz; b) P = 0.4318 W

Las resistencias son fijas: P = Vs²·4/|14 + j(ωL − 1/ωC)|² es máxima cuando la reactancia se anula, ω = 1/√(LC); entonces P = Vs²·4/14². *Nota: No se puede elegir la carga conjugada; la máxima potencia posible es la de resonancia.*

??? note "Desarrollo del problema 11.95"

    --8<-- "src/course/respuestas/cap11/desarrollo/problema_11_95.md"

??? example "Código del problema 11.95"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap11/problemas/problema_11_95.cir"
        ```

    === "Python"

        ```python title="problema_11_95.py"
        --8<-- "src/course/respuestas/cap11/problemas/problema_11_95.py"
        ```

    === "Octave"

        ```matlab title="problema_11_95.m"
        --8<-- "src/course/respuestas/cap11/problemas/problema_11_95.m"
        ```

</div>

<div class="problema" id="p11-96" markdown>

[![Esquema del problema 11.96](img/cap11/esquema-problema-11-96.png){ align=right width="160" loading="lazy" }](img/cap11/esquema-problema-11-96.png)

**11.96** — a) ZL = 40.79∠−11.31° Ω; a) C = $6.631\times 10^{-5}$ F; b) P = 133.2 W

ZL = ZTh∗ = 40 − j8 Ω (un capacitor de 1/(ωX) en serie con 40 Ω); Pmáx = VTh,rms²/(4RTh). *Nota: 146 V se toma eficaz; si fuera de pico, P sería la mitad.*

??? note "Desarrollo del problema 11.96"

    --8<-- "src/course/respuestas/cap11/desarrollo/problema_11_96.md"

??? example "Código del problema 11.96"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap11/problemas/problema_11_96.cir"
        ```

    === "Python"

        ```python title="problema_11_96.py"
        --8<-- "src/course/respuestas/cap11/problemas/problema_11_96.py"
        ```

    === "Octave"

        ```matlab title="problema_11_96.m"
        --8<-- "src/course/respuestas/cap11/problemas/problema_11_96.m"
        ```

</div>

<div class="problema" id="p11-97" markdown>

[![Figura 11.99 del libro](img/cap11/fig-11-99.png){ align=right width="160" loading="lazy" }](img/cap11/fig-11-99.png)

**11.97** — P carga = 547.3 W

I = 240/(100.2 + j22); P = Irms²·100.

??? note "Desarrollo del problema 11.97"

    --8<-- "src/course/respuestas/cap11/desarrollo/problema_11_97.md"

??? example "Código del problema 11.97"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap11/problemas/problema_11_97.cir"
        ```

    === "Python"

        ```python title="problema_11_97.py"
        --8<-- "src/course/respuestas/cap11/problemas/problema_11_97.py"
        ```

    === "Octave"

        ```matlab title="problema_11_97.m"
        --8<-- "src/course/respuestas/cap11/problemas/problema_11_97.m"
        ```

</div>
