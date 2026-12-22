# Respuestas del capítulo 2: Leyes básicas

Respuestas de todos los problemas de fin de capítulo, calculadas con las soluciones de
`src/course/respuestas/cap02/soluciones_cap02.py` y verificadas por sus pruebas.
No provienen del apéndice de respuestas del libro.
Las magnitudes van en unidades del SI.
La caja «Código del problema» de cada problema trae su planteo en ngspice (si tiene un circuito), Python
y Octave: tres programas sueltos, que se pueden copiar y correr por separado, y que las pruebas comparan
con estas respuestas.
Los problemas desarrollados tienen además la caja «Desarrollo del problema», con el planteo, las
ecuaciones, la solución y su verificación.

## Sección 2.2

<div class="problema" id="p2-1" markdown>

**2.1** — i = 3.2 mA

Ley de Ohm: i = v/R.

??? note "Desarrollo del problema 2.1"

    --8<-- "src/course/respuestas/cap02/desarrollo/problema_2_1.md"

??? example "Código del problema 2.1"

    === "Python"

        ```python title="problema_2_1.py"
        --8<-- "src/course/respuestas/cap02/problemas/problema_2_1.py"
        ```

    === "Octave"

        ```matlab title="problema_2_1.m"
        --8<-- "src/course/respuestas/cap02/problemas/problema_2_1.m"
        ```

</div>

<div class="problema" id="p2-2" markdown>

**2.2** — R = 240 Ω

p = v²/R, así que R = v²/p con los valores nominales.

??? note "Desarrollo del problema 2.2"

    --8<-- "src/course/respuestas/cap02/desarrollo/problema_2_2.md"

??? example "Código del problema 2.2"

    === "Python"

        ```python title="problema_2_2.py"
        --8<-- "src/course/respuestas/cap02/problemas/problema_2_2.py"
        ```

    === "Octave"

        ```matlab title="problema_2_2.m"
        --8<-- "src/course/respuestas/cap02/problemas/problema_2_2.m"
        ```

</div>

<div class="problema" id="p2-3" markdown>

**2.3** — r = 18.43 cm

R = ρL/A con A = πr²; ρ del silicio de la tabla 2.1.

??? note "Desarrollo del problema 2.3"

    --8<-- "src/course/respuestas/cap02/desarrollo/problema_2_3.md"

??? example "Código del problema 2.3"

    === "Python"

        ```python title="problema_2_3.py"
        --8<-- "src/course/respuestas/cap02/problemas/problema_2_3.py"
        ```

    === "Octave"

        ```matlab title="problema_2_3.m"
        --8<-- "src/course/respuestas/cap02/problemas/problema_2_3.m"
        ```

</div>

<div class="problema" id="p2-4" markdown>

[![Figura 2.68 del libro](img/cap02/fig-2-68.png){ align=right width="160" loading="lazy" }](img/cap02/fig-2-68.png)

**2.4** — a) i = 30 mA; b) i = 20 mA

Ley de Ohm con el único resistor conectado en cada posición.

??? note "Desarrollo del problema 2.4"

    --8<-- "src/course/respuestas/cap02/desarrollo/problema_2_4.md"

??? example "Código del problema 2.4"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap02/problemas/problema_2_4.cir"
        ```

    === "Python"

        ```python title="problema_2_4.py"
        --8<-- "src/course/respuestas/cap02/problemas/problema_2_4.py"
        ```

    === "Octave"

        ```matlab title="problema_2_4.m"
        --8<-- "src/course/respuestas/cap02/problemas/problema_2_4.m"
        ```

</div>

## Sección 2.3

<div class="problema" id="p2-5" markdown>

[![Figura 2.69 del libro](img/cap02/fig-2-69.png){ align=right width="160" loading="lazy" }](img/cap02/fig-2-69.png)

**2.5** — nodos = 9; ramas = 15; lazos independientes = 7

Conteo de vértices y segmentos; l = b − n + 1. *Nota: Se cuenta como nodo todo vértice del dibujo, incluida la esquina inferior izquierda, donde se unen sólo dos ramas; si se la fusiona con sus dos ramas quedan 8 nodos, 14 ramas y los mismos 7 lazos.*

??? note "Desarrollo del problema 2.5"

    --8<-- "src/course/respuestas/cap02/desarrollo/problema_2_5.md"

??? example "Código del problema 2.5"

    === "Python"

        ```python title="problema_2_5.py"
        --8<-- "src/course/respuestas/cap02/problemas/problema_2_5.py"
        ```

    === "Octave"

        ```matlab title="problema_2_5.m"
        --8<-- "src/course/respuestas/cap02/problemas/problema_2_5.m"
        ```

</div>

<div class="problema" id="p2-6" markdown>

[![Figura 2.70 del libro](img/cap02/fig-2-70.png){ align=right width="160" loading="lazy" }](img/cap02/fig-2-70.png)

**2.6** — ramas = 15; nodos = 8; lazos independientes = 8

Conteo de caminos entre los nodos marcados; l = b − n + 1. *Nota: Las cuatro puntas laterales no tienen punto y se toman como esquinas de una rama. Si se las contara como nodos, habría 12 nodos y 19 ramas, con los mismos 8 lazos independientes.*

??? note "Desarrollo del problema 2.6"

    --8<-- "src/course/respuestas/cap02/desarrollo/problema_2_6.md"

??? example "Código del problema 2.6"

    === "Python"

        ```python title="problema_2_6.py"
        --8<-- "src/course/respuestas/cap02/problemas/problema_2_6.py"
        ```

    === "Octave"

        ```matlab title="problema_2_6.m"
        --8<-- "src/course/respuestas/cap02/problemas/problema_2_6.m"
        ```

</div>

<div class="problema" id="p2-7" markdown>

[![Figura 2.71 del libro](img/cap02/fig-2-71.png){ align=right width="160" loading="lazy" }](img/cap02/fig-2-71.png)

**2.7** — ramas = 6; nodos = 4

Una rama por elemento; un nodo por cada unión de elementos.

??? note "Desarrollo del problema 2.7"

    --8<-- "src/course/respuestas/cap02/desarrollo/problema_2_7.md"

??? example "Código del problema 2.7"

    === "Python"

        ```python title="problema_2_7.py"
        --8<-- "src/course/respuestas/cap02/problemas/problema_2_7.py"
        ```

    === "Octave"

        ```matlab title="problema_2_7.m"
        --8<-- "src/course/respuestas/cap02/problemas/problema_2_7.m"
        ```

</div>

## Sección 2.4

<div class="problema" id="p2-8" markdown>

[![Figura 2.72 del libro](img/cap02/fig-2-72.png){ align=right width="160" loading="lazy" }](img/cap02/fig-2-72.png)

**2.8** — i1 = −4 mA; i2 = 1 mA; i3 = −3 mA

LCK en los nodos A, Q y N, en ese orden.

??? note "Desarrollo del problema 2.8"

    --8<-- "src/course/respuestas/cap02/desarrollo/problema_2_8.md"

??? example "Código del problema 2.8"

    === "Python"

        ```python title="problema_2_8.py"
        --8<-- "src/course/respuestas/cap02/problemas/problema_2_8.py"
        ```

    === "Octave"

        ```matlab title="problema_2_8.m"
        --8<-- "src/course/respuestas/cap02/problemas/problema_2_8.m"
        ```

</div>

<div class="problema" id="p2-9" markdown>

[![Figura 2.73 del libro](img/cap02/fig-2-73.png){ align=right width="160" loading="lazy" }](img/cap02/fig-2-73.png)

**2.9** — i1 = 14 A; i2 = −2 A; i3 = 10 A

LCK en los nodos A, B y TR.

??? note "Desarrollo del problema 2.9"

    --8<-- "src/course/respuestas/cap02/desarrollo/problema_2_9.md"

??? example "Código del problema 2.9"

    === "Python"

        ```python title="problema_2_9.py"
        --8<-- "src/course/respuestas/cap02/problemas/problema_2_9.py"
        ```

    === "Octave"

        ```matlab title="problema_2_9.m"
        --8<-- "src/course/respuestas/cap02/problemas/problema_2_9.m"
        ```

</div>

<div class="problema" id="p2-10" markdown>

[![Figura 2.74 del libro](img/cap02/fig-2-74.png){ align=right width="160" loading="lazy" }](img/cap02/fig-2-74.png)

**2.10** — i1 = 7 A; i2 = −5 A

LCK en los nodos izquierdo y derecho.

??? note "Desarrollo del problema 2.10"

    --8<-- "src/course/respuestas/cap02/desarrollo/problema_2_10.md"

??? example "Código del problema 2.10"

    === "Python"

        ```python title="problema_2_10.py"
        --8<-- "src/course/respuestas/cap02/problemas/problema_2_10.py"
        ```

    === "Octave"

        ```matlab title="problema_2_10.m"
        --8<-- "src/course/respuestas/cap02/problemas/problema_2_10.m"
        ```

</div>

<div class="problema" id="p2-11" markdown>

[![Figura 2.75 del libro](img/cap02/fig-2-75.png){ align=right width="160" loading="lazy" }](img/cap02/fig-2-75.png)

**2.11** — V1 = 6 V; V2 = 3 V

LTK en cada malla: V1 = 1 + 5; 5 = 2 + V2.

??? note "Desarrollo del problema 2.11"

    --8<-- "src/course/respuestas/cap02/desarrollo/problema_2_11.md"

??? example "Código del problema 2.11"

    === "Python"

        ```python title="problema_2_11.py"
        --8<-- "src/course/respuestas/cap02/problemas/problema_2_11.py"
        ```

    === "Octave"

        ```matlab title="problema_2_11.m"
        --8<-- "src/course/respuestas/cap02/problemas/problema_2_11.m"
        ```

</div>

<div class="problema" id="p2-12" markdown>

[![Figura 2.76 del libro](img/cap02/fig-2-76.png){ align=right width="160" loading="lazy" }](img/cap02/fig-2-76.png)

**2.12** — v1 = 35 V; v2 = 5 V; v3 = 30 V

LTK recorriendo los elementos desde la referencia.

??? note "Desarrollo del problema 2.12"

    --8<-- "src/course/respuestas/cap02/desarrollo/problema_2_12.md"

??? example "Código del problema 2.12"

    === "Python"

        ```python title="problema_2_12.py"
        --8<-- "src/course/respuestas/cap02/problemas/problema_2_12.py"
        ```

    === "Octave"

        ```matlab title="problema_2_12.m"
        --8<-- "src/course/respuestas/cap02/problemas/problema_2_12.m"
        ```

</div>

<div class="problema" id="p2-13" markdown>

[![Figura 2.77 del libro](img/cap02/fig-2-77.png){ align=right width="160" loading="lazy" }](img/cap02/fig-2-77.png)

**2.13** — I1 = 12 A; I2 = −10 A; I3 = 5 A; I4 = −2 A

LCK en los nodos TR, n3, n2 y TL.

??? note "Desarrollo del problema 2.13"

    --8<-- "src/course/respuestas/cap02/desarrollo/problema_2_13.md"

??? example "Código del problema 2.13"

    === "Python"

        ```python title="problema_2_13.py"
        --8<-- "src/course/respuestas/cap02/problemas/problema_2_13.py"
        ```

    === "Octave"

        ```matlab title="problema_2_13.m"
        --8<-- "src/course/respuestas/cap02/problemas/problema_2_13.m"
        ```

</div>

<div class="problema" id="p2-14" markdown>

[![Figura 2.78 del libro](img/cap02/fig-2-78.png){ align=right width="160" loading="lazy" }](img/cap02/fig-2-78.png)

**2.14** — V1 = −8 V; V2 = 6 V; V3 = −11 V; V4 = 7 V

LTK: potenciales de nodo recorriendo fuentes conocidas desde la referencia.

??? note "Desarrollo del problema 2.14"

    --8<-- "src/course/respuestas/cap02/desarrollo/problema_2_14.md"

??? example "Código del problema 2.14"

    === "Python"

        ```python title="problema_2_14.py"
        --8<-- "src/course/respuestas/cap02/problemas/problema_2_14.py"
        ```

    === "Octave"

        ```matlab title="problema_2_14.m"
        --8<-- "src/course/respuestas/cap02/problemas/problema_2_14.m"
        ```

</div>

<div class="problema" id="p2-15" markdown>

[![Figura 2.79 del libro](img/cap02/fig-2-79.png){ align=right width="160" loading="lazy" }](img/cap02/fig-2-79.png)

**2.15** — v = 10 V; ix = −2 A

LTK en las mallas izquierda (v = 12 − 2) y derecha.

??? note "Desarrollo del problema 2.15"

    --8<-- "src/course/respuestas/cap02/desarrollo/problema_2_15.md"

??? example "Código del problema 2.15"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap02/problemas/problema_2_15.cir"
        ```

    === "Python"

        ```python title="problema_2_15.py"
        --8<-- "src/course/respuestas/cap02/problemas/problema_2_15.py"
        ```

    === "Octave"

        ```matlab title="problema_2_15.m"
        --8<-- "src/course/respuestas/cap02/problemas/problema_2_15.m"
        ```

</div>

<div class="problema" id="p2-16" markdown>

[![Figura 2.80 del libro](img/cap02/fig-2-80.png){ align=right width="160" loading="lazy" }](img/cap02/fig-2-80.png)

**2.16** — Vo = 4.5 V

LTK en la única malla: i = 6/8 A; Vo = 9 − 6i.

??? note "Desarrollo del problema 2.16"

    --8<-- "src/course/respuestas/cap02/desarrollo/problema_2_16.md"

??? example "Código del problema 2.16"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap02/problemas/problema_2_16.cir"
        ```

    === "Python"

        ```python title="problema_2_16.py"
        --8<-- "src/course/respuestas/cap02/problemas/problema_2_16.py"
        ```

    === "Octave"

        ```matlab title="problema_2_16.m"
        --8<-- "src/course/respuestas/cap02/problemas/problema_2_16.m"
        ```

</div>

<div class="problema" id="p2-17" markdown>

[![Figura 2.81 del libro](img/cap02/fig-2-81.png){ align=right width="160" loading="lazy" }](img/cap02/fig-2-81.png)

**2.17** — v1 = 2 V; v2 = −22 V; v3 = 10 V

LTK por las fuentes desde la referencia.

??? note "Desarrollo del problema 2.17"

    --8<-- "src/course/respuestas/cap02/desarrollo/problema_2_17.md"

??? example "Código del problema 2.17"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap02/problemas/problema_2_17.cir"
        ```

    === "Python"

        ```python title="problema_2_17.py"
        --8<-- "src/course/respuestas/cap02/problemas/problema_2_17.py"
        ```

    === "Octave"

        ```matlab title="problema_2_17.m"
        --8<-- "src/course/respuestas/cap02/problemas/problema_2_17.m"
        ```

</div>

<div class="problema" id="p2-18" markdown>

[![Figura 2.82 del libro](img/cap02/fig-2-82.png){ align=right width="160" loading="lazy" }](img/cap02/fig-2-82.png)

**2.18** — I = 4 A; Vab = 28 V

LTK en la malla; Vab por la rama de 5 Ω y 8 V.

??? note "Desarrollo del problema 2.18"

    --8<-- "src/course/respuestas/cap02/desarrollo/problema_2_18.md"

??? example "Código del problema 2.18"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap02/problemas/problema_2_18.cir"
        ```

    === "Python"

        ```python title="problema_2_18.py"
        --8<-- "src/course/respuestas/cap02/problemas/problema_2_18.py"
        ```

    === "Octave"

        ```matlab title="problema_2_18.m"
        --8<-- "src/course/respuestas/cap02/problemas/problema_2_18.m"
        ```

</div>

<div class="problema" id="p2-19" markdown>

[![Figura 2.83 del libro](img/cap02/fig-2-83.png){ align=right width="160" loading="lazy" }](img/cap02/fig-2-83.png)

**2.19** — I = −2 A; p 3 Ω = 12 W; p sum. 12 V = −24 W; p sum. 10 V = 20 W; p sum. −8 V = 16 W

LTK en la malla; p = v·i con la convención de fuente. *Nota: Una potencia suministrada negativa indica que la fuente absorbe: la de 12 V se carga.*

??? note "Desarrollo del problema 2.19"

    --8<-- "src/course/respuestas/cap02/desarrollo/problema_2_19.md"

??? example "Código del problema 2.19"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap02/problemas/problema_2_19.cir"
        ```

    === "Python"

        ```python title="problema_2_19.py"
        --8<-- "src/course/respuestas/cap02/problemas/problema_2_19.py"
        ```

    === "Octave"

        ```matlab title="problema_2_19.m"
        --8<-- "src/course/respuestas/cap02/problemas/problema_2_19.m"
        ```

</div>

<div class="problema" id="p2-20" markdown>

[![Figura 2.84 del libro](img/cap02/fig-2-84.png){ align=right width="160" loading="lazy" }](img/cap02/fig-2-84.png)

**2.20** — io = 4 A

LTK: 36 = 4io + 5io.

??? note "Desarrollo del problema 2.20"

    --8<-- "src/course/respuestas/cap02/desarrollo/problema_2_20.md"

??? example "Código del problema 2.20"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap02/problemas/problema_2_20.cir"
        ```

    === "Python"

        ```python title="problema_2_20.py"
        --8<-- "src/course/respuestas/cap02/problemas/problema_2_20.py"
        ```

    === "Octave"

        ```matlab title="problema_2_20.m"
        --8<-- "src/course/respuestas/cap02/problemas/problema_2_20.m"
        ```

</div>

<div class="problema" id="p2-21" markdown>

[![Figura 2.85 del libro](img/cap02/fig-2-85.png){ align=right width="160" loading="lazy" }](img/cap02/fig-2-85.png)

**2.21** — Vx = 4.167 V

LTK en la malla con Vx = 5i.

??? note "Desarrollo del problema 2.21"

    --8<-- "src/course/respuestas/cap02/desarrollo/problema_2_21.md"

??? example "Código del problema 2.21"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap02/problemas/problema_2_21.cir"
        ```

    === "Python"

        ```python title="problema_2_21.py"
        --8<-- "src/course/respuestas/cap02/problemas/problema_2_21.py"
        ```

    === "Octave"

        ```matlab title="problema_2_21.m"
        --8<-- "src/course/respuestas/cap02/problemas/problema_2_21.m"
        ```

</div>

<div class="problema" id="p2-22" markdown>

[![Figura 2.86 del libro](img/cap02/fig-2-86.png){ align=right width="160" loading="lazy" }](img/cap02/fig-2-86.png)

**2.22** — Vo = −4.444 V; p absorbida 2Vo = 98.77 W

LCK en M y ley de Ohm en el lazo de 4 Ω y 6 Ω. *Nota: La fuente controlada entrega −98.8 W: absorbe 98.8 W.*

??? note "Desarrollo del problema 2.22"

    --8<-- "src/course/respuestas/cap02/desarrollo/problema_2_22.md"

??? example "Código del problema 2.22"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap02/problemas/problema_2_22.cir"
        ```

    === "Python"

        ```python title="problema_2_22.py"
        --8<-- "src/course/respuestas/cap02/problemas/problema_2_22.py"
        ```

    === "Octave"

        ```matlab title="problema_2_22.m"
        --8<-- "src/course/respuestas/cap02/problemas/problema_2_22.m"
        ```

</div>

<div class="problema" id="p2-23" markdown>

[![Figura 2.87 del libro](img/cap02/fig-2-87.png){ align=right width="160" loading="lazy" }](img/cap02/fig-2-87.png)

**2.23** — vx = 2 V; p 12 Ω = 1.92 W

Reducción serie-paralelo y divisores.

??? note "Desarrollo del problema 2.23"

    --8<-- "src/course/respuestas/cap02/desarrollo/problema_2_23.md"

??? example "Código del problema 2.23"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap02/problemas/problema_2_23.cir"
        ```

    === "Python"

        ```python title="problema_2_23.py"
        --8<-- "src/course/respuestas/cap02/problemas/problema_2_23.py"
        ```

    === "Octave"

        ```matlab title="problema_2_23.m"
        --8<-- "src/course/respuestas/cap02/problemas/problema_2_23.m"
        ```

</div>

<div class="problema" id="p2-24" markdown>

[![Figura 2.88 del libro](img/cap02/fig-2-88.png){ align=right width="160" loading="lazy" }](img/cap02/fig-2-88.png)

**2.24** — Vo/Vs = $-\dfrac{\alpha R_3 R_4}{(R_1+R_2)(R_3+R_4)}$; α (R iguales, Vo/Vs = −10) = 40

Io por la malla izquierda; Vo = −αIo·(R3 ∥ R4). Con R iguales, Vo/Vs = −α/4.

??? note "Desarrollo del problema 2.24"

    --8<-- "src/course/respuestas/cap02/desarrollo/problema_2_24.md"

??? example "Código del problema 2.24"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap02/problemas/problema_2_24.cir"
        ```

    === "Python"

        ```python title="problema_2_24.py"
        --8<-- "src/course/respuestas/cap02/problemas/problema_2_24.py"
        ```

    === "Octave"

        ```matlab title="problema_2_24.m"
        --8<-- "src/course/respuestas/cap02/problemas/problema_2_24.m"
        ```

</div>

<div class="problema" id="p2-25" markdown>

[![Figura 2.89 del libro](img/cap02/fig-2-89.png){ align=right width="160" loading="lazy" }](img/cap02/fig-2-89.png)

**2.25** — i 20 kΩ = 0.1 A; v 20 kΩ = 2000 V; p 20 kΩ = 200 W

Ley de Ohm en la red izquierda; divisor en la derecha. *Nota: La ganancia 0.01 de la fuente controlada se toma en A/V.*

??? note "Desarrollo del problema 2.25"

    --8<-- "src/course/respuestas/cap02/desarrollo/problema_2_25.md"

??? example "Código del problema 2.25"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap02/problemas/problema_2_25.cir"
        ```

    === "Python"

        ```python title="problema_2_25.py"
        --8<-- "src/course/respuestas/cap02/problemas/problema_2_25.py"
        ```

    === "Octave"

        ```matlab title="problema_2_25.m"
        --8<-- "src/course/respuestas/cap02/problemas/problema_2_25.m"
        ```

</div>

## Secciones 2.5 y 2.6

<div class="problema" id="p2-26" markdown>

[![Figura 2.90 del libro](img/cap02/fig-2-90.png){ align=right width="160" loading="lazy" }](img/cap02/fig-2-90.png)

**2.26** — ix = 30 A; p total = 960 W

v = 16·io común a todos; ix = Σ v/R; p = v·ix.

??? note "Desarrollo del problema 2.26"

    --8<-- "src/course/respuestas/cap02/desarrollo/problema_2_26.md"

??? example "Código del problema 2.26"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap02/problemas/problema_2_26.cir"
        ```

    === "Python"

        ```python title="problema_2_26.py"
        --8<-- "src/course/respuestas/cap02/problemas/problema_2_26.py"
        ```

    === "Octave"

        ```matlab title="problema_2_26.m"
        --8<-- "src/course/respuestas/cap02/problemas/problema_2_26.m"
        ```

</div>

<div class="problema" id="p2-27" markdown>

[![Figura 2.91 del libro](img/cap02/fig-2-91.png){ align=right width="160" loading="lazy" }](img/cap02/fig-2-91.png)

**2.27** — Vo = 6.4 V

Divisor de tensión.

??? note "Desarrollo del problema 2.27"

    --8<-- "src/course/respuestas/cap02/desarrollo/problema_2_27.md"

??? example "Código del problema 2.27"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap02/problemas/problema_2_27.cir"
        ```

    === "Python"

        ```python title="problema_2_27.py"
        --8<-- "src/course/respuestas/cap02/problemas/problema_2_27.py"
        ```

    === "Octave"

        ```matlab title="problema_2_27.m"
        --8<-- "src/course/respuestas/cap02/problemas/problema_2_27.m"
        ```

</div>

<div class="problema" id="p2-28" markdown>

[![Figura 2.92 del libro](img/cap02/fig-2-92.png){ align=right width="160" loading="lazy" }](img/cap02/fig-2-92.png)

**2.28** — v1 = 28 V; v2 = 12 V; v3 = 12 V

Reducción serie-paralelo y Ohm.

??? note "Desarrollo del problema 2.28"

    --8<-- "src/course/respuestas/cap02/desarrollo/problema_2_28.md"

??? example "Código del problema 2.28"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap02/problemas/problema_2_28.cir"
        ```

    === "Python"

        ```python title="problema_2_28.py"
        --8<-- "src/course/respuestas/cap02/problemas/problema_2_28.py"
        ```

    === "Octave"

        ```matlab title="problema_2_28.m"
        --8<-- "src/course/respuestas/cap02/problemas/problema_2_28.m"
        ```

</div>

<div class="problema" id="p2-29" markdown>

[![Figura 2.93 del libro](img/cap02/fig-2-93.png){ align=right width="160" loading="lazy" }](img/cap02/fig-2-93.png)

**2.29** — Req = 1.625 Ω

Reducción desde el extremo.

??? note "Desarrollo del problema 2.29"

    --8<-- "src/course/respuestas/cap02/desarrollo/problema_2_29.md"

??? example "Código del problema 2.29"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap02/problemas/problema_2_29.cir"
        ```

    === "Python"

        ```python title="problema_2_29.py"
        --8<-- "src/course/respuestas/cap02/problemas/problema_2_29.py"
        ```

    === "Octave"

        ```matlab title="problema_2_29.m"
        --8<-- "src/course/respuestas/cap02/problemas/problema_2_29.m"
        ```

</div>

<div class="problema" id="p2-30" markdown>

[![Figura 2.94 del libro](img/cap02/fig-2-94.png){ align=right width="160" loading="lazy" }](img/cap02/fig-2-94.png)

**2.30** — Req = 7.6 Ω

Reducción desde el extremo: 6 + 2 ∥ 8.

??? note "Desarrollo del problema 2.30"

    --8<-- "src/course/respuestas/cap02/desarrollo/problema_2_30.md"

??? example "Código del problema 2.30"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap02/problemas/problema_2_30.cir"
        ```

    === "Python"

        ```python title="problema_2_30.py"
        --8<-- "src/course/respuestas/cap02/problemas/problema_2_30.py"
        ```

    === "Octave"

        ```matlab title="problema_2_30.m"
        --8<-- "src/course/respuestas/cap02/problemas/problema_2_30.m"
        ```

</div>

<div class="problema" id="p2-31" markdown>

[![Figura 2.95 del libro](img/cap02/fig-2-95.png){ align=right width="160" loading="lazy" }](img/cap02/fig-2-95.png)

**2.31** — i1 = 11.2 A; i2 = 1.6 A; i3 = 9.6 A; i4 = 6.4 A; i5 = 3.2 A

Reducción serie-paralelo; Ohm en cada rama.

??? note "Desarrollo del problema 2.31"

    --8<-- "src/course/respuestas/cap02/desarrollo/problema_2_31.md"

??? example "Código del problema 2.31"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap02/problemas/problema_2_31.cir"
        ```

    === "Python"

        ```python title="problema_2_31.py"
        --8<-- "src/course/respuestas/cap02/problemas/problema_2_31.py"
        ```

    === "Octave"

        ```matlab title="problema_2_31.m"
        --8<-- "src/course/respuestas/cap02/problemas/problema_2_31.m"
        ```

</div>

<div class="problema" id="p2-32" markdown>

[![Figura 2.96 del libro](img/cap02/fig-2-96.png){ align=right width="160" loading="lazy" }](img/cap02/fig-2-96.png)

**2.32** — i1 = 3.2 A; i2 = 4.8 A; i3 = 2.4 A; i4 = 9.6 A

Los cuatro resistores van del nodo central a la referencia: divisor de corriente.

??? note "Desarrollo del problema 2.32"

    --8<-- "src/course/respuestas/cap02/desarrollo/problema_2_32.md"

??? example "Código del problema 2.32"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap02/problemas/problema_2_32.cir"
        ```

    === "Python"

        ```python title="problema_2_32.py"
        --8<-- "src/course/respuestas/cap02/problemas/problema_2_32.py"
        ```

    === "Octave"

        ```matlab title="problema_2_32.m"
        --8<-- "src/course/respuestas/cap02/problemas/problema_2_32.m"
        ```

</div>

<div class="problema" id="p2-33" markdown>

[![Figura 2.97 del libro](img/cap02/fig-2-97.png){ align=right width="160" loading="lazy" }](img/cap02/fig-2-97.png)

**2.33** — v = 3 V; i = 6 A

Conductancias: en paralelo se suman; en serie, G1G2/(G1 + G2).

??? note "Desarrollo del problema 2.33"

    --8<-- "src/course/respuestas/cap02/desarrollo/problema_2_33.md"

??? example "Código del problema 2.33"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap02/problemas/problema_2_33.cir"
        ```

    === "Python"

        ```python title="problema_2_33.py"
        --8<-- "src/course/respuestas/cap02/problemas/problema_2_33.py"
        ```

    === "Octave"

        ```matlab title="problema_2_33.m"
        --8<-- "src/course/respuestas/cap02/problemas/problema_2_33.m"
        ```

</div>

<div class="problema" id="p2-34" markdown>

[![Figura 2.98 del libro](img/cap02/fig-2-98.png){ align=right width="160" loading="lazy" }](img/cap02/fig-2-98.png)

**2.34** — Req = 40 Ω; p = 3.6 W

Reducción desde el extremo; p = V²/Req.

??? note "Desarrollo del problema 2.34"

    --8<-- "src/course/respuestas/cap02/desarrollo/problema_2_34.md"

??? example "Código del problema 2.34"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap02/problemas/problema_2_34.cir"
        ```

    === "Python"

        ```python title="problema_2_34.py"
        --8<-- "src/course/respuestas/cap02/problemas/problema_2_34.py"
        ```

    === "Octave"

        ```matlab title="problema_2_34.m"
        --8<-- "src/course/respuestas/cap02/problemas/problema_2_34.m"
        ```

</div>

<div class="problema" id="p2-35" markdown>

[![Figura 2.99 del libro](img/cap02/fig-2-99.png){ align=right width="160" loading="lazy" }](img/cap02/fig-2-99.png)

**2.35** — Vo = 8 V; Io = 0.2 A

El cable une los puntos medios: (70 ∥ 30) en serie con (20 ∥ 5); LCK.

??? note "Desarrollo del problema 2.35"

    --8<-- "src/course/respuestas/cap02/desarrollo/problema_2_35.md"

??? example "Código del problema 2.35"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap02/problemas/problema_2_35.cir"
        ```

    === "Python"

        ```python title="problema_2_35.py"
        --8<-- "src/course/respuestas/cap02/problemas/problema_2_35.py"
        ```

    === "Octave"

        ```matlab title="problema_2_35.m"
        --8<-- "src/course/respuestas/cap02/problemas/problema_2_35.m"
        ```

</div>

<div class="problema" id="p2-36" markdown>

[![Figura 2.100 del libro](img/cap02/fig-2-100.png){ align=right width="160" loading="lazy" }](img/cap02/fig-2-100.png)

**2.36** — i = 0.5 A; Vo = 1.5 V

Reducción serie-paralelo y divisores de tensión.

??? note "Desarrollo del problema 2.36"

    --8<-- "src/course/respuestas/cap02/desarrollo/problema_2_36.md"

??? example "Código del problema 2.36"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap02/problemas/problema_2_36.cir"
        ```

    === "Python"

        ```python title="problema_2_36.py"
        --8<-- "src/course/respuestas/cap02/problemas/problema_2_36.py"
        ```

    === "Octave"

        ```matlab title="problema_2_36.m"
        --8<-- "src/course/respuestas/cap02/problemas/problema_2_36.m"
        ```

</div>

<div class="problema" id="p2-37" markdown>

[![Figura 2.101 del libro](img/cap02/fig-2-101.png){ align=right width="160" loading="lazy" }](img/cap02/fig-2-101.png)

**2.37** — R = 2.5 Ω

LTK da la corriente: 20 − 10 − 10i + 30 = 0; R = 10 V/i.

??? note "Desarrollo del problema 2.37"

    --8<-- "src/course/respuestas/cap02/desarrollo/problema_2_37.md"

??? example "Código del problema 2.37"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap02/problemas/problema_2_37.cir"
        ```

    === "Python"

        ```python title="problema_2_37.py"
        --8<-- "src/course/respuestas/cap02/problemas/problema_2_37.py"
        ```

    === "Octave"

        ```matlab title="problema_2_37.m"
        --8<-- "src/course/respuestas/cap02/problemas/problema_2_37.m"
        ```

</div>

<div class="problema" id="p2-38" markdown>

[![Figura 2.102 del libro](img/cap02/fig-2-102.png){ align=right width="160" loading="lazy" }](img/cap02/fig-2-102.png)

**2.38** — Req = 12.5 Ω; io = 3.2 A

Reducción serie-paralelo; io = 40/Req.

??? note "Desarrollo del problema 2.38"

    --8<-- "src/course/respuestas/cap02/desarrollo/problema_2_38.md"

??? example "Código del problema 2.38"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap02/problemas/problema_2_38.cir"
        ```

    === "Python"

        ```python title="problema_2_38.py"
        --8<-- "src/course/respuestas/cap02/problemas/problema_2_38.py"
        ```

    === "Octave"

        ```matlab title="problema_2_38.m"
        --8<-- "src/course/respuestas/cap02/problemas/problema_2_38.m"
        ```

</div>

<div class="problema" id="p2-39" markdown>

[![Figura 2.103 del libro](img/cap02/fig-2-103.png){ align=right width="160" loading="lazy" }](img/cap02/fig-2-103.png)

**2.39** — a) Req = 0.7273 kΩ; b) Req = 3 kΩ

Se identifican los nodos que unen los conductores y se reduce serie-paralelo.

??? note "Desarrollo del problema 2.39"

    --8<-- "src/course/respuestas/cap02/desarrollo/problema_2_39.md"

??? example "Código del problema 2.39"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap02/problemas/problema_2_39.cir"
        ```

    === "Python"

        ```python title="problema_2_39.py"
        --8<-- "src/course/respuestas/cap02/problemas/problema_2_39.py"
        ```

    === "Octave"

        ```matlab title="problema_2_39.m"
        --8<-- "src/course/respuestas/cap02/problemas/problema_2_39.m"
        ```

</div>

<div class="problema" id="p2-40" markdown>

[![Figura 2.104 del libro](img/cap02/fig-2-104.png){ align=right width="160" loading="lazy" }](img/cap02/fig-2-104.png)

**2.40** — Req = 5 Ω; I = 2 A

Reducción desde el extremo; I = 10/Req.

??? note "Desarrollo del problema 2.40"

    --8<-- "src/course/respuestas/cap02/desarrollo/problema_2_40.md"

??? example "Código del problema 2.40"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap02/problemas/problema_2_40.cir"
        ```

    === "Python"

        ```python title="problema_2_40.py"
        --8<-- "src/course/respuestas/cap02/problemas/problema_2_40.py"
        ```

    === "Octave"

        ```matlab title="problema_2_40.m"
        --8<-- "src/course/respuestas/cap02/problemas/problema_2_40.m"
        ```

</div>

<div class="problema" id="p2-41" markdown>

[![Figura 2.105 del libro](img/cap02/fig-2-105.png){ align=right width="160" loading="lazy" }](img/cap02/fig-2-105.png)

**2.41** — R = 16 Ω

Req = 30 + 60 ∥ (R + 10 + 4) = 50, despejando R.

??? note "Desarrollo del problema 2.41"

    --8<-- "src/course/respuestas/cap02/desarrollo/problema_2_41.md"

??? example "Código del problema 2.41"

    === "Python"

        ```python title="problema_2_41.py"
        --8<-- "src/course/respuestas/cap02/problemas/problema_2_41.py"
        ```

    === "Octave"

        ```matlab title="problema_2_41.m"
        --8<-- "src/course/respuestas/cap02/problemas/problema_2_41.m"
        ```

</div>

<div class="problema" id="p2-42" markdown>

[![Figura 2.106 del libro](img/cap02/fig-2-106.png){ align=right width="160" loading="lazy" }](img/cap02/fig-2-106.png)

**2.42** — a) Rab = 4 Ω; b) Rab = 5.818 Ω

Reducción serie-paralelo. *Nota: En b los dos tramos verticales del centro, apenas desplazados en el dibujo, se toman como un mismo nodo, al que llegan 4 Ω, 3 Ω, 8 Ω, 5 Ω, 10 Ω y 4 Ω.*

??? note "Desarrollo del problema 2.42"

    --8<-- "src/course/respuestas/cap02/desarrollo/problema_2_42.md"

??? example "Código del problema 2.42"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap02/problemas/problema_2_42.cir"
        ```

    === "Python"

        ```python title="problema_2_42.py"
        --8<-- "src/course/respuestas/cap02/problemas/problema_2_42.py"
        ```

    === "Octave"

        ```matlab title="problema_2_42.m"
        --8<-- "src/course/respuestas/cap02/problemas/problema_2_42.m"
        ```

</div>

<div class="problema" id="p2-43" markdown>

[![Figura 2.107 del libro](img/cap02/fig-2-107.png){ align=right width="160" loading="lazy" }](img/cap02/fig-2-107.png)

**2.43** — a) Rab = 12 Ω; b) Rab = 16 Ω

Reducción serie-paralelo.

??? note "Desarrollo del problema 2.43"

    --8<-- "src/course/respuestas/cap02/desarrollo/problema_2_43.md"

??? example "Código del problema 2.43"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap02/problemas/problema_2_43.cir"
        ```

    === "Python"

        ```python title="problema_2_43.py"
        --8<-- "src/course/respuestas/cap02/problemas/problema_2_43.py"
        ```

    === "Octave"

        ```matlab title="problema_2_43.m"
        --8<-- "src/course/respuestas/cap02/problemas/problema_2_43.m"
        ```

</div>

<div class="problema" id="p2-44" markdown>

[![Figura 2.108 del libro](img/cap02/fig-2-108.png){ align=right width="160" loading="lazy" }](img/cap02/fig-2-108.png)

**2.44** — Rab = 4 Ω

El conductor superior pone en paralelo los 20 Ω.

??? note "Desarrollo del problema 2.44"

    --8<-- "src/course/respuestas/cap02/desarrollo/problema_2_44.md"

??? example "Código del problema 2.44"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap02/problemas/problema_2_44.cir"
        ```

    === "Python"

        ```python title="problema_2_44.py"
        --8<-- "src/course/respuestas/cap02/problemas/problema_2_44.py"
        ```

    === "Octave"

        ```matlab title="problema_2_44.m"
        --8<-- "src/course/respuestas/cap02/problemas/problema_2_44.m"
        ```

</div>

<div class="problema" id="p2-45" markdown>

[![Figura 2.109 del libro](img/cap02/fig-2-109.png){ align=right width="160" loading="lazy" }](img/cap02/fig-2-109.png)

**2.45** — a) Rab = 59.8 Ω; b) Rab = 32.5 Ω

Reducción serie-paralelo, identificando el nodo C del conductor derecho.

??? note "Desarrollo del problema 2.45"

    --8<-- "src/course/respuestas/cap02/desarrollo/problema_2_45.md"

??? example "Código del problema 2.45"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap02/problemas/problema_2_45.cir"
        ```

    === "Python"

        ```python title="problema_2_45.py"
        --8<-- "src/course/respuestas/cap02/problemas/problema_2_45.py"
        ```

    === "Octave"

        ```matlab title="problema_2_45.m"
        --8<-- "src/course/respuestas/cap02/problemas/problema_2_45.m"
        ```

</div>

<div class="problema" id="p2-46" markdown>

[![Figura 2.110 del libro](img/cap02/fig-2-110.png){ align=right width="160" loading="lazy" }](img/cap02/fig-2-110.png)

**2.46** — I = 2 A

Reducción a una sola resistencia en serie (24 Ω); I = 48/Req.

??? note "Desarrollo del problema 2.46"

    --8<-- "src/course/respuestas/cap02/desarrollo/problema_2_46.md"

??? example "Código del problema 2.46"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap02/problemas/problema_2_46.cir"
        ```

    === "Python"

        ```python title="problema_2_46.py"
        --8<-- "src/course/respuestas/cap02/problemas/problema_2_46.py"
        ```

    === "Octave"

        ```matlab title="problema_2_46.m"
        --8<-- "src/course/respuestas/cap02/problemas/problema_2_46.m"
        ```

</div>

<div class="problema" id="p2-47" markdown>

[![Figura 2.111 del libro](img/cap02/fig-2-111.png){ align=right width="160" loading="lazy" }](img/cap02/fig-2-111.png)

**2.47** — Rab = 24 Ω

El conductor c–f pone en paralelo 5 ∥ 20 y 6 ∥ 3; luego todo en serie.

??? note "Desarrollo del problema 2.47"

    --8<-- "src/course/respuestas/cap02/desarrollo/problema_2_47.md"

??? example "Código del problema 2.47"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap02/problemas/problema_2_47.cir"
        ```

    === "Python"

        ```python title="problema_2_47.py"
        --8<-- "src/course/respuestas/cap02/problemas/problema_2_47.py"
        ```

    === "Octave"

        ```matlab title="problema_2_47.m"
        --8<-- "src/course/respuestas/cap02/problemas/problema_2_47.m"
        ```

</div>

## Sección 2.7

<div class="problema" id="p2-48" markdown>

[![Figura 2.112 del libro](img/cap02/fig-2-112.png){ align=right width="160" loading="lazy" }](img/cap02/fig-2-112.png)

**2.48** — a) Ra (b–c) = 30 Ω; a) Rb (c–a) = 30 Ω; a) Rc (a–b) = 30 Ω; b) Ra (b–c) = 103.3 Ω; b) Rb (c–a) = 155 Ω; b) Rc (a–b) = 62 Ω

Ra = (R1R2 + R2R3 + R3R1)/R1 y análogas (cada lado de la delta, opuesto a su brazo).

??? note "Desarrollo del problema 2.48"

    --8<-- "src/course/respuestas/cap02/desarrollo/problema_2_48.md"

??? example "Código del problema 2.48"

    === "Python"

        ```python title="problema_2_48.py"
        --8<-- "src/course/respuestas/cap02/problemas/problema_2_48.py"
        ```

    === "Octave"

        ```matlab title="problema_2_48.m"
        --8<-- "src/course/respuestas/cap02/problemas/problema_2_48.m"
        ```

</div>

<div class="problema" id="p2-49" markdown>

[![Figura 2.113 del libro](img/cap02/fig-2-113.png){ align=right width="160" loading="lazy" }](img/cap02/fig-2-113.png)

**2.49** — a) R1 (a) = 4 Ω; a) R2 (b) = 4 Ω; a) R3 (c) = 4 Ω; b) R1 (a) = 18 Ω; b) R2 (b) = 6 Ω; b) R3 (c) = 3 Ω

R1 = RbRc/(Ra + Rb + Rc) y análogas: producto de los lados que llegan al terminal sobre la suma.

??? note "Desarrollo del problema 2.49"

    --8<-- "src/course/respuestas/cap02/desarrollo/problema_2_49.md"

??? example "Código del problema 2.49"

    === "Python"

        ```python title="problema_2_49.py"
        --8<-- "src/course/respuestas/cap02/problemas/problema_2_49.py"
        ```

    === "Octave"

        ```matlab title="problema_2_49.m"
        --8<-- "src/course/respuestas/cap02/problemas/problema_2_49.m"
        ```

</div>

<div class="problema" id="p2-50" markdown>

[![Figura 2.114 del libro](img/cap02/fig-2-114.png){ align=right width="160" loading="lazy" }](img/cap02/fig-2-114.png)

**2.50** — R = 888.9 Ω

Puente equilibrado: Req = 2R ∥ 2R = R; p = I²Req.

??? note "Desarrollo del problema 2.50"

    --8<-- "src/course/respuestas/cap02/desarrollo/problema_2_50.md"

??? example "Código del problema 2.50"

    === "Python"

        ```python title="problema_2_50.py"
        --8<-- "src/course/respuestas/cap02/problemas/problema_2_50.py"
        ```

    === "Octave"

        ```matlab title="problema_2_50.m"
        --8<-- "src/course/respuestas/cap02/problemas/problema_2_50.m"
        ```

</div>

<div class="problema" id="p2-51" markdown>

[![Figura 2.115 del libro](img/cap02/fig-2-115.png){ align=right width="160" loading="lazy" }](img/cap02/fig-2-115.png)

**2.51** — a) Rab = 9.231 Ω; b) Rab = 36.25 Ω

a: puente equilibrado (el 10 Ω central no conduce). b: delta A–M–C a estrella y serie-paralelo.

??? note "Desarrollo del problema 2.51"

    --8<-- "src/course/respuestas/cap02/desarrollo/problema_2_51.md"

??? example "Código del problema 2.51"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap02/problemas/problema_2_51.cir"
        ```

    === "Python"

        ```python title="problema_2_51.py"
        --8<-- "src/course/respuestas/cap02/problemas/problema_2_51.py"
        ```

    === "Octave"

        ```matlab title="problema_2_51.m"
        --8<-- "src/course/respuestas/cap02/problemas/problema_2_51.m"
        ```

</div>

<div class="problema" id="p2-52" markdown>

[![Figura 2.116 del libro](img/cap02/fig-2-116.png){ align=right width="160" loading="lazy" }](img/cap02/fig-2-116.png)

**2.52** — Req = 3.073 Ω

Análisis nodal inyectando 1 A entre los terminales.

??? note "Desarrollo del problema 2.52"

    --8<-- "src/course/respuestas/cap02/desarrollo/problema_2_52.md"

??? example "Código del problema 2.52"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap02/problemas/problema_2_52.cir"
        ```

    === "Python"

        ```python title="problema_2_52.py"
        --8<-- "src/course/respuestas/cap02/problemas/problema_2_52.py"
        ```

    === "Octave"

        ```matlab title="problema_2_52.m"
        --8<-- "src/course/respuestas/cap02/problemas/problema_2_52.m"
        ```

</div>

<div class="problema" id="p2-53" markdown>

[![Figura 2.117 del libro](img/cap02/fig-2-117.png){ align=right width="160" loading="lazy" }](img/cap02/fig-2-117.png)

**2.53** — a) Rab = 142.3 Ω; b) Rab = 33.33 Ω

a: delta A–P–Q a estrella y serie-paralelo. b: análisis nodal inyectando 1 A.

??? note "Desarrollo del problema 2.53"

    --8<-- "src/course/respuestas/cap02/desarrollo/problema_2_53.md"

??? example "Código del problema 2.53"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap02/problemas/problema_2_53.cir"
        ```

    === "Python"

        ```python title="problema_2_53.py"
        --8<-- "src/course/respuestas/cap02/problemas/problema_2_53.py"
        ```

    === "Octave"

        ```matlab title="problema_2_53.m"
        --8<-- "src/course/respuestas/cap02/problemas/problema_2_53.m"
        ```

</div>

<div class="problema" id="p2-54" markdown>

[![Figura 2.118 del libro](img/cap02/fig-2-118.png){ align=right width="160" loading="lazy" }](img/cap02/fig-2-118.png)

**2.54** — a) Rab = 130 Ω; b) Rcd = 140 Ω

Con el otro par abierto, el 60 Ω (o el 50 Ω) no conduce: serie-paralelo.

??? note "Desarrollo del problema 2.54"

    --8<-- "src/course/respuestas/cap02/desarrollo/problema_2_54.md"

??? example "Código del problema 2.54"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap02/problemas/problema_2_54.cir"
        ```

    === "Python"

        ```python title="problema_2_54.py"
        --8<-- "src/course/respuestas/cap02/problemas/problema_2_54.py"
        ```

    === "Octave"

        ```matlab title="problema_2_54.m"
        --8<-- "src/course/respuestas/cap02/problemas/problema_2_54.m"
        ```

</div>

<div class="problema" id="p2-55" markdown>

[![Figura 2.119 del libro](img/cap02/fig-2-119.png){ align=right width="160" loading="lazy" }](img/cap02/fig-2-119.png)

**2.55** — Io = 0.9974 A

Delta T–L–R a estrella, reducción serie-paralelo e Io = 24/Req.

??? note "Desarrollo del problema 2.55"

    --8<-- "src/course/respuestas/cap02/desarrollo/problema_2_55.md"

??? example "Código del problema 2.55"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap02/problemas/problema_2_55.cir"
        ```

    === "Python"

        ```python title="problema_2_55.py"
        --8<-- "src/course/respuestas/cap02/problemas/problema_2_55.py"
        ```

    === "Octave"

        ```matlab title="problema_2_55.m"
        --8<-- "src/course/respuestas/cap02/problemas/problema_2_55.m"
        ```

</div>

<div class="problema" id="p2-56" markdown>

[![Figura 2.120 del libro](img/cap02/fig-2-120.png){ align=right width="160" loading="lazy" }](img/cap02/fig-2-120.png)

**2.56** — V = 42.18 V

Delta A–B–C a estrella y divisor de tensión.

??? note "Desarrollo del problema 2.56"

    --8<-- "src/course/respuestas/cap02/desarrollo/problema_2_56.md"

??? example "Código del problema 2.56"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap02/problemas/problema_2_56.cir"
        ```

    === "Python"

        ```python title="problema_2_56.py"
        --8<-- "src/course/respuestas/cap02/problemas/problema_2_56.py"
        ```

    === "Octave"

        ```matlab title="problema_2_56.m"
        --8<-- "src/course/respuestas/cap02/problemas/problema_2_56.m"
        ```

</div>

<div class="problema" id="p2-57" markdown>

[![Figura 2.121 del libro](img/cap02/fig-2-121.png){ align=right width="160" loading="lazy" }](img/cap02/fig-2-121.png)

**2.57** — Req = 12.21 Ω; I = 1.638 A

Análisis nodal inyectando 1 A entre A y la referencia; I = 20/Req.

??? note "Desarrollo del problema 2.57"

    --8<-- "src/course/respuestas/cap02/desarrollo/problema_2_57.md"

??? example "Código del problema 2.57"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap02/problemas/problema_2_57.cir"
        ```

    === "Python"

        ```python title="problema_2_57.py"
        --8<-- "src/course/respuestas/cap02/problemas/problema_2_57.py"
        ```

    === "Octave"

        ```matlab title="problema_2_57.m"
        --8<-- "src/course/respuestas/cap02/problemas/problema_2_57.m"
        ```

</div>

## Sección 2.8

<div class="problema" id="p2-58" markdown>

[![Figura 2.122 del libro](img/cap02/fig-2-122.png){ align=right width="160" loading="lazy" }](img/cap02/fig-2-122.png)

**2.58** — Vs = 210 V

LCK en el paralelo con la lámpara a 120 V; LTK en la malla.

??? note "Desarrollo del problema 2.58"

    --8<-- "src/course/respuestas/cap02/desarrollo/problema_2_58.md"

??? example "Código del problema 2.58"

    === "Python"

        ```python title="problema_2_58.py"
        --8<-- "src/course/respuestas/cap02/problemas/problema_2_58.py"
        ```

    === "Octave"

        ```matlab title="problema_2_58.m"
        --8<-- "src/course/respuestas/cap02/problemas/problema_2_58.m"
        ```

</div>

<div class="problema" id="p2-59" markdown>

[![Figura 2.123 del libro](img/cap02/fig-2-123.png){ align=right width="160" loading="lazy" }](img/cap02/fig-2-123.png)

**2.59** — I = 1.2 A

Conservación de la potencia: la fuente entrega 120 W = 100 V·I. *Nota: Se toman 30, 40 y 50 W como las potencias que las lámparas absorben en este circuito.*

??? note "Desarrollo del problema 2.59"

    --8<-- "src/course/respuestas/cap02/desarrollo/problema_2_59.md"

??? example "Código del problema 2.59"

    === "Python"

        ```python title="problema_2_59.py"
        --8<-- "src/course/respuestas/cap02/problemas/problema_2_59.py"
        ```

    === "Octave"

        ```matlab title="problema_2_59.m"
        --8<-- "src/course/respuestas/cap02/problemas/problema_2_59.m"
        ```

</div>

<div class="problema" id="p2-60" markdown>

[![Esquema del problema 2.60](img/cap02/esquema-problema-2-60.png){ align=right width="160" loading="lazy" }](img/cap02/esquema-problema-2-60.png)

**2.60** — I 30 W = 4.8 A; I 40 W = 3.6 A; I 50 W = 2.88 A

R = p/I² con la corriente del 2.59; en paralelo cada una recibe 100 V: I = 100/R. *Nota: Se conservan las resistencias deducidas en el 2.59. Si 30, 40 y 50 W fueran en cambio los valores nominales a 100 V, las corrientes serían p/100: 0.3, 0.4 y 0.5 A.*

??? note "Desarrollo del problema 2.60"

    --8<-- "src/course/respuestas/cap02/desarrollo/problema_2_60.md"

??? example "Código del problema 2.60"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap02/problemas/problema_2_60.cir"
        ```

    === "Python"

        ```python title="problema_2_60.py"
        --8<-- "src/course/respuestas/cap02/problemas/problema_2_60.py"
        ```

    === "Octave"

        ```matlab title="problema_2_60.m"
        --8<-- "src/course/respuestas/cap02/problemas/problema_2_60.m"
        ```

</div>

<div class="problema" id="p2-61" markdown>

[![Figura 2.124 del libro](img/cap02/fig-2-124.png){ align=right width="160" loading="lazy" }](img/cap02/fig-2-124.png)

**2.61** — lámparas = R1 y R3; I = 1.255 A; costo = 1.35 USD

Seis pares posibles: I = √(70/(Rx ∥ Ry)) debe quedar entre 1.14 y 1.26 A; se elige el más barato. *Nota: La fuente se toma como de potencia fija, 70 W. También cumplen R2 y R3, dos R2 o dos R3, pero cuestan más; la elección incluye la lámpara de tamaño no estándar.*

??? note "Desarrollo del problema 2.61"

    --8<-- "src/course/respuestas/cap02/desarrollo/problema_2_61.md"

??? example "Código del problema 2.61"

    === "Python"

        ```python title="problema_2_61.py"
        --8<-- "src/course/respuestas/cap02/problemas/problema_2_61.py"
        ```

    === "Octave"

        ```matlab title="problema_2_61.m"
        --8<-- "src/course/respuestas/cap02/problemas/problema_2_61.m"
        ```

</div>

<div class="problema" id="p2-62" markdown>

[![Figura 2.125 del libro](img/cap02/fig-2-125.png){ align=right width="160" loading="lazy" }](img/cap02/fig-2-125.png)

**2.62** — p = 1100 W; W = 4015 kWh; costo anual = 240.9 USD

p = Σ v·i; W = p·t; costo = W·tarifa de 6 centavos por kWh.

??? note "Desarrollo del problema 2.62"

    --8<-- "src/course/respuestas/cap02/desarrollo/problema_2_62.md"

??? example "Código del problema 2.62"

    === "Python"

        ```python title="problema_2_62.py"
        --8<-- "src/course/respuestas/cap02/problemas/problema_2_62.py"
        ```

    === "Octave"

        ```matlab title="problema_2_62.m"
        --8<-- "src/course/respuestas/cap02/problemas/problema_2_62.m"
        ```

</div>

<div class="problema" id="p2-63" markdown>

[![Esquema del problema 2.63](img/cap02/esquema-problema-2-63.png){ align=right width="160" loading="lazy" }](img/cap02/esquema-problema-2-63.png)

**2.63** — R derivación = 0.04002 Ω; p derivación = 0.9996 W

En paralelo con el medidor: misma tensión (0.2 V); la derivación lleva el resto de la corriente.

??? note "Desarrollo del problema 2.63"

    --8<-- "src/course/respuestas/cap02/desarrollo/problema_2_63.md"

??? example "Código del problema 2.63"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap02/problemas/problema_2_63.cir"
        ```

    === "Python"

        ```python title="problema_2_63.py"
        --8<-- "src/course/respuestas/cap02/problemas/problema_2_63.py"
        ```

    === "Octave"

        ```matlab title="problema_2_63.m"
        --8<-- "src/course/respuestas/cap02/problemas/problema_2_63.m"
        ```

</div>

<div class="problema" id="p2-64" markdown>

[![Figura 2.126 del libro](img/cap02/fig-2-126.png){ align=right width="160" loading="lazy" }](img/cap02/fig-2-126.png)

**2.64** — R = 11 Ω; Rx = 99 Ω

Con Rx = 0 circula la corriente máxima; con Rx al máximo, la mínima.

??? note "Desarrollo del problema 2.64"

    --8<-- "src/course/respuestas/cap02/desarrollo/problema_2_64.md"

??? example "Código del problema 2.64"

    === "Python"

        ```python title="problema_2_64.py"
        --8<-- "src/course/respuestas/cap02/problemas/problema_2_64.py"
        ```

    === "Octave"

        ```matlab title="problema_2_64.m"
        --8<-- "src/course/respuestas/cap02/problemas/problema_2_64.m"
        ```

</div>

<div class="problema" id="p2-65" markdown>

[![Esquema del problema 2.65](img/cap02/esquema-problema-2-65.png){ align=right width="160" loading="lazy" }](img/cap02/esquema-problema-2-65.png)

**2.65** — Rn = 4000 Ω

Rn = Vfe/Ife − Rm.

??? note "Desarrollo del problema 2.65"

    --8<-- "src/course/respuestas/cap02/desarrollo/problema_2_65.md"

??? example "Código del problema 2.65"

    === "Python"

        ```python title="problema_2_65.py"
        --8<-- "src/course/respuestas/cap02/problemas/problema_2_65.py"
        ```

    === "Octave"

        ```matlab title="problema_2_65.m"
        --8<-- "src/course/respuestas/cap02/problemas/problema_2_65.m"
        ```

</div>

<div class="problema" id="p2-66" markdown>

[![Esquema del problema 2.66](img/cap02/esquema-problema-2-66.png){ align=right width="160" loading="lazy" }](img/cap02/esquema-problema-2-66.png)

**2.66** — a) Rn = 800 kΩ; b) p = 2 mW

Ife = 1/(20 kΩ/V) = 50 μA; Rn = 50/Ife − Rm; p = Ife²·Rn.

??? note "Desarrollo del problema 2.66"

    --8<-- "src/course/respuestas/cap02/desarrollo/problema_2_66.md"

??? example "Código del problema 2.66"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap02/problemas/problema_2_66.cir"
        ```

    === "Python"

        ```python title="problema_2_66.py"
        --8<-- "src/course/respuestas/cap02/problemas/problema_2_66.py"
        ```

    === "Octave"

        ```matlab title="problema_2_66.m"
        --8<-- "src/course/respuestas/cap02/problemas/problema_2_66.m"
        ```

</div>

<div class="problema" id="p2-67" markdown>

[![Figura 2.127 del libro](img/cap02/fig-2-127.png){ align=right width="160" loading="lazy" }](img/cap02/fig-2-127.png)

**2.67** — a) Vo = 4 V; b) Vo' = 2.857 V; c) error 6 kΩ = 28.57 %; d) error 36 kΩ = 6.25 %

Divisor de corriente; el voltímetro queda en paralelo con 4 kΩ.

??? note "Desarrollo del problema 2.67"

    --8<-- "src/course/respuestas/cap02/desarrollo/problema_2_67.md"

??? example "Código del problema 2.67"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap02/problemas/problema_2_67.cir"
        ```

    === "Python"

        ```python title="problema_2_67.py"
        --8<-- "src/course/respuestas/cap02/problemas/problema_2_67.py"
        ```

    === "Octave"

        ```matlab title="problema_2_67.m"
        --8<-- "src/course/respuestas/cap02/problemas/problema_2_67.m"
        ```

</div>

<div class="problema" id="p2-68" markdown>

[![Figura 2.128 del libro](img/cap02/fig-2-128.png){ align=right width="160" loading="lazy" }](img/cap02/fig-2-128.png)

**2.68** — a) I = 0.1 A; b) I' = 0.09756 A; c) error = 2.439 %

Reducción serie-paralelo con y sin el 1 Ω del amperímetro.

??? note "Desarrollo del problema 2.68"

    --8<-- "src/course/respuestas/cap02/desarrollo/problema_2_68.md"

??? example "Código del problema 2.68"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap02/problemas/problema_2_68.cir"
        ```

    === "Python"

        ```python title="problema_2_68.py"
        --8<-- "src/course/respuestas/cap02/problemas/problema_2_68.py"
        ```

    === "Octave"

        ```matlab title="problema_2_68.m"
        --8<-- "src/course/respuestas/cap02/problemas/problema_2_68.m"
        ```

</div>

<div class="problema" id="p2-69" markdown>

[![Figura 2.129 del libro](img/cap02/fig-2-129.png){ align=right width="160" loading="lazy" }](img/cap02/fig-2-129.png)

**2.69** — a) Vo sin medidor = 1.29 V; a) Vo con medidor = 1.278 V; b) Vo sin medidor = 10 V; b) Vo con medidor = 9.302 V; c) Vo sin medidor = 30.77 V; c) Vo con medidor = 25 V

Divisor de tensión; el medidor pone 100 kΩ en paralelo con R2.

??? note "Desarrollo del problema 2.69"

    --8<-- "src/course/respuestas/cap02/desarrollo/problema_2_69.md"

??? example "Código del problema 2.69"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap02/problemas/problema_2_69.cir"
        ```

    === "Python"

        ```python title="problema_2_69.py"
        --8<-- "src/course/respuestas/cap02/problemas/problema_2_69.py"
        ```

    === "Octave"

        ```matlab title="problema_2_69.m"
        --8<-- "src/course/respuestas/cap02/problemas/problema_2_69.m"
        ```

</div>

<div class="problema" id="p2-70" markdown>

[![Figura 2.130 del libro](img/cap02/fig-2-130.png){ align=right width="160" loading="lazy" }](img/cap02/fig-2-130.png)

**2.70** — a) va = 15 V; a) vb = 10 V; a) vab = 5 V; b) va = 0 V; b) vb = −5 V; b) vo = −15 V; b) vab = 5 V

Divisores de tensión; al mover la tierra se resta va a todas las tensiones de nodo.

??? note "Desarrollo del problema 2.70"

    --8<-- "src/course/respuestas/cap02/desarrollo/problema_2_70.md"

??? example "Código del problema 2.70"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap02/problemas/problema_2_70.cir"
        ```

    === "Python"

        ```python title="problema_2_70.py"
        --8<-- "src/course/respuestas/cap02/problemas/problema_2_70.py"
        ```

    === "Octave"

        ```matlab title="problema_2_70.m"
        --8<-- "src/course/respuestas/cap02/problemas/problema_2_70.m"
        ```

</div>

<div class="problema" id="p2-71" markdown>

[![Figura 2.131 del libro](img/cap02/fig-2-131.png){ align=right width="160" loading="lazy" }](img/cap02/fig-2-131.png)

**2.71** — RL = 10 Ω

Ley de Ohm en la malla: RL = Vs/iL − R1.

??? note "Desarrollo del problema 2.71"

    --8<-- "src/course/respuestas/cap02/desarrollo/problema_2_71.md"

??? example "Código del problema 2.71"

    === "Python"

        ```python title="problema_2_71.py"
        --8<-- "src/course/respuestas/cap02/problemas/problema_2_71.py"
        ```

    === "Octave"

        ```matlab title="problema_2_71.m"
        --8<-- "src/course/respuestas/cap02/problemas/problema_2_71.m"
        ```

</div>

<div class="problema" id="p2-72" markdown>

[![Figura 2.132 del libro](img/cap02/fig-2-132.png){ align=right width="160" loading="lazy" }](img/cap02/fig-2-132.png)

**2.72** — Vo = 5 V

Puente simétrico (sin corriente en el 2 Ω); divisor.

??? note "Desarrollo del problema 2.72"

    --8<-- "src/course/respuestas/cap02/desarrollo/problema_2_72.md"

??? example "Código del problema 2.72"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap02/problemas/problema_2_72.cir"
        ```

    === "Python"

        ```python title="problema_2_72.py"
        --8<-- "src/course/respuestas/cap02/problemas/problema_2_72.py"
        ```

    === "Octave"

        ```matlab title="problema_2_72.m"
        --8<-- "src/course/respuestas/cap02/problemas/problema_2_72.m"
        ```

</div>

<div class="problema" id="p2-73" markdown>

[![Figura 2.133 del libro](img/cap02/fig-2-133.png){ align=right width="160" loading="lazy" }](img/cap02/fig-2-133.png)

**2.73** — Rx = 45 Ω

Divisor de corriente: I/2 en cada rama si R = 20 + Rx.

??? note "Desarrollo del problema 2.73"

    --8<-- "src/course/respuestas/cap02/desarrollo/problema_2_73.md"

??? example "Código del problema 2.73"

    === "Python"

        ```python title="problema_2_73.py"
        --8<-- "src/course/respuestas/cap02/problemas/problema_2_73.py"
        ```

    === "Octave"

        ```matlab title="problema_2_73.m"
        --8<-- "src/course/respuestas/cap02/problemas/problema_2_73.m"
        ```

</div>

<div class="problema" id="p2-74" markdown>

[![Figura 2.134 del libro](img/cap02/fig-2-134.png){ align=right width="160" loading="lazy" }](img/cap02/fig-2-134.png)

**2.74** — R1 = 4 Ω; R2 = 0.8 Ω; R3 = 1.17 Ω

Alta: sólo R3; media: R2 + R3; baja: R1 + R2 + R3. R total = 6 V/I menos fusible y motor.

??? note "Desarrollo del problema 2.74"

    --8<-- "src/course/respuestas/cap02/desarrollo/problema_2_74.md"

??? example "Código del problema 2.74"

    === "Python"

        ```python title="problema_2_74.py"
        --8<-- "src/course/respuestas/cap02/problemas/problema_2_74.py"
        ```

    === "Octave"

        ```matlab title="problema_2_74.m"
        --8<-- "src/course/respuestas/cap02/problemas/problema_2_74.m"
        ```

</div>

<div class="problema" id="p2-75" markdown>

[![Figura 2.135 del libro](img/cap02/fig-2-135.png){ align=right width="160" loading="lazy" }](img/cap02/fig-2-135.png)

**2.75** — Rab = 2 Ω

Cada puente es simétrico (1 Ω): su rama central no conduce y vale 2 ∥ 2 = 1 Ω, nivel por nivel.

??? note "Desarrollo del problema 2.75"

    --8<-- "src/course/respuestas/cap02/desarrollo/problema_2_75.md"

??? example "Código del problema 2.75"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap02/problemas/problema_2_75.cir"
        ```

    === "Python"

        ```python title="problema_2_75.py"
        --8<-- "src/course/respuestas/cap02/problemas/problema_2_75.py"
        ```

    === "Octave"

        ```matlab title="problema_2_75.m"
        --8<-- "src/course/respuestas/cap02/problemas/problema_2_75.m"
        ```

</div>

## Mayor extensión

<div class="problema" id="p2-76" markdown>

[![Figura 2.136 del libro](img/cap02/fig-2-136.png){ align=right width="160" loading="lazy" }](img/cap02/fig-2-136.png)

**2.76** — Rab = 2 Ω

Puentes simétricos anidados: cada uno vale 1 Ω visto desde su entrada; Rab = 1 + 1.

??? note "Desarrollo del problema 2.76"

    --8<-- "src/course/respuestas/cap02/desarrollo/problema_2_76.md"

??? example "Código del problema 2.76"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap02/problemas/problema_2_76.cir"
        ```

    === "Python"

        ```python title="problema_2_76.py"
        --8<-- "src/course/respuestas/cap02/problemas/problema_2_76.py"
        ```

    === "Octave"

        ```matlab title="problema_2_76.m"
        --8<-- "src/course/respuestas/cap02/problemas/problema_2_76.m"
        ```

</div>

<div class="problema" id="p2-77" markdown>

**2.77** — a) 5 Ω = 20 ∥ 20 ∥ 20 ∥ 20 (4 resistores); b) 311.8 Ω = 300 + 1.8 + 20 ∥ 20 (4 resistores); c) 40 kΩ = 24k + 24k ∥ (24k + 24k) (4 resistores); d) 52.32 kΩ = 56k ∥ 56k + 24k + 300 + 20 (5 resistores)

Búsqueda exhaustiva de combinaciones serie-paralelo con 1, 2, … resistores; la primera exacta. *Nota: Hay otras combinaciones con el mismo número mínimo de resistores; ninguna usa menos.*

??? note "Desarrollo del problema 2.77"

    --8<-- "src/course/respuestas/cap02/desarrollo/problema_2_77.md"

??? example "Código del problema 2.77"

    === "Python"

        ```python title="problema_2_77.py"
        --8<-- "src/course/respuestas/cap02/problemas/problema_2_77.py"
        ```

    === "Octave"

        ```matlab title="problema_2_77.m"
        --8<-- "src/course/respuestas/cap02/problemas/problema_2_77.m"
        ```

</div>

<div class="problema" id="p2-78" markdown>

[![Figura 2.137 del libro](img/cap02/fig-2-137.png){ align=right width="160" loading="lazy" }](img/cap02/fig-2-137.png)

**2.78** — vo/vs = $\dfrac{1-\alpha}{2-\alpha}$

El cursor unido a tierra anula αR; divisor de tensión entre R y (1 − α)R.

??? note "Desarrollo del problema 2.78"

    --8<-- "src/course/respuestas/cap02/desarrollo/problema_2_78.md"

??? example "Código del problema 2.78"

    === "Python"

        ```python title="problema_2_78.py"
        --8<-- "src/course/respuestas/cap02/problemas/problema_2_78.py"
        ```

    === "Octave"

        ```matlab title="problema_2_78.m"
        --8<-- "src/course/respuestas/cap02/problemas/problema_2_78.m"
        ```

</div>

<div class="problema" id="p2-79" markdown>

[![Figura 2.138 del libro](img/cap02/fig-2-138.png){ align=right width="160" loading="lazy" }](img/cap02/fig-2-138.png)

**2.79** — Rx = 75 Ω

i = p/v = 40 mA; Rx toma los 3 V restantes.

??? note "Desarrollo del problema 2.79"

    --8<-- "src/course/respuestas/cap02/desarrollo/problema_2_79.md"

??? example "Código del problema 2.79"

    === "Python"

        ```python title="problema_2_79.py"
        --8<-- "src/course/respuestas/cap02/problemas/problema_2_79.py"
        ```

    === "Octave"

        ```matlab title="problema_2_79.m"
        --8<-- "src/course/respuestas/cap02/problemas/problema_2_79.m"
        ```

</div>

<div class="problema" id="p2-80" markdown>

[![Figura 2.139 del libro](img/cap02/fig-2-139.png){ align=right width="160" loading="lazy" }](img/cap02/fig-2-139.png)

**2.80** — p 4 Ω = 30 W

Con la misma tensión de salida, p = v²/R: v² = 120 V². *Nota: Se modela el amplificador como una fuente de tensión ideal (sin resistencia interna).*

??? note "Desarrollo del problema 2.80"

    --8<-- "src/course/respuestas/cap02/desarrollo/problema_2_80.md"

??? example "Código del problema 2.80"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap02/problemas/problema_2_80.cir"
        ```

    === "Python"

        ```python title="problema_2_80.py"
        --8<-- "src/course/respuestas/cap02/problemas/problema_2_80.py"
        ```

    === "Octave"

        ```matlab title="problema_2_80.m"
        --8<-- "src/course/respuestas/cap02/problemas/problema_2_80.m"
        ```

</div>

<div class="problema" id="p2-81" markdown>

[![Figura 2.140 del libro](img/cap02/fig-2-140.png){ align=right width="160" loading="lazy" }](img/cap02/fig-2-140.png)

**2.81** — R1 = 38 kΩ; R2 = 3.333 kΩ

Rp = R2 ∥ 5k = 0.05·Req = 2 kΩ; R1 = Req − Rp.

??? note "Desarrollo del problema 2.81"

    --8<-- "src/course/respuestas/cap02/desarrollo/problema_2_81.md"

??? example "Código del problema 2.81"

    === "Python"

        ```python title="problema_2_81.py"
        --8<-- "src/course/respuestas/cap02/problemas/problema_2_81.py"
        ```

    === "Octave"

        ```matlab title="problema_2_81.m"
        --8<-- "src/course/respuestas/cap02/problemas/problema_2_81.m"
        ```

</div>

<div class="problema" id="p2-82" markdown>

[![Figura 2.141 del libro](img/cap02/fig-2-141.png){ align=right width="160" loading="lazy" }](img/cap02/fig-2-141.png)

**2.82** — a) R12 = 88.33 Ω; b) R13 = 108.3 Ω; c) R14 = 100 Ω

Los terminales libres no conducen: serie-paralelo entre los dos elegidos. *Nota: El rectángulo del dibujo es el contorno del encapsulado (la muesca lo indica), no un conductor.*

??? note "Desarrollo del problema 2.82"

    --8<-- "src/course/respuestas/cap02/desarrollo/problema_2_82.md"

??? example "Código del problema 2.82"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap02/problemas/problema_2_82.cir"
        ```

    === "Python"

        ```python title="problema_2_82.py"
        --8<-- "src/course/respuestas/cap02/problemas/problema_2_82.py"
        ```

    === "Octave"

        ```matlab title="problema_2_82.m"
        --8<-- "src/course/respuestas/cap02/problemas/problema_2_82.m"
        ```

</div>

<div class="problema" id="p2-83" markdown>

[![Figura 2.142 del libro](img/cap02/fig-2-142.png){ align=right width="160" loading="lazy" }](img/cap02/fig-2-142.png)

**2.83** — R1 = 500 Ω; R2 = 360 Ω; I fusible = 49.79 mA; V dispositivo 1 = 8.963 V; V dispositivo 2 = 23.9 V

Divisor R1–R2 diseñado sin la caída del fusible; luego se verifica con ella por análisis nodal. *Nota: Es un diseño posible entre muchos: cualquier corriente de R2 hasta 35 mA respeta el fusible. Los 2 Ω del fusible bajan las tensiones a unos 23.9 V y 8.96 V, menos de 0.5 % de error.*

??? note "Desarrollo del problema 2.83"

    --8<-- "src/course/respuestas/cap02/desarrollo/problema_2_83.md"

??? example "Código del problema 2.83"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap02/problemas/problema_2_83.cir"
        ```

    === "Python"

        ```python title="problema_2_83.py"
        --8<-- "src/course/respuestas/cap02/problemas/problema_2_83.py"
        ```

    === "Octave"

        ```matlab title="problema_2_83.m"
        --8<-- "src/course/respuestas/cap02/problemas/problema_2_83.m"
        ```

</div>
