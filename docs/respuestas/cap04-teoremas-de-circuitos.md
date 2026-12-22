# Respuestas del capítulo 4: Teoremas de circuitos

Respuestas de todos los problemas de fin de capítulo, calculadas con las soluciones de
`src/course/respuestas/cap04/soluciones_cap04.py` y verificadas por sus pruebas.
No provienen del apéndice de respuestas del libro.
Las magnitudes van en unidades del SI.
La caja «Código del problema» de cada problema trae su planteo en ngspice (si tiene un circuito), Python
y Octave: tres programas sueltos, que se pueden copiar y correr por separado, y que las pruebas comparan
con estas respuestas.
Los problemas desarrollados tienen además la caja «Desarrollo del problema», con el planteo, las
ecuaciones, la solución y su verificación.

## Sección 4.2

<div class="problema" id="p4-1" markdown>

[![Figura 4.69 del libro](img/cap04/fig-4-69.png){ align=right width="160" loading="lazy" }](img/cap04/fig-4-69.png)

**4.1** — io con 1 V = 0.1 A; io con 10 V = 1 A

Reducción serie-paralelo con 1 V (Req = 1 + 8∥8 = 5 Ω) y linealidad: io crece con la fuente.

??? note "Desarrollo del problema 4.1"

    --8<-- "src/course/respuestas/cap04/desarrollo/problema_4_1.md"

??? example "Código del problema 4.1"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap04/problemas/problema_4_1.cir"
        ```

    === "Python"

        ```python title="problema_4_1.py"
        --8<-- "src/course/respuestas/cap04/problemas/problema_4_1.py"
        ```

    === "Octave"

        ```matlab title="problema_4_1.m"
        --8<-- "src/course/respuestas/cap04/problemas/problema_4_1.m"
        ```

</div>

<div class="problema" id="p4-2" markdown>

[![Figura 4.70 del libro](img/cap04/fig-4-70.png){ align=right width="160" loading="lazy" }](img/cap04/fig-4-70.png)

**4.2** — vo con 1 A = 0.5 V; vo con 1 µA = 0.5 µV

Divisores de corriente en la escalera con 1 A; por linealidad, 1 µA da una tensión un millón de veces menor.

??? note "Desarrollo del problema 4.2"

    --8<-- "src/course/respuestas/cap04/desarrollo/problema_4_2.md"

??? example "Código del problema 4.2"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap04/problemas/problema_4_2.cir"
        ```

    === "Python"

        ```python title="problema_4_2.py"
        --8<-- "src/course/respuestas/cap04/problemas/problema_4_2.py"
        ```

    === "Octave"

        ```matlab title="problema_4_2.m"
        --8<-- "src/course/respuestas/cap04/problemas/problema_4_2.m"
        ```

</div>

<div class="problema" id="p4-3" markdown>

[![Figura 4.71 del libro](img/cap04/fig-4-71.png){ align=right width="160" loading="lazy" }](img/cap04/fig-4-71.png)

**4.3** — a) vo = 0.5 V; a) io = 0.5 A; b) vo = 5 V; b) io = 5 A; c) vo = 5 V; c) io = 0.5 A

Análisis nodal en b y d con vs = 1 V; luego linealidad y escalado de las resistencias.

??? note "Desarrollo del problema 4.3"

    --8<-- "src/course/respuestas/cap04/desarrollo/problema_4_3.md"

??? example "Código del problema 4.3"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap04/problemas/problema_4_3.cir"
        ```

    === "Python"

        ```python title="problema_4_3.py"
        --8<-- "src/course/respuestas/cap04/problemas/problema_4_3.py"
        ```

    === "Octave"

        ```matlab title="problema_4_3.m"
        --8<-- "src/course/respuestas/cap04/problemas/problema_4_3.m"
        ```

</div>

<div class="problema" id="p4-4" markdown>

[![Figura 4.72 del libro](img/cap04/fig-4-72.png){ align=right width="160" loading="lazy" }](img/cap04/fig-4-72.png)

**4.4** — io = 1.5 A

Se supone io = 1 A: se requiere una fuente de 6 A; por linealidad io = 9/6.

??? note "Desarrollo del problema 4.4"

    --8<-- "src/course/respuestas/cap04/desarrollo/problema_4_4.md"

??? example "Código del problema 4.4"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap04/problemas/problema_4_4.cir"
        ```

    === "Python"

        ```python title="problema_4_4.py"
        --8<-- "src/course/respuestas/cap04/problemas/problema_4_4.py"
        ```

    === "Octave"

        ```matlab title="problema_4_4.m"
        --8<-- "src/course/respuestas/cap04/problemas/problema_4_4.m"
        ```

</div>

<div class="problema" id="p4-5" markdown>

[![Figura 4.73 del libro](img/cap04/fig-4-73.png){ align=right width="160" loading="lazy" }](img/cap04/fig-4-73.png)

**4.5** — vo = 4.5 V

Con vo = 1 V la fuente debería valer 3.333 V; por linealidad vo = 15/3.333.

??? note "Desarrollo del problema 4.5"

    --8<-- "src/course/respuestas/cap04/desarrollo/problema_4_5.md"

??? example "Código del problema 4.5"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap04/problemas/problema_4_5.cir"
        ```

    === "Python"

        ```python title="problema_4_5.py"
        --8<-- "src/course/respuestas/cap04/problemas/problema_4_5.py"
        ```

    === "Octave"

        ```matlab title="problema_4_5.m"
        --8<-- "src/course/respuestas/cap04/problemas/problema_4_5.m"
        ```

</div>

<div class="problema" id="p4-6" markdown>

[![Figura 4.74 del libro](img/cap04/fig-4-74.png){ align=right width="160" loading="lazy" }](img/cap04/fig-4-74.png)

**4.6** — experimento 2: Vs = 48 V; experimento 3: Vo = 0.3333 V; experimento 4: Vs = −6 V

Linealidad: Vo = k·Vs con k = 4/12 = 1/3. *Nota: El encabezado de la tabla repite Vs en la columna de salida; se lee como Vo.*

??? note "Desarrollo del problema 4.6"

    --8<-- "src/course/respuestas/cap04/desarrollo/problema_4_6.md"

??? example "Código del problema 4.6"

    === "Python"

        ```python title="problema_4_6.py"
        --8<-- "src/course/respuestas/cap04/problemas/problema_4_6.py"
        ```

    === "Octave"

        ```matlab title="problema_4_6.m"
        --8<-- "src/course/respuestas/cap04/problemas/problema_4_6.m"
        ```

</div>

<div class="problema" id="p4-7" markdown>

[![Figura 4.75 del libro](img/cap04/fig-4-75.png){ align=right width="160" loading="lazy" }](img/cap04/fig-4-75.png)

**4.7** — Vo = 0.8889 V

Con Vo = 1 V la fuente debería valer 4.5 V; por linealidad Vo = 4/4.5.

??? note "Desarrollo del problema 4.7"

    --8<-- "src/course/respuestas/cap04/desarrollo/problema_4_7.md"

??? example "Código del problema 4.7"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap04/problemas/problema_4_7.cir"
        ```

    === "Python"

        ```python title="problema_4_7.py"
        --8<-- "src/course/respuestas/cap04/problemas/problema_4_7.py"
        ```

    === "Octave"

        ```matlab title="problema_4_7.m"
        --8<-- "src/course/respuestas/cap04/problemas/problema_4_7.m"
        ```

</div>

## Sección 4.3

<div class="problema" id="p4-8" markdown>

[![Figura 4.76 del libro](img/cap04/fig-4-76.png){ align=right width="160" loading="lazy" }](img/cap04/fig-4-76.png)

**4.8** — Vo = 4.154 V; Vo por 9 V = 2.077 V; Vo por 3 V = 2.077 V

Superposición: cada fuente sola ve un divisor de tensión hacia el nodo Vo.

??? note "Desarrollo del problema 4.8"

    --8<-- "src/course/respuestas/cap04/desarrollo/problema_4_8.md"

??? example "Código del problema 4.8"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap04/problemas/problema_4_8.cir"
        ```

    === "Python"

        ```python title="problema_4_8.py"
        --8<-- "src/course/respuestas/cap04/problemas/problema_4_8.py"
        ```

    === "Octave"

        ```matlab title="problema_4_8.m"
        --8<-- "src/course/respuestas/cap04/problemas/problema_4_8.m"
        ```

</div>

<div class="problema" id="p4-9" markdown>

[![Figura 4.77 del libro](img/cap04/fig-4-77.png){ align=right width="160" loading="lazy" }](img/cap04/fig-4-77.png)

**4.9** — vo = 7 V; vo por 6 A = 4 V; vo por 18 V = 3 V

Superposición: divisor de corriente para la fuente de 6 A y divisor de tensión para la de 18 V.

??? note "Desarrollo del problema 4.9"

    --8<-- "src/course/respuestas/cap04/desarrollo/problema_4_9.md"

??? example "Código del problema 4.9"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap04/problemas/problema_4_9.cir"
        ```

    === "Python"

        ```python title="problema_4_9.py"
        --8<-- "src/course/respuestas/cap04/problemas/problema_4_9.py"
        ```

    === "Octave"

        ```matlab title="problema_4_9.m"
        --8<-- "src/course/respuestas/cap04/problemas/problema_4_9.m"
        ```

</div>

<div class="problema" id="p4-10" markdown>

[![Figura 4.78 del libro](img/cap04/fig-4-78.png){ align=right width="160" loading="lazy" }](img/cap04/fig-4-78.png)

**4.10** — Vab = 6 V; Vab por 4 V = 1 V; Vab por 2 A = 5 V

Superposición con la fuente dependiente activa; en cada caso, LTK en la única malla: Vab = vx − 3Vab.

??? note "Desarrollo del problema 4.10"

    --8<-- "src/course/respuestas/cap04/desarrollo/problema_4_10.md"

??? example "Código del problema 4.10"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap04/problemas/problema_4_10.cir"
        ```

    === "Python"

        ```python title="problema_4_10.py"
        --8<-- "src/course/respuestas/cap04/problemas/problema_4_10.py"
        ```

    === "Octave"

        ```matlab title="problema_4_10.m"
        --8<-- "src/course/respuestas/cap04/problemas/problema_4_10.m"
        ```

</div>

<div class="problema" id="p4-11" markdown>

[![Figura 4.79 del libro](img/cap04/fig-4-79.png){ align=right width="160" loading="lazy" }](img/cap04/fig-4-79.png)

**4.11** — io = 1.8 A; io por 6 A = 1.6 A; io por 30 V = 0.2 A; vo = 18 V; vo por 6 A = 16 V; vo por 30 V = 2 V

Superposición con la fuente dependiente activa: análisis nodal en L y M para cada fuente.

??? note "Desarrollo del problema 4.11"

    --8<-- "src/course/respuestas/cap04/desarrollo/problema_4_11.md"

??? example "Código del problema 4.11"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap04/problemas/problema_4_11.cir"
        ```

    === "Python"

        ```python title="problema_4_11.py"
        --8<-- "src/course/respuestas/cap04/problemas/problema_4_11.py"
        ```

    === "Octave"

        ```matlab title="problema_4_11.m"
        --8<-- "src/course/respuestas/cap04/problemas/problema_4_11.m"
        ```

</div>

<div class="problema" id="p4-12" markdown>

[![Figura 4.80 del libro](img/cap04/fig-4-80.png){ align=right width="160" loading="lazy" }](img/cap04/fig-4-80.png)

**4.12** — vo = −0.125 V; vo por 12 V = 2 V; vo por 19 V = −7.125 V; vo por 2 A = 5 V

Superposición: análisis nodal en B y C con una fuente por vez.

??? note "Desarrollo del problema 4.12"

    --8<-- "src/course/respuestas/cap04/desarrollo/problema_4_12.md"

??? example "Código del problema 4.12"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap04/problemas/problema_4_12.cir"
        ```

    === "Python"

        ```python title="problema_4_12.py"
        --8<-- "src/course/respuestas/cap04/problemas/problema_4_12.py"
        ```

    === "Octave"

        ```matlab title="problema_4_12.m"
        --8<-- "src/course/respuestas/cap04/problemas/problema_4_12.m"
        ```

</div>

<div class="problema" id="p4-13" markdown>

[![Figura 4.81 del libro](img/cap04/fig-4-81.png){ align=right width="160" loading="lazy" }](img/cap04/fig-4-81.png)

**4.13** — vo = 8.696 V; vo por 2 A = 4.348 V; vo por 4 A = 6.957 V; vo por 12 V = −2.609 V

Superposición: las fuentes de corriente reparten su corriente entre 10 Ω y 8 Ω + 5 Ω; la de 12 V ve el divisor 5/(5 + 8 + 10).

??? note "Desarrollo del problema 4.13"

    --8<-- "src/course/respuestas/cap04/desarrollo/problema_4_13.md"

??? example "Código del problema 4.13"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap04/problemas/problema_4_13.cir"
        ```

    === "Python"

        ```python title="problema_4_13.py"
        --8<-- "src/course/respuestas/cap04/problemas/problema_4_13.py"
        ```

    === "Octave"

        ```matlab title="problema_4_13.m"
        --8<-- "src/course/respuestas/cap04/problemas/problema_4_13.m"
        ```

</div>

<div class="problema" id="p4-14" markdown>

[![Figura 4.82 del libro](img/cap04/fig-4-82.png){ align=right width="160" loading="lazy" }](img/cap04/fig-4-82.png)

**4.14** — vo = 8 V; vo por 20 V = 10 V; vo por 2 A = −3 V; vo por 1 A = 1 V

Superposición: análisis nodal en M y R con una fuente por vez.

??? note "Desarrollo del problema 4.14"

    --8<-- "src/course/respuestas/cap04/desarrollo/problema_4_14.md"

??? example "Código del problema 4.14"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap04/problemas/problema_4_14.cir"
        ```

    === "Python"

        ```python title="problema_4_14.py"
        --8<-- "src/course/respuestas/cap04/problemas/problema_4_14.py"
        ```

    === "Octave"

        ```matlab title="problema_4_14.m"
        --8<-- "src/course/respuestas/cap04/problemas/problema_4_14.m"
        ```

</div>

<div class="problema" id="p4-15" markdown>

[![Figura 4.83 del libro](img/cap04/fig-4-83.png){ align=right width="160" loading="lazy" }](img/cap04/fig-4-83.png)

**4.15** — i = 1.875 A; i por 20 V = 2.5 A; i por 2 A = 0.375 A; i por 16 V = −1 A; p 3 Ω = 10.55 W

Superposición para i; la potencia se calcula con la corriente total (p = 3i²), porque no se superpone.

??? note "Desarrollo del problema 4.15"

    --8<-- "src/course/respuestas/cap04/desarrollo/problema_4_15.md"

??? example "Código del problema 4.15"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap04/problemas/problema_4_15.cir"
        ```

    === "Python"

        ```python title="problema_4_15.py"
        --8<-- "src/course/respuestas/cap04/problemas/problema_4_15.py"
        ```

    === "Octave"

        ```matlab title="problema_4_15.m"
        --8<-- "src/course/respuestas/cap04/problemas/problema_4_15.m"
        ```

</div>

<div class="problema" id="p4-16" markdown>

[![Figura 4.84 del libro](img/cap04/fig-4-84.png){ align=right width="160" loading="lazy" }](img/cap04/fig-4-84.png)

**4.16** — io = 0.1111 A; io por 12 V = 1.333 A; io por 4 A = −0.6667 A; io por 2 A = −0.5556 A

Superposición: análisis nodal en b, c y d con una fuente por vez.

??? note "Desarrollo del problema 4.16"

    --8<-- "src/course/respuestas/cap04/desarrollo/problema_4_16.md"

??? example "Código del problema 4.16"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap04/problemas/problema_4_16.cir"
        ```

    === "Python"

        ```python title="problema_4_16.py"
        --8<-- "src/course/respuestas/cap04/problemas/problema_4_16.py"
        ```

    === "Octave"

        ```matlab title="problema_4_16.m"
        --8<-- "src/course/respuestas/cap04/problemas/problema_4_16.m"
        ```

</div>

<div class="problema" id="p4-17" markdown>

[![Figura 4.85 del libro](img/cap04/fig-4-85.png){ align=right width="160" loading="lazy" }](img/cap04/fig-4-85.png)

**4.17** — vx = −8.571 V; vx por 90 V = 14.29 V; vx por 6 A = −17.14 V; vx por 40 V = −5.714 V

Superposición: análisis nodal en b y c con una fuente por vez.

??? note "Desarrollo del problema 4.17"

    --8<-- "src/course/respuestas/cap04/desarrollo/problema_4_17.md"

??? example "Código del problema 4.17"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap04/problemas/problema_4_17.cir"
        ```

    === "Python"

        ```python title="problema_4_17.py"
        --8<-- "src/course/respuestas/cap04/problemas/problema_4_17.py"
        ```

    === "Octave"

        ```matlab title="problema_4_17.m"
        --8<-- "src/course/respuestas/cap04/problemas/problema_4_17.m"
        ```

</div>

<div class="problema" id="p4-18" markdown>

[![Figura 4.86 del libro](img/cap04/fig-4-86.png){ align=right width="160" loading="lazy" }](img/cap04/fig-4-86.png)

**4.18** — Vo = 11.2 V; Vo por 10 V = 8 V; Vo por 2 A = 3.2 V

Superposición con la fuente dependiente activa: análisis nodal en b y c para cada fuente.

??? note "Desarrollo del problema 4.18"

    --8<-- "src/course/respuestas/cap04/desarrollo/problema_4_18.md"

??? example "Código del problema 4.18"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap04/problemas/problema_4_18.cir"
        ```

    === "Python"

        ```python title="problema_4_18.py"
        --8<-- "src/course/respuestas/cap04/problemas/problema_4_18.py"
        ```

    === "Octave"

        ```matlab title="problema_4_18.m"
        --8<-- "src/course/respuestas/cap04/problemas/problema_4_18.m"
        ```

</div>

<div class="problema" id="p4-19" markdown>

[![Figura 4.87 del libro](img/cap04/fig-4-87.png){ align=right width="160" loading="lazy" }](img/cap04/fig-4-87.png)

**4.19** — vx = −26.67 V; vx por 6 A = −16 V; vx por 4 A = −10.67 V

Superposición con la fuente dependiente activa: LCK en el nodo superior, con vBR = 4ix.

??? note "Desarrollo del problema 4.19"

    --8<-- "src/course/respuestas/cap04/desarrollo/problema_4_19.md"

??? example "Código del problema 4.19"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap04/problemas/problema_4_19.cir"
        ```

    === "Python"

        ```python title="problema_4_19.py"
        --8<-- "src/course/respuestas/cap04/problemas/problema_4_19.py"
        ```

    === "Octave"

        ```matlab title="problema_4_19.m"
        --8<-- "src/course/respuestas/cap04/problemas/problema_4_19.m"
        ```

</div>

## Sección 4.4

<div class="problema" id="p4-20" markdown>

[![Figura 4.88 del libro](img/cap04/fig-4-88.png){ align=right width="160" loading="lazy" }](img/cap04/fig-4-88.png)

**4.20** — Vs = 22.86 V; R = 5.714 Ω

Fuentes de corriente en paralelo: 4 A con 10∥20∥40 Ω; de nuevo a fuente de tensión.

??? note "Desarrollo del problema 4.20"

    --8<-- "src/course/respuestas/cap04/desarrollo/problema_4_20.md"

??? example "Código del problema 4.20"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap04/problemas/problema_4_20.cir"
        ```

    === "Python"

        ```python title="problema_4_20.py"
        --8<-- "src/course/respuestas/cap04/problemas/problema_4_20.py"
        ```

    === "Octave"

        ```matlab title="problema_4_20.m"
        --8<-- "src/course/respuestas/cap04/problemas/problema_4_20.m"
        ```

</div>

<div class="problema" id="p4-21" markdown>

[![Figura 4.89 del libro](img/cap04/fig-4-89.png){ align=right width="160" loading="lazy" }](img/cap04/fig-4-89.png)

**4.21** — vo = 8 V; io = 0.6667 A

12 V con 6 Ω pasa a 2 A ∥ 6 Ω; 4 A en 6∥3 = 2 Ω dan vo; io vuelve al circuito original.

??? note "Desarrollo del problema 4.21"

    --8<-- "src/course/respuestas/cap04/desarrollo/problema_4_21.md"

??? example "Código del problema 4.21"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap04/problemas/problema_4_21.cir"
        ```

    === "Python"

        ```python title="problema_4_21.py"
        --8<-- "src/course/respuestas/cap04/problemas/problema_4_21.py"
        ```

    === "Octave"

        ```matlab title="problema_4_21.m"
        --8<-- "src/course/respuestas/cap04/problemas/problema_4_21.m"
        ```

</div>

<div class="problema" id="p4-22" markdown>

[![Figura 4.90 del libro](img/cap04/fig-4-90.png){ align=right width="160" loading="lazy" }](img/cap04/fig-4-90.png)

**4.22** — i = 0.5556 A

Rama izquierda: −10 V con 10 Ω → −1 A ∥ 10 Ω; rama derecha: 2 A ∥ 10 Ω; 1 A sobre 10∥10∥4.

??? note "Desarrollo del problema 4.22"

    --8<-- "src/course/respuestas/cap04/desarrollo/problema_4_22.md"

??? example "Código del problema 4.22"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap04/problemas/problema_4_22.cir"
        ```

    === "Python"

        ```python title="problema_4_22.py"
        --8<-- "src/course/respuestas/cap04/problemas/problema_4_22.py"
        ```

    === "Octave"

        ```matlab title="problema_4_22.m"
        --8<-- "src/course/respuestas/cap04/problemas/problema_4_22.m"
        ```

</div>

<div class="problema" id="p4-23" markdown>

[![Figura 4.91 del libro](img/cap04/fig-4-91.png){ align=right width="160" loading="lazy" }](img/cap04/fig-4-91.png)

**4.23** — i 8 Ω = 1 A; p 8 Ω = 8 W

3 A ∥ 10 Ω → 30 V con 10 Ω (18 Ω con el de 8 Ω); 15 V con 3 Ω → 5 A ∥ 3 Ω; LCK en M.

??? note "Desarrollo del problema 4.23"

    --8<-- "src/course/respuestas/cap04/desarrollo/problema_4_23.md"

??? example "Código del problema 4.23"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap04/problemas/problema_4_23.cir"
        ```

    === "Python"

        ```python title="problema_4_23.py"
        --8<-- "src/course/respuestas/cap04/problemas/problema_4_23.py"
        ```

    === "Octave"

        ```matlab title="problema_4_23.m"
        --8<-- "src/course/respuestas/cap04/problemas/problema_4_23.m"
        ```

</div>

<div class="problema" id="p4-24" markdown>

[![Figura 4.92 del libro](img/cap04/fig-4-92.png){ align=right width="160" loading="lazy" }](img/cap04/fig-4-92.png)

**4.24** — Vx = 2.979 V; v 10 Ω vertical = 63.3 V

40 V con 8 Ω → 5 A ∥ 8 Ω; 3 A ∥ 10 Ω (rama b–c) → 30 V con 10 Ω; LCK en b y c con Vx = 40 − vb. *Nota: El enunciado pide «la tensión» sin nombrarla; se da Vx, la única rotulada, y la tensión del 10 Ω vertical.*

??? note "Desarrollo del problema 4.24"

    --8<-- "src/course/respuestas/cap04/desarrollo/problema_4_24.md"

??? example "Código del problema 4.24"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap04/problemas/problema_4_24.cir"
        ```

    === "Python"

        ```python title="problema_4_24.py"
        --8<-- "src/course/respuestas/cap04/problemas/problema_4_24.py"
        ```

    === "Octave"

        ```matlab title="problema_4_24.m"
        --8<-- "src/course/respuestas/cap04/problemas/problema_4_24.m"
        ```

</div>

<div class="problema" id="p4-25" markdown>

[![Figura 4.93 del libro](img/cap04/fig-4-93.png){ align=right width="160" loading="lazy" }](img/cap04/fig-4-93.png)

**4.25** — vo = −6.6 V

Las tres fuentes de corriente con su resistor en paralelo pasan a fuentes de tensión en serie; queda un lazo de 20 Ω.

??? note "Desarrollo del problema 4.25"

    --8<-- "src/course/respuestas/cap04/desarrollo/problema_4_25.md"

??? example "Código del problema 4.25"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap04/problemas/problema_4_25.cir"
        ```

    === "Python"

        ```python title="problema_4_25.py"
        --8<-- "src/course/respuestas/cap04/problemas/problema_4_25.py"
        ```

    === "Octave"

        ```matlab title="problema_4_25.m"
        --8<-- "src/course/respuestas/cap04/problemas/problema_4_25.m"
        ```

</div>

<div class="problema" id="p4-26" markdown>

[![Figura 4.94 del libro](img/cap04/fig-4-94.png){ align=right width="160" loading="lazy" }](img/cap04/fig-4-94.png)

**4.26** — io = 0.6364 A

6 A ∥ 2 Ω → 12 V con 2 Ω; 3 A ∥ 5 Ω → 15 V con 5 Ω; LTK en el lazo que queda con la de 20 V.

??? note "Desarrollo del problema 4.26"

    --8<-- "src/course/respuestas/cap04/desarrollo/problema_4_26.md"

??? example "Código del problema 4.26"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap04/problemas/problema_4_26.cir"
        ```

    === "Python"

        ```python title="problema_4_26.py"
        --8<-- "src/course/respuestas/cap04/problemas/problema_4_26.py"
        ```

    === "Octave"

        ```matlab title="problema_4_26.m"
        --8<-- "src/course/respuestas/cap04/problemas/problema_4_26.m"
        ```

</div>

<div class="problema" id="p4-27" markdown>

[![Figura 4.95 del libro](img/cap04/fig-4-95.png){ align=right width="160" loading="lazy" }](img/cap04/fig-4-95.png)

**4.27** — vx = −48 V

Izquierda: 40 V con 8 Ω; derecha: 10 A ∥ 20 Ω → 200 V con 20 Ω; lazo único de 40 Ω.

??? note "Desarrollo del problema 4.27"

    --8<-- "src/course/respuestas/cap04/desarrollo/problema_4_27.md"

??? example "Código del problema 4.27"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap04/problemas/problema_4_27.cir"
        ```

    === "Python"

        ```python title="problema_4_27.py"
        --8<-- "src/course/respuestas/cap04/problemas/problema_4_27.py"
        ```

    === "Octave"

        ```matlab title="problema_4_27.m"
        --8<-- "src/course/respuestas/cap04/problemas/problema_4_27.m"
        ```

</div>

<div class="problema" id="p4-28" markdown>

[![Figura 4.96 del libro](img/cap04/fig-4-96.png){ align=right width="160" loading="lazy" }](img/cap04/fig-4-96.png)

**4.28** — Io = 2 A

La fuente dependiente con el 3 Ω pasa a una fuente de tensión Vo = 4Io en serie que se opone a la caída del 3 Ω; LTK en el lazo.

??? note "Desarrollo del problema 4.28"

    --8<-- "src/course/respuestas/cap04/desarrollo/problema_4_28.md"

??? example "Código del problema 4.28"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap04/problemas/problema_4_28.cir"
        ```

    === "Python"

        ```python title="problema_4_28.py"
        --8<-- "src/course/respuestas/cap04/problemas/problema_4_28.py"
        ```

    === "Octave"

        ```matlab title="problema_4_28.m"
        --8<-- "src/course/respuestas/cap04/problemas/problema_4_28.m"
        ```

</div>

<div class="problema" id="p4-29" markdown>

[![Figura 4.97 del libro](img/cap04/fig-4-97.png){ align=right width="160" loading="lazy" }](img/cap04/fig-4-97.png)

**4.29** — vo = 3 V

La fuente de 3 mA está en serie con el 1 kΩ (las otras ramas van de T a R): vo = 3 mA · 1 kΩ.

??? note "Desarrollo del problema 4.29"

    --8<-- "src/course/respuestas/cap04/desarrollo/problema_4_29.md"

??? example "Código del problema 4.29"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap04/problemas/problema_4_29.cir"
        ```

    === "Python"

        ```python title="problema_4_29.py"
        --8<-- "src/course/respuestas/cap04/problemas/problema_4_29.py"
        ```

    === "Octave"

        ```matlab title="problema_4_29.m"
        --8<-- "src/course/respuestas/cap04/problemas/problema_4_29.m"
        ```

</div>

<div class="problema" id="p4-30" markdown>

[![Figura 4.98 del libro](img/cap04/fig-4-98.png){ align=right width="160" loading="lazy" }](img/cap04/fig-4-98.png)

**4.30** — ix = 0.2548 A

0.7ix ∥ 10 Ω → fuente 7ix en serie con 10 Ω, y con el 60 Ω, 70 Ω; LCK en b con ix = (12 − vb)/24.

??? note "Desarrollo del problema 4.30"

    --8<-- "src/course/respuestas/cap04/desarrollo/problema_4_30.md"

??? example "Código del problema 4.30"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap04/problemas/problema_4_30.cir"
        ```

    === "Python"

        ```python title="problema_4_30.py"
        --8<-- "src/course/respuestas/cap04/problemas/problema_4_30.py"
        ```

    === "Octave"

        ```matlab title="problema_4_30.m"
        --8<-- "src/course/respuestas/cap04/problemas/problema_4_30.m"
        ```

</div>

<div class="problema" id="p4-31" markdown>

[![Figura 4.99 del libro](img/cap04/fig-4-99.png){ align=right width="160" loading="lazy" }](img/cap04/fig-4-99.png)

**4.31** — vx = 3.652 V

Las dos fuentes de tensión con su resistor en serie pasan a fuentes de corriente; LCK en el nodo central con vb = 12 − vx.

??? note "Desarrollo del problema 4.31"

    --8<-- "src/course/respuestas/cap04/desarrollo/problema_4_31.md"

??? example "Código del problema 4.31"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap04/problemas/problema_4_31.cir"
        ```

    === "Python"

        ```python title="problema_4_31.py"
        --8<-- "src/course/respuestas/cap04/problemas/problema_4_31.py"
        ```

    === "Octave"

        ```matlab title="problema_4_31.m"
        --8<-- "src/course/respuestas/cap04/problemas/problema_4_31.m"
        ```

</div>

<div class="problema" id="p4-32" markdown>

[![Figura 4.100 del libro](img/cap04/fig-4-100.png){ align=right width="160" loading="lazy" }](img/cap04/fig-4-100.png)

**4.32** — ix = 1.6 A

0.5ix ∥ 10 Ω → fuente 5ix en serie con 10 Ω y el 40 Ω; LCK en b con ix = (60 − vb)/15.

??? note "Desarrollo del problema 4.32"

    --8<-- "src/course/respuestas/cap04/desarrollo/problema_4_32.md"

??? example "Código del problema 4.32"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap04/problemas/problema_4_32.cir"
        ```

    === "Python"

        ```python title="problema_4_32.py"
        --8<-- "src/course/respuestas/cap04/problemas/problema_4_32.py"
        ```

    === "Octave"

        ```matlab title="problema_4_32.m"
        --8<-- "src/course/respuestas/cap04/problemas/problema_4_32.m"
        ```

</div>

## Secciones 4.5 y 4.6

<div class="problema" id="p4-33" markdown>

[![Figura 4.101 del libro](img/cap04/fig-4-101.png){ align=right width="160" loading="lazy" }](img/cap04/fig-4-101.png)

**4.33** — a) RTh = 8 Ω; a) VTh = 16 V; b) RTh = 20 Ω; b) VTh = 50 V

a) divisor de tensión y 10∥40; b) LCK en el terminal 1 y 30∥60.

??? note "Desarrollo del problema 4.33"

    --8<-- "src/course/respuestas/cap04/desarrollo/problema_4_33.md"

??? example "Código del problema 4.33"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap04/problemas/problema_4_33.cir"
        ```

    === "Python"

        ```python title="problema_4_33.py"
        --8<-- "src/course/respuestas/cap04/problemas/problema_4_33.py"
        ```

    === "Octave"

        ```matlab title="problema_4_33.m"
        --8<-- "src/course/respuestas/cap04/problemas/problema_4_33.m"
        ```

</div>

<div class="problema" id="p4-34" markdown>

[![Figura 4.102 del libro](img/cap04/fig-4-102.png){ align=right width="160" loading="lazy" }](img/cap04/fig-4-102.png)

**4.34** — VTh = 92 V; RTh = 28 Ω

VTh: tensión de circuito abierto (análisis nodal); RTh: fuentes apagadas, reducción serie-paralelo.

??? note "Desarrollo del problema 4.34"

    --8<-- "src/course/respuestas/cap04/desarrollo/problema_4_34.md"

??? example "Código del problema 4.34"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap04/problemas/problema_4_34.cir"
        ```

    === "Python"

        ```python title="problema_4_34.py"
        --8<-- "src/course/respuestas/cap04/problemas/problema_4_34.py"
        ```

    === "Octave"

        ```matlab title="problema_4_34.m"
        --8<-- "src/course/respuestas/cap04/problemas/problema_4_34.m"
        ```

</div>

<div class="problema" id="p4-35" markdown>

[![Figura 4.80 del libro](img/cap04/fig-4-80.png){ align=right width="160" loading="lazy" }](img/cap04/fig-4-80.png)

**4.35** — VTh = −0.25 V; RTh = 5 Ω; vo = −0.125 V

Thevenin entre los extremos del 5 Ω (RTh = 6∥3 + 12∥4) y divisor de tensión con el 5 Ω.

??? note "Desarrollo del problema 4.35"

    --8<-- "src/course/respuestas/cap04/desarrollo/problema_4_35.md"

??? example "Código del problema 4.35"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap04/problemas/problema_4_35.cir"
        ```

    === "Python"

        ```python title="problema_4_35.py"
        --8<-- "src/course/respuestas/cap04/problemas/problema_4_35.py"
        ```

    === "Octave"

        ```matlab title="problema_4_35.m"
        --8<-- "src/course/respuestas/cap04/problemas/problema_4_35.m"
        ```

</div>

<div class="problema" id="p4-36" markdown>

[![Figura 4.103 del libro](img/cap04/fig-4-103.png){ align=right width="160" loading="lazy" }](img/cap04/fig-4-103.png)

**4.36** — VTh = 10 V; RTh = 8 Ω; i = 0.5 A

Thevenin visto por el 12 Ω: VTh = 40 − 30 V, RTh = 10∥40; i = VTh/(RTh + 12).

??? note "Desarrollo del problema 4.36"

    --8<-- "src/course/respuestas/cap04/desarrollo/problema_4_36.md"

??? example "Código del problema 4.36"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap04/problemas/problema_4_36.cir"
        ```

    === "Python"

        ```python title="problema_4_36.py"
        --8<-- "src/course/respuestas/cap04/problemas/problema_4_36.py"
        ```

    === "Octave"

        ```matlab title="problema_4_36.m"
        --8<-- "src/course/respuestas/cap04/problemas/problema_4_36.m"
        ```

</div>

<div class="problema" id="p4-37" markdown>

[![Figura 4.104 del libro](img/cap04/fig-4-104.png){ align=right width="160" loading="lazy" }](img/cap04/fig-4-104.png)

**4.37** — IN = 0.6667 A; RN = 10 Ω

IN: corriente de cortocircuito (el 12 Ω queda en corto); RN = 12∥(20 + 40).

??? note "Desarrollo del problema 4.37"

    --8<-- "src/course/respuestas/cap04/desarrollo/problema_4_37.md"

??? example "Código del problema 4.37"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap04/problemas/problema_4_37.cir"
        ```

    === "Python"

        ```python title="problema_4_37.py"
        --8<-- "src/course/respuestas/cap04/problemas/problema_4_37.py"
        ```

    === "Octave"

        ```matlab title="problema_4_37.m"
        --8<-- "src/course/respuestas/cap04/problemas/problema_4_37.m"
        ```

</div>

<div class="problema" id="p4-38" markdown>

[![Figura 4.105 del libro](img/cap04/fig-4-105.png){ align=right width="160" loading="lazy" }](img/cap04/fig-4-105.png)

**4.38** — VTh = 19.2 V; RTh = 5 Ω; Vo = 12.8 V

Thevenin visto por el 10 Ω: RTh = 1 + 5∥20; Vo por divisor de tensión. *Nota: El enunciado nombra un RL que la figura no tiene; se toma como carga el 10 Ω, sobre el que está Vo.*

??? note "Desarrollo del problema 4.38"

    --8<-- "src/course/respuestas/cap04/desarrollo/problema_4_38.md"

??? example "Código del problema 4.38"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap04/problemas/problema_4_38.cir"
        ```

    === "Python"

        ```python title="problema_4_38.py"
        --8<-- "src/course/respuestas/cap04/problemas/problema_4_38.py"
        ```

    === "Octave"

        ```matlab title="problema_4_38.m"
        --8<-- "src/course/respuestas/cap04/problemas/problema_4_38.m"
        ```

</div>

<div class="problema" id="p4-39" markdown>

[![Figura 4.106 del libro](img/cap04/fig-4-106.png){ align=right width="160" loading="lazy" }](img/cap04/fig-4-106.png)

**4.39** — VTh = −49.2 V; RTh = 20 Ω

VTh por análisis nodal en L y M; RTh = 16 + 5∥20 (la fuente de 3 A se abre).

??? note "Desarrollo del problema 4.39"

    --8<-- "src/course/respuestas/cap04/desarrollo/problema_4_39.md"

??? example "Código del problema 4.39"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap04/problemas/problema_4_39.cir"
        ```

    === "Python"

        ```python title="problema_4_39.py"
        --8<-- "src/course/respuestas/cap04/problemas/problema_4_39.py"
        ```

    === "Octave"

        ```matlab title="problema_4_39.m"
        --8<-- "src/course/respuestas/cap04/problemas/problema_4_39.m"
        ```

</div>

<div class="problema" id="p4-40" markdown>

[![Figura 4.107 del libro](img/cap04/fig-4-107.png){ align=right width="160" loading="lazy" }](img/cap04/fig-4-107.png)

**4.40** — VTh = 60 V; RTh = 2.857 kΩ

VTh de circuito abierto; RTh con una fuente de prueba de 1 A (hay fuentes dependientes).

??? note "Desarrollo del problema 4.40"

    --8<-- "src/course/respuestas/cap04/desarrollo/problema_4_40.md"

??? example "Código del problema 4.40"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap04/problemas/problema_4_40.cir"
        ```

    === "Python"

        ```python title="problema_4_40.py"
        --8<-- "src/course/respuestas/cap04/problemas/problema_4_40.py"
        ```

    === "Octave"

        ```matlab title="problema_4_40.m"
        --8<-- "src/course/respuestas/cap04/problemas/problema_4_40.m"
        ```

</div>

<div class="problema" id="p4-41" markdown>

[![Figura 4.108 del libro](img/cap04/fig-4-108.png){ align=right width="160" loading="lazy" }](img/cap04/fig-4-108.png)

**4.41** — VTh = −8 V; RTh = 4 Ω; IN = −2 A; RN = 4 Ω

VTh: tensión de circuito abierto (análisis nodal); RTh: fuentes apagadas, reducción serie-paralelo.

??? note "Desarrollo del problema 4.41"

    --8<-- "src/course/respuestas/cap04/desarrollo/problema_4_41.md"

??? example "Código del problema 4.41"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap04/problemas/problema_4_41.cir"
        ```

    === "Python"

        ```python title="problema_4_41.py"
        --8<-- "src/course/respuestas/cap04/problemas/problema_4_41.py"
        ```

    === "Octave"

        ```matlab title="problema_4_41.m"
        --8<-- "src/course/respuestas/cap04/problemas/problema_4_41.m"
        ```

</div>

<div class="problema" id="p4-42" markdown>

[![Figura 4.109 del libro](img/cap04/fig-4-109.png){ align=right width="160" loading="lazy" }](img/cap04/fig-4-109.png)

**4.42** — VTh = 10 V; RTh = 10 Ω

VTh = va − vb por análisis nodal; RTh con las fuentes apagadas, por análisis nodal con 1 A.

??? note "Desarrollo del problema 4.42"

    --8<-- "src/course/respuestas/cap04/desarrollo/problema_4_42.md"

??? example "Código del problema 4.42"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap04/problemas/problema_4_42.cir"
        ```

    === "Python"

        ```python title="problema_4_42.py"
        --8<-- "src/course/respuestas/cap04/problemas/problema_4_42.py"
        ```

    === "Octave"

        ```matlab title="problema_4_42.m"
        --8<-- "src/course/respuestas/cap04/problemas/problema_4_42.m"
        ```

</div>

<div class="problema" id="p4-43" markdown>

[![Figura 4.110 del libro](img/cap04/fig-4-110.png){ align=right width="160" loading="lazy" }](img/cap04/fig-4-110.png)

**4.43** — VTh = 0 V; RTh = 10 Ω; ix = 0 A

Sin el 6 Ω: va = 10 V (divisor) y vb = 10 V (2 A · 5 Ω), RTh = 10∥10 + 5; ix = −VTh/(RTh + 6).

??? note "Desarrollo del problema 4.43"

    --8<-- "src/course/respuestas/cap04/desarrollo/problema_4_43.md"

??? example "Código del problema 4.43"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap04/problemas/problema_4_43.cir"
        ```

    === "Python"

        ```python title="problema_4_43.py"
        --8<-- "src/course/respuestas/cap04/problemas/problema_4_43.py"
        ```

    === "Octave"

        ```matlab title="problema_4_43.m"
        --8<-- "src/course/respuestas/cap04/problemas/problema_4_43.m"
        ```

</div>

<div class="problema" id="p4-44" markdown>

[![Figura 4.111 del libro](img/cap04/fig-4-111.png){ align=right width="160" loading="lazy" }](img/cap04/fig-4-111.png)

**4.44** — a) VTh = 4 V; a) RTh = 3.857 Ω; b) VTh = 15 V; b) RTh = 3.214 Ω

Análisis nodal a circuito abierto; RTh con las fuentes apagadas: 1 + 4∥(5 + 3 + 2) y 5∥(4 + 5).

??? note "Desarrollo del problema 4.44"

    --8<-- "src/course/respuestas/cap04/desarrollo/problema_4_44.md"

??? example "Código del problema 4.44"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap04/problemas/problema_4_44.cir"
        ```

    === "Python"

        ```python title="problema_4_44.py"
        --8<-- "src/course/respuestas/cap04/problemas/problema_4_44.py"
        ```

    === "Octave"

        ```matlab title="problema_4_44.m"
        --8<-- "src/course/respuestas/cap04/problemas/problema_4_44.m"
        ```

</div>

<div class="problema" id="p4-45" markdown>

[![Figura 4.112 del libro](img/cap04/fig-4-112.png){ align=right width="160" loading="lazy" }](img/cap04/fig-4-112.png)

**4.45** — IN = 2 A; RN = 3 Ω

IN: divisor de corriente entre los dos 6 Ω con a-b en corto; RN = 4∥(6 + 6).

??? note "Desarrollo del problema 4.45"

    --8<-- "src/course/respuestas/cap04/desarrollo/problema_4_45.md"

??? example "Código del problema 4.45"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap04/problemas/problema_4_45.cir"
        ```

    === "Python"

        ```python title="problema_4_45.py"
        --8<-- "src/course/respuestas/cap04/problemas/problema_4_45.py"
        ```

    === "Octave"

        ```matlab title="problema_4_45.m"
        --8<-- "src/course/respuestas/cap04/problemas/problema_4_45.m"
        ```

</div>

<div class="problema" id="p4-46" markdown>

[![Figura 4.113 del libro](img/cap04/fig-4-113.png){ align=right width="160" loading="lazy" }](img/cap04/fig-4-113.png)

**4.46** — IN = 2 A; RN = 10 Ω

IN: divisor de corriente entre los dos 10 Ω con a-b en corto; RN = 20∥(10 + 10). *Nota: El pie de la figura 4.101 también menciona este problema; se usa la figura 4.113, que cita el enunciado.*

??? note "Desarrollo del problema 4.46"

    --8<-- "src/course/respuestas/cap04/desarrollo/problema_4_46.md"

??? example "Código del problema 4.46"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap04/problemas/problema_4_46.cir"
        ```

    === "Python"

        ```python title="problema_4_46.py"
        --8<-- "src/course/respuestas/cap04/problemas/problema_4_46.py"
        ```

    === "Octave"

        ```matlab title="problema_4_46.m"
        --8<-- "src/course/respuestas/cap04/problemas/problema_4_46.m"
        ```

</div>

<div class="problema" id="p4-47" markdown>

[![Figura 4.114 del libro](img/cap04/fig-4-114.png){ align=right width="160" loading="lazy" }](img/cap04/fig-4-114.png)

**4.47** — VTh = 1.19 V; RTh = 0.4762 Ω; IN = 2.5 A; RN = 0.4762 Ω

LCK en a; la fuente 2Vx en paralelo equivale a una conductancia de 2 S, así que RTh = 12∥60∥0.5 Ω.

??? note "Desarrollo del problema 4.47"

    --8<-- "src/course/respuestas/cap04/desarrollo/problema_4_47.md"

??? example "Código del problema 4.47"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap04/problemas/problema_4_47.cir"
        ```

    === "Python"

        ```python title="problema_4_47.py"
        --8<-- "src/course/respuestas/cap04/problemas/problema_4_47.py"
        ```

    === "Octave"

        ```matlab title="problema_4_47.m"
        --8<-- "src/course/respuestas/cap04/problemas/problema_4_47.m"
        ```

</div>

<div class="problema" id="p4-48" markdown>

[![Figura 4.115 del libro](img/cap04/fig-4-115.png){ align=right width="160" loading="lazy" }](img/cap04/fig-4-115.png)

**4.48** — IN = 3 A; RN = −4 Ω

VTh de circuito abierto; RTh con una fuente de prueba de 1 A (hay fuentes dependientes).

??? note "Desarrollo del problema 4.48"

    --8<-- "src/course/respuestas/cap04/desarrollo/problema_4_48.md"

??? example "Código del problema 4.48"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap04/problemas/problema_4_48.cir"
        ```

    === "Python"

        ```python title="problema_4_48.py"
        --8<-- "src/course/respuestas/cap04/problemas/problema_4_48.py"
        ```

    === "Octave"

        ```matlab title="problema_4_48.m"
        --8<-- "src/course/respuestas/cap04/problemas/problema_4_48.m"
        ```

</div>

<div class="problema" id="p4-49" markdown>

[![Figura 4.102 del libro](img/cap04/fig-4-102.png){ align=right width="160" loading="lazy" }](img/cap04/fig-4-102.png)

**4.49** — IN = 3.286 A; RN = 28 Ω

IN = VTh/RTh con el equivalente de Thevenin del problema 4.34 (transformación de fuente).

??? note "Desarrollo del problema 4.49"

    --8<-- "src/course/respuestas/cap04/desarrollo/problema_4_49.md"

??? example "Código del problema 4.49"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap04/problemas/problema_4_49.cir"
        ```

    === "Python"

        ```python title="problema_4_49.py"
        --8<-- "src/course/respuestas/cap04/problemas/problema_4_49.py"
        ```

    === "Octave"

        ```matlab title="problema_4_49.m"
        --8<-- "src/course/respuestas/cap04/problemas/problema_4_49.m"
        ```

</div>

<div class="problema" id="p4-50" markdown>

[![Figura 4.116 del libro](img/cap04/fig-4-116.png){ align=right width="160" loading="lazy" }](img/cap04/fig-4-116.png)

**4.50** — IN = −0.4 A; RN = 10 Ω; i = 2.4 A

Norton de la izquierda (RN = 4 + 6); con la fuente de 4 A y el 5 Ω, LCK en a.

??? note "Desarrollo del problema 4.50"

    --8<-- "src/course/respuestas/cap04/desarrollo/problema_4_50.md"

??? example "Código del problema 4.50"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap04/problemas/problema_4_50.cir"
        ```

    === "Python"

        ```python title="problema_4_50.py"
        --8<-- "src/course/respuestas/cap04/problemas/problema_4_50.py"
        ```

    === "Octave"

        ```matlab title="problema_4_50.m"
        --8<-- "src/course/respuestas/cap04/problemas/problema_4_50.m"
        ```

</div>

<div class="problema" id="p4-51" markdown>

[![Figura 4.117 del libro](img/cap04/fig-4-117.png){ align=right width="160" loading="lazy" }](img/cap04/fig-4-117.png)

**4.51** — a) IN = 7 A; a) RN = 2 Ω; b) IN = 12.67 A; b) RN = 1.5 Ω

Corrientes de cortocircuito por análisis nodal; RN = 4∥(6∥3 + 2) y 2∥(4 + 6∥3).

??? note "Desarrollo del problema 4.51"

    --8<-- "src/course/respuestas/cap04/desarrollo/problema_4_51.md"

??? example "Código del problema 4.51"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap04/problemas/problema_4_51.cir"
        ```

    === "Python"

        ```python title="problema_4_51.py"
        --8<-- "src/course/respuestas/cap04/problemas/problema_4_51.py"
        ```

    === "Octave"

        ```matlab title="problema_4_51.m"
        --8<-- "src/course/respuestas/cap04/problemas/problema_4_51.m"
        ```

</div>

<div class="problema" id="p4-52" markdown>

[![Figura 4.118 del libro](img/cap04/fig-4-118.png){ align=right width="160" loading="lazy" }](img/cap04/fig-4-118.png)

**4.52** — VTh = −80 V; RTh = 2 kΩ

Io = 6 V/3 kΩ; la fuente 20Io circula por el 2 kΩ: VTh = −20Io·2 kΩ; RTh = 2 kΩ.

??? note "Desarrollo del problema 4.52"

    --8<-- "src/course/respuestas/cap04/desarrollo/problema_4_52.md"

??? example "Código del problema 4.52"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap04/problemas/problema_4_52.cir"
        ```

    === "Python"

        ```python title="problema_4_52.py"
        --8<-- "src/course/respuestas/cap04/problemas/problema_4_52.py"
        ```

    === "Octave"

        ```matlab title="problema_4_52.m"
        --8<-- "src/course/respuestas/cap04/problemas/problema_4_52.m"
        ```

</div>

<div class="problema" id="p4-53" markdown>

[![Figura 4.119 del libro](img/cap04/fig-4-119.png){ align=right width="160" loading="lazy" }](img/cap04/fig-4-119.png)

**4.53** — IN = 1 A; RN = 3 Ω

VTh de circuito abierto; RTh con una fuente de prueba de 1 A (hay fuentes dependientes).

??? note "Desarrollo del problema 4.53"

    --8<-- "src/course/respuestas/cap04/desarrollo/problema_4_53.md"

??? example "Código del problema 4.53"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap04/problemas/problema_4_53.cir"
        ```

    === "Python"

        ```python title="problema_4_53.py"
        --8<-- "src/course/respuestas/cap04/problemas/problema_4_53.py"
        ```

    === "Octave"

        ```matlab title="problema_4_53.m"
        --8<-- "src/course/respuestas/cap04/problemas/problema_4_53.m"
        ```

</div>

<div class="problema" id="p4-54" markdown>

[![Figura 4.120 del libro](img/cap04/fig-4-120.png){ align=right width="160" loading="lazy" }](img/cap04/fig-4-120.png)

**4.54** — VTh = 2 V; RTh = −16.67 Ω

VTh de circuito abierto; RTh con una fuente de prueba de 1 A (hay fuentes dependientes).

??? note "Desarrollo del problema 4.54"

    --8<-- "src/course/respuestas/cap04/desarrollo/problema_4_54.md"

??? example "Código del problema 4.54"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap04/problemas/problema_4_54.cir"
        ```

    === "Python"

        ```python title="problema_4_54.py"
        --8<-- "src/course/respuestas/cap04/problemas/problema_4_54.py"
        ```

    === "Octave"

        ```matlab title="problema_4_54.m"
        --8<-- "src/course/respuestas/cap04/problemas/problema_4_54.m"
        ```

</div>

<div class="problema" id="p4-55" markdown>

[![Figura 4.121 del libro](img/cap04/fig-4-121.png){ align=right width="160" loading="lazy" }](img/cap04/fig-4-121.png)

**4.55** — IN = −20 mA; RN = 100 kΩ

VTh de circuito abierto; RTh con una fuente de prueba de 1 A (hay fuentes dependientes).

??? note "Desarrollo del problema 4.55"

    --8<-- "src/course/respuestas/cap04/desarrollo/problema_4_55.md"

??? example "Código del problema 4.55"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap04/problemas/problema_4_55.cir"
        ```

    === "Python"

        ```python title="problema_4_55.py"
        --8<-- "src/course/respuestas/cap04/problemas/problema_4_55.py"
        ```

    === "Octave"

        ```matlab title="problema_4_55.m"
        --8<-- "src/course/respuestas/cap04/problemas/problema_4_55.m"
        ```

</div>

<div class="problema" id="p4-56" markdown>

[![Figura 4.122 del libro](img/cap04/fig-4-122.png){ align=right width="160" loading="lazy" }](img/cap04/fig-4-122.png)

**4.56** — IN = −0.3 mA; RN = 20 kΩ; Vo = −0.2857 V

Norton visto por el 1 kΩ: RN = 10 + 2 + 12∥24 kΩ; Vo = IN·(RN∥1 kΩ). *Nota: El pie de la figura 4.83 también menciona este problema; se usa la figura 4.122, que cita el enunciado.*

??? note "Desarrollo del problema 4.56"

    --8<-- "src/course/respuestas/cap04/desarrollo/problema_4_56.md"

??? example "Código del problema 4.56"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap04/problemas/problema_4_56.cir"
        ```

    === "Python"

        ```python title="problema_4_56.py"
        --8<-- "src/course/respuestas/cap04/problemas/problema_4_56.py"
        ```

    === "Octave"

        ```matlab title="problema_4_56.m"
        --8<-- "src/course/respuestas/cap04/problemas/problema_4_56.m"
        ```

</div>

<div class="problema" id="p4-57" markdown>

[![Figura 4.123 del libro](img/cap04/fig-4-123.png){ align=right width="160" loading="lazy" }](img/cap04/fig-4-123.png)

**4.57** — VTh = 166.7 V; RTh = 10 Ω; IN = 16.67 A; RN = 10 Ω

VTh de circuito abierto; RTh con una fuente de prueba de 1 A (hay fuentes dependientes).

??? note "Desarrollo del problema 4.57"

    --8<-- "src/course/respuestas/cap04/desarrollo/problema_4_57.md"

??? example "Código del problema 4.57"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap04/problemas/problema_4_57.cir"
        ```

    === "Python"

        ```python title="problema_4_57.py"
        --8<-- "src/course/respuestas/cap04/problemas/problema_4_57.py"
        ```

    === "Octave"

        ```matlab title="problema_4_57.m"
        --8<-- "src/course/respuestas/cap04/problemas/problema_4_57.m"
        ```

</div>

<div class="problema" id="p4-58" markdown>

[![Figura 4.124 del libro](img/cap04/fig-4-124.png){ align=right width="160" loading="lazy" }](img/cap04/fig-4-124.png)

**4.58** — RTh = $\infty$

Fuente de prueba en el terminal de carga con vs apagada: la corriente es nula, RTh infinita. *Nota: La carga ve una fuente de corriente ideal (sólo tiene equivalente de Norton, de conductancia nula).*

??? note "Desarrollo del problema 4.58"

    --8<-- "src/course/respuestas/cap04/desarrollo/problema_4_58.md"

??? example "Código del problema 4.58"

    === "Python"

        ```python title="problema_4_58.py"
        --8<-- "src/course/respuestas/cap04/problemas/problema_4_58.py"
        ```

    === "Octave"

        ```matlab title="problema_4_58.m"
        --8<-- "src/course/respuestas/cap04/problemas/problema_4_58.m"
        ```

</div>

<div class="problema" id="p4-59" markdown>

[![Figura 4.125 del libro](img/cap04/fig-4-125.png){ align=right width="160" loading="lazy" }](img/cap04/fig-4-125.png)

**4.59** — VTh = 40 V; RTh = 22.5 Ω; IN = 1.778 A; RN = 22.5 Ω

Las dos ramas de 60 Ω se reparten los 8 A; VTh = va − vb; con la fuente abierta, RTh = (10 + 20)∥(50 + 40).

??? note "Desarrollo del problema 4.59"

    --8<-- "src/course/respuestas/cap04/desarrollo/problema_4_59.md"

??? example "Código del problema 4.59"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap04/problemas/problema_4_59.cir"
        ```

    === "Python"

        ```python title="problema_4_59.py"
        --8<-- "src/course/respuestas/cap04/problemas/problema_4_59.py"
        ```

    === "Octave"

        ```matlab title="problema_4_59.m"
        --8<-- "src/course/respuestas/cap04/problemas/problema_4_59.m"
        ```

</div>

<div class="problema" id="p4-60" markdown>

[![Figura 4.126 del libro](img/cap04/fig-4-126.png){ align=right width="160" loading="lazy" }](img/cap04/fig-4-126.png)

**4.60** — VTh = 10 V; RTh = 3.333 Ω; IN = 3 A; RN = 3.333 Ω

VTh por análisis nodal (supernodo con las dos fuentes de tensión); RTh = (4 + 6)∥5.

??? note "Desarrollo del problema 4.60"

    --8<-- "src/course/respuestas/cap04/desarrollo/problema_4_60.md"

??? example "Código del problema 4.60"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap04/problemas/problema_4_60.cir"
        ```

    === "Python"

        ```python title="problema_4_60.py"
        --8<-- "src/course/respuestas/cap04/problemas/problema_4_60.py"
        ```

    === "Octave"

        ```matlab title="problema_4_60.m"
        --8<-- "src/course/respuestas/cap04/problemas/problema_4_60.m"
        ```

</div>

<div class="problema" id="p4-61" markdown>

[![Figura 4.127 del libro](img/cap04/fig-4-127.png){ align=right width="160" loading="lazy" }](img/cap04/fig-4-127.png)

**4.61** — VTh = 9.6 V; RTh = 1.2 Ω; IN = 8 A; RN = 1.2 Ω

Análisis nodal en T, a y M; RTh con las fuentes en corto, por análisis nodal con 1 A.

??? note "Desarrollo del problema 4.61"

    --8<-- "src/course/respuestas/cap04/desarrollo/problema_4_61.md"

??? example "Código del problema 4.61"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap04/problemas/problema_4_61.cir"
        ```

    === "Python"

        ```python title="problema_4_61.py"
        --8<-- "src/course/respuestas/cap04/problemas/problema_4_61.py"
        ```

    === "Octave"

        ```matlab title="problema_4_61.m"
        --8<-- "src/course/respuestas/cap04/problemas/problema_4_61.m"
        ```

</div>

<div class="problema" id="p4-62" markdown>

[![Figura 4.128 del libro](img/cap04/fig-4-128.png){ align=right width="160" loading="lazy" }](img/cap04/fig-4-128.png)

**4.62** — VTh = 0 V; RTh = 31.72 Ω

Sin fuentes independientes VTh = 0; RTh con una fuente de prueba de 1 A en a.

??? note "Desarrollo del problema 4.62"

    --8<-- "src/course/respuestas/cap04/desarrollo/problema_4_62.md"

??? example "Código del problema 4.62"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap04/problemas/problema_4_62.cir"
        ```

    === "Python"

        ```python title="problema_4_62.py"
        --8<-- "src/course/respuestas/cap04/problemas/problema_4_62.py"
        ```

    === "Octave"

        ```matlab title="problema_4_62.m"
        --8<-- "src/course/respuestas/cap04/problemas/problema_4_62.m"
        ```

</div>

<div class="problema" id="p4-63" markdown>

[![Figura 4.129 del libro](img/cap04/fig-4-129.png){ align=right width="160" loading="lazy" }](img/cap04/fig-4-129.png)

**4.63** — IN = 0 A; RN = −3.333 Ω

Sin fuentes independientes IN = 0; RN con una fuente de prueba: vo = 2/3 de la tensión aplicada. *Nota: RN es negativa: la fuente dependiente entrega más corriente de la que absorben los resistores.*

??? note "Desarrollo del problema 4.63"

    --8<-- "src/course/respuestas/cap04/desarrollo/problema_4_63.md"

??? example "Código del problema 4.63"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap04/problemas/problema_4_63.cir"
        ```

    === "Python"

        ```python title="problema_4_63.py"
        --8<-- "src/course/respuestas/cap04/problemas/problema_4_63.py"
        ```

    === "Octave"

        ```matlab title="problema_4_63.m"
        --8<-- "src/course/respuestas/cap04/problemas/problema_4_63.m"
        ```

</div>

<div class="problema" id="p4-64" markdown>

[![Figura 4.130 del libro](img/cap04/fig-4-130.png){ align=right width="160" loading="lazy" }](img/cap04/fig-4-130.png)

**4.64** — VTh = 0 V; RTh = −1 Ω

Sin fuentes independientes VTh = 0; con 1 A en a, LCK en m da vm = −2 V y RTh = vm/1 A + 1 Ω. *Nota: RTh es negativa por la fuente dependiente.*

??? note "Desarrollo del problema 4.64"

    --8<-- "src/course/respuestas/cap04/desarrollo/problema_4_64.md"

??? example "Código del problema 4.64"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap04/problemas/problema_4_64.cir"
        ```

    === "Python"

        ```python title="problema_4_64.py"
        --8<-- "src/course/respuestas/cap04/problemas/problema_4_64.py"
        ```

    === "Octave"

        ```matlab title="problema_4_64.m"
        --8<-- "src/course/respuestas/cap04/problemas/problema_4_64.m"
        ```

</div>

<div class="problema" id="p4-65" markdown>

[![Figura 4.131 del libro](img/cap04/fig-4-131.png){ align=right width="160" loading="lazy" }](img/cap04/fig-4-131.png)

**4.65** — VTh = 24 V; RTh = 5 Ω; relación = $V_o = 24 - 5I_o$ (Vo en V, Io en A)

Equivalente de Thevenin visto por la carga: divisor 32·12/16 y RTh = 2 + 4∥12.

??? note "Desarrollo del problema 4.65"

    --8<-- "src/course/respuestas/cap04/desarrollo/problema_4_65.md"

??? example "Código del problema 4.65"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap04/problemas/problema_4_65.cir"
        ```

    === "Python"

        ```python title="problema_4_65.py"
        --8<-- "src/course/respuestas/cap04/problemas/problema_4_65.py"
        ```

    === "Octave"

        ```matlab title="problema_4_65.m"
        --8<-- "src/course/respuestas/cap04/problemas/problema_4_65.m"
        ```

</div>

## Sección 4.8

<div class="problema" id="p4-66" markdown>

[![Figura 4.132 del libro](img/cap04/fig-4-132.png){ align=right width="160" loading="lazy" }](img/cap04/fig-4-132.png)

**4.66** — VTh = 2 V; R = 1.6 Ω; p máx = 0.625 W

Thevenin entre los extremos de R: RTh = 2∥(3 + 5); R = RTh y p = VTh²/(4RTh).

??? note "Desarrollo del problema 4.66"

    --8<-- "src/course/respuestas/cap04/desarrollo/problema_4_66.md"

??? example "Código del problema 4.66"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap04/problemas/problema_4_66.cir"
        ```

    === "Python"

        ```python title="problema_4_66.py"
        --8<-- "src/course/respuestas/cap04/problemas/problema_4_66.py"
        ```

    === "Octave"

        ```matlab title="problema_4_66.m"
        --8<-- "src/course/respuestas/cap04/problemas/problema_4_66.m"
        ```

</div>

<div class="problema" id="p4-67" markdown>

[![Figura 4.133 del libro](img/cap04/fig-4-133.png){ align=right width="160" loading="lazy" }](img/cap04/fig-4-133.png)

**4.67** — a) R = 25 Ω; b) p máx = 7.84 W

Thevenin entre T y B: dos divisores de tensión (VTh = 8 − 36 V) y RTh = 80∥20 + 10∥90.

??? note "Desarrollo del problema 4.67"

    --8<-- "src/course/respuestas/cap04/desarrollo/problema_4_67.md"

??? example "Código del problema 4.67"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap04/problemas/problema_4_67.cir"
        ```

    === "Python"

        ```python title="problema_4_67.py"
        --8<-- "src/course/respuestas/cap04/problemas/problema_4_67.py"
        ```

    === "Octave"

        ```matlab title="problema_4_67.m"
        --8<-- "src/course/respuestas/cap04/problemas/problema_4_67.m"
        ```

</div>

<div class="problema" id="p4-68" markdown>

[![Figura 4.134 del libro](img/cap04/fig-4-134.png){ align=right width="160" loading="lazy" }](img/cap04/fig-4-134.png)

**4.68** — R = 0 Ω; p máx 10 Ω = 1.6 W

i del 10 Ω en función de R: i = (80 − 8R)/(30R + 200); su módulo es máximo en R = 0. *Nota: R es la resistencia interna de la fuente, no la carga: la potencia en la carga es máxima con la menor resistencia de fuente posible.*

??? note "Desarrollo del problema 4.68"

    --8<-- "src/course/respuestas/cap04/desarrollo/problema_4_68.md"

??? example "Código del problema 4.68"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap04/problemas/problema_4_68.cir"
        ```

    === "Python"

        ```python title="problema_4_68.py"
        --8<-- "src/course/respuestas/cap04/problemas/problema_4_68.py"
        ```

    === "Octave"

        ```matlab title="problema_4_68.m"
        --8<-- "src/course/respuestas/cap04/problemas/problema_4_68.m"
        ```

</div>

<div class="problema" id="p4-69" markdown>

[![Figura 4.135 del libro](img/cap04/fig-4-135.png){ align=right width="160" loading="lazy" }](img/cap04/fig-4-135.png)

**4.69** — VTh = −243.6 V; RTh = −1.364 kΩ; R = ∣RTh∣ = 1.364 kΩ; p formal VTh²/(4∣RTh∣) = 10.88 W

VTh por análisis nodal en m y n; RTh con una fuente de prueba de 1 A (la fuente dependiente realimenta a través del 22 kΩ). *Nota: Con los datos impresos RTh resulta negativa: la potencia VTh²R/(R + RTh)² crece sin límite cerca de R = ∣RTh∣, así que no hay un máximo finito; se da el valor formal de la fórmula con ∣RTh∣.*

??? note "Desarrollo del problema 4.69"

    --8<-- "src/course/respuestas/cap04/desarrollo/problema_4_69.md"

??? example "Código del problema 4.69"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap04/problemas/problema_4_69.cir"
        ```

    === "Python"

        ```python title="problema_4_69.py"
        --8<-- "src/course/respuestas/cap04/problemas/problema_4_69.py"
        ```

    === "Octave"

        ```matlab title="problema_4_69.m"
        --8<-- "src/course/respuestas/cap04/problemas/problema_4_69.m"
        ```

</div>

<div class="problema" id="p4-70" markdown>

[![Figura 4.136 del libro](img/cap04/fig-4-136.png){ align=right width="160" loading="lazy" }](img/cap04/fig-4-136.png)

**4.70** — VTh = 3 V; R = 104.8 Ω; p máx = 0.02148 W

A circuito abierto Vx = 0 y la fuente dependiente se anula; RTh con una fuente de prueba de 1 A.

??? note "Desarrollo del problema 4.70"

    --8<-- "src/course/respuestas/cap04/desarrollo/problema_4_70.md"

??? example "Código del problema 4.70"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap04/problemas/problema_4_70.cir"
        ```

    === "Python"

        ```python title="problema_4_70.py"
        --8<-- "src/course/respuestas/cap04/problemas/problema_4_70.py"
        ```

    === "Octave"

        ```matlab title="problema_4_70.m"
        --8<-- "src/course/respuestas/cap04/problemas/problema_4_70.m"
        ```

</div>

<div class="problema" id="p4-71" markdown>

[![Figura 4.137 del libro](img/cap04/fig-4-137.png){ align=right width="160" loading="lazy" }](img/cap04/fig-4-137.png)

**4.71** — VTh = −192 V; R = 8 kΩ; p máx = 1.152 W

vo = 2 V por divisor; la fuente −240 V con 10 kΩ y 40 kΩ: VTh por divisor, RTh = 10∥40 kΩ.

??? note "Desarrollo del problema 4.71"

    --8<-- "src/course/respuestas/cap04/desarrollo/problema_4_71.md"

??? example "Código del problema 4.71"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap04/problemas/problema_4_71.cir"
        ```

    === "Python"

        ```python title="problema_4_71.py"
        --8<-- "src/course/respuestas/cap04/problemas/problema_4_71.py"
        ```

    === "Octave"

        ```matlab title="problema_4_71.m"
        --8<-- "src/course/respuestas/cap04/problemas/problema_4_71.m"
        ```

</div>

<div class="problema" id="p4-72" markdown>

[![Figura 4.138 del libro](img/cap04/fig-4-138.png){ align=right width="160" loading="lazy" }](img/cap04/fig-4-138.png)

**4.72** — a) VTh = 40 V; a) RTh = 12 Ω; b) i con 8 Ω = 2 A; c) RL = 12 Ω; d) p máx = 33.33 W

VTh = 4 A·2 Ω + 2 A·6 Ω + 20 V (la corriente de 4 A no circula por el 4 Ω ni el 6 Ω a circuito abierto); RTh = 2 + 4 + 6.

??? note "Desarrollo del problema 4.72"

    --8<-- "src/course/respuestas/cap04/desarrollo/problema_4_72.md"

??? example "Código del problema 4.72"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap04/problemas/problema_4_72.cir"
        ```

    === "Python"

        ```python title="problema_4_72.py"
        --8<-- "src/course/respuestas/cap04/problemas/problema_4_72.py"
        ```

    === "Octave"

        ```matlab title="problema_4_72.m"
        --8<-- "src/course/respuestas/cap04/problemas/problema_4_72.m"
        ```

</div>

<div class="problema" id="p4-73" markdown>

[![Figura 4.139 del libro](img/cap04/fig-4-139.png){ align=right width="160" loading="lazy" }](img/cap04/fig-4-139.png)

**4.73** — VTh = 30 V; R = 10.83 Ω; p máx = 20.77 W

Thevenin entre L y N: dos divisores (40 V y 10 V) y RTh = 10∥20 + 25∥5.

??? note "Desarrollo del problema 4.73"

    --8<-- "src/course/respuestas/cap04/desarrollo/problema_4_73.md"

??? example "Código del problema 4.73"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap04/problemas/problema_4_73.cir"
        ```

    === "Python"

        ```python title="problema_4_73.py"
        --8<-- "src/course/respuestas/cap04/problemas/problema_4_73.py"
        ```

    === "Octave"

        ```matlab title="problema_4_73.m"
        --8<-- "src/course/respuestas/cap04/problemas/problema_4_73.m"
        ```

</div>

<div class="problema" id="p4-74" markdown>

[![Figura 4.140 del libro](img/cap04/fig-4-140.png){ align=right width="160" loading="lazy" }](img/cap04/fig-4-140.png)

**4.74** — RL = $\dfrac{R_1R_2}{R_1+R_2}+\dfrac{R_3R_4}{R_3+R_4}$; VTh = $v_s\left(\dfrac{R_2}{R_1+R_2}-\dfrac{R_4}{R_3+R_4}\right)$; p máx = $\dfrac{V_{Th}^2}{4R_L}$

Thevenin entre L y N: diferencia de dos divisores de tensión; con vs en corto, R1∥R2 en serie con R3∥R4.

??? note "Desarrollo del problema 4.74"

    --8<-- "src/course/respuestas/cap04/desarrollo/problema_4_74.md"

??? example "Código del problema 4.74"

    === "Python"

        ```python title="problema_4_74.py"
        --8<-- "src/course/respuestas/cap04/problemas/problema_4_74.py"
        ```

    === "Octave"

        ```matlab title="problema_4_74.m"
        --8<-- "src/course/respuestas/cap04/problemas/problema_4_74.m"
        ```

</div>

<div class="problema" id="p4-75" markdown>

[![Figura 4.141 del libro](img/cap04/fig-4-141.png){ align=right width="160" loading="lazy" }](img/cap04/fig-4-141.png)

**4.75** — R = 1 kΩ

Millman: VTh = 2 V y RTh = R/3; VTh²/(4R/3) = 3 mW.

??? note "Desarrollo del problema 4.75"

    --8<-- "src/course/respuestas/cap04/desarrollo/problema_4_75.md"

??? example "Código del problema 4.75"

    === "Python"

        ```python title="problema_4_75.py"
        --8<-- "src/course/respuestas/cap04/problemas/problema_4_75.py"
        ```

    === "Octave"

        ```matlab title="problema_4_75.m"
        --8<-- "src/course/respuestas/cap04/problemas/problema_4_75.m"
        ```

</div>

## Sección 4.9

<div class="problema" id="p4-76" markdown>

[![Figura 4.102 del libro](img/cap04/fig-4-102.png){ align=right width="160" loading="lazy" }](img/cap04/fig-4-102.png)

**4.76** — VTh = 92 V; RTh = 28 Ω

Análisis nodal en Python y simulación en ngspice (VTh = voc, RTh = voc/isc). *Nota: El libro pide PSpice; se usa ngspice: la prueba simula la netlist problema-4-76.cir a circuito abierto y en corto.*

??? note "Desarrollo del problema 4.76"

    --8<-- "src/course/respuestas/cap04/desarrollo/problema_4_76.md"

??? example "Código del problema 4.76"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap04/problemas/problema_4_76.cir"
        ```

    === "Python"

        ```python title="problema_4_76.py"
        --8<-- "src/course/respuestas/cap04/problemas/problema_4_76.py"
        ```

    === "Octave"

        ```matlab title="problema_4_76.m"
        --8<-- "src/course/respuestas/cap04/problemas/problema_4_76.m"
        ```

</div>

<div class="problema" id="p4-77" markdown>

[![Figura 4.111 del libro](img/cap04/fig-4-111.png){ align=right width="160" loading="lazy" }](img/cap04/fig-4-111.png)

**4.77** — a) VTh = 4 V; a) RTh = 3.857 Ω; b) VTh = 15 V; b) RTh = 3.214 Ω

Análisis nodal en Python y simulación en ngspice (VTh = voc, RTh = voc/isc). *Nota: El libro pide PSpice; se usa ngspice: la prueba simula la netlist problema-4-77.cir a circuito abierto y en corto.*

??? note "Desarrollo del problema 4.77"

    --8<-- "src/course/respuestas/cap04/desarrollo/problema_4_77.md"

??? example "Código del problema 4.77"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap04/problemas/problema_4_77.cir"
        ```

    === "Python"

        ```python title="problema_4_77.py"
        --8<-- "src/course/respuestas/cap04/problemas/problema_4_77.py"
        ```

    === "Octave"

        ```matlab title="problema_4_77.m"
        --8<-- "src/course/respuestas/cap04/problemas/problema_4_77.m"
        ```

</div>

<div class="problema" id="p4-78" markdown>

[![Figura 4.118 del libro](img/cap04/fig-4-118.png){ align=right width="160" loading="lazy" }](img/cap04/fig-4-118.png)

**4.78** — VTh = −80 V; RTh = 2 kΩ

Análisis nodal en Python y simulación en ngspice (VTh = voc, RTh = voc/isc). *Nota: El libro pide PSpice; se usa ngspice: la prueba simula la netlist problema-4-78.cir a circuito abierto y en corto.*

??? note "Desarrollo del problema 4.78"

    --8<-- "src/course/respuestas/cap04/desarrollo/problema_4_78.md"

??? example "Código del problema 4.78"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap04/problemas/problema_4_78.cir"
        ```

    === "Python"

        ```python title="problema_4_78.py"
        --8<-- "src/course/respuestas/cap04/problemas/problema_4_78.py"
        ```

    === "Octave"

        ```matlab title="problema_4_78.m"
        --8<-- "src/course/respuestas/cap04/problemas/problema_4_78.m"
        ```

</div>

<div class="problema" id="p4-79" markdown>

[![Figura 4.123 del libro](img/cap04/fig-4-123.png){ align=right width="160" loading="lazy" }](img/cap04/fig-4-123.png)

**4.79** — VTh = 166.7 V; RTh = 10 Ω

Análisis nodal en Python y simulación en ngspice (VTh = voc, RTh = voc/isc). *Nota: El libro pide PSpice; se usa ngspice: la prueba simula la netlist problema-4-79.cir a circuito abierto y en corto.*

??? note "Desarrollo del problema 4.79"

    --8<-- "src/course/respuestas/cap04/desarrollo/problema_4_79.md"

??? example "Código del problema 4.79"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap04/problemas/problema_4_79.cir"
        ```

    === "Python"

        ```python title="problema_4_79.py"
        --8<-- "src/course/respuestas/cap04/problemas/problema_4_79.py"
        ```

    === "Octave"

        ```matlab title="problema_4_79.m"
        --8<-- "src/course/respuestas/cap04/problemas/problema_4_79.m"
        ```

</div>

<div class="problema" id="p4-80" markdown>

[![Figura 4.125 del libro](img/cap04/fig-4-125.png){ align=right width="160" loading="lazy" }](img/cap04/fig-4-125.png)

**4.80** — VTh = 40 V; RTh = 22.5 Ω

Análisis nodal en Python y simulación en ngspice (VTh = voc, RTh = voc/isc). *Nota: El libro pide PSpice; se usa ngspice: la prueba simula la netlist problema-4-80.cir a circuito abierto y en corto.*

??? note "Desarrollo del problema 4.80"

    --8<-- "src/course/respuestas/cap04/desarrollo/problema_4_80.md"

??? example "Código del problema 4.80"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap04/problemas/problema_4_80.cir"
        ```

    === "Python"

        ```python title="problema_4_80.py"
        --8<-- "src/course/respuestas/cap04/problemas/problema_4_80.py"
        ```

    === "Octave"

        ```matlab title="problema_4_80.m"
        --8<-- "src/course/respuestas/cap04/problemas/problema_4_80.m"
        ```

</div>

<div class="problema" id="p4-81" markdown>

[![Figura 4.126 del libro](img/cap04/fig-4-126.png){ align=right width="160" loading="lazy" }](img/cap04/fig-4-126.png)

**4.81** — VTh = 10 V; RTh = 3.333 Ω

Análisis nodal en Python y simulación en ngspice (VTh = voc, RTh = voc/isc). *Nota: El libro pide PSpice; se usa ngspice: la prueba simula la netlist problema-4-81.cir a circuito abierto y en corto.*

??? note "Desarrollo del problema 4.81"

    --8<-- "src/course/respuestas/cap04/desarrollo/problema_4_81.md"

??? example "Código del problema 4.81"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap04/problemas/problema_4_81.cir"
        ```

    === "Python"

        ```python title="problema_4_81.py"
        --8<-- "src/course/respuestas/cap04/problemas/problema_4_81.py"
        ```

    === "Octave"

        ```matlab title="problema_4_81.m"
        --8<-- "src/course/respuestas/cap04/problemas/problema_4_81.m"
        ```

</div>

## Sección 4.10

<div class="problema" id="p4-82" markdown>

[![Esquema del problema 4.82](img/cap04/esquema-problema-4-82.png){ align=right width="160" loading="lazy" }](img/cap04/esquema-problema-4-82.png)

**4.82** — p = 42.6 W

RTh = voc/isc = 0.6 Ω; i = 12/(0.6 + 2) y p = 2i².

??? note "Desarrollo del problema 4.82"

    --8<-- "src/course/respuestas/cap04/desarrollo/problema_4_82.md"

??? example "Código del problema 4.82"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap04/problemas/problema_4_82.cir"
        ```

    === "Python"

        ```python title="problema_4_82.py"
        --8<-- "src/course/respuestas/cap04/problemas/problema_4_82.py"
        ```

    === "Octave"

        ```matlab title="problema_4_82.m"
        --8<-- "src/course/respuestas/cap04/problemas/problema_4_82.m"
        ```

</div>

<div class="problema" id="p4-83" markdown>

**4.83** — VTh = 12 V; RTh = 8 Ω

VTh = voc y RTh = voc/isc.

??? note "Desarrollo del problema 4.83"

    --8<-- "src/course/respuestas/cap04/desarrollo/problema_4_83.md"

??? example "Código del problema 4.83"

    === "Python"

        ```python title="problema_4_83.py"
        --8<-- "src/course/respuestas/cap04/problemas/problema_4_83.py"
        ```

    === "Octave"

        ```matlab title="problema_4_83.m"
        --8<-- "src/course/respuestas/cap04/problemas/problema_4_83.m"
        ```

</div>

<div class="problema" id="p4-84" markdown>

[![Esquema del problema 4.84](img/cap04/esquema-problema-4-84.png){ align=right width="160" loading="lazy" }](img/cap04/esquema-problema-4-84.png)

**4.84** — VTh = 12 V; RTh = 0.4444 Ω

i = 10.8/4; la caída interna 1.2 V es RTh·i.

??? note "Desarrollo del problema 4.84"

    --8<-- "src/course/respuestas/cap04/desarrollo/problema_4_84.md"

??? example "Código del problema 4.84"

    === "Python"

        ```python title="problema_4_84.py"
        --8<-- "src/course/respuestas/cap04/problemas/problema_4_84.py"
        ```

    === "Octave"

        ```matlab title="problema_4_84.m"
        --8<-- "src/course/respuestas/cap04/problemas/problema_4_84.m"
        ```

</div>

<div class="problema" id="p4-85" markdown>

[![Figura 4.142 del libro](img/cap04/fig-4-142.png){ align=right width="160" loading="lazy" }](img/cap04/fig-4-142.png)

**4.85** — a) VTh = 24 V; a) RTh = 30 kΩ; b) Vab con 20 kΩ = 9.6 V

VTh = v + (v/R)·RTh en cada medición: sistema lineal 2×2; luego divisor de tensión.

??? note "Desarrollo del problema 4.85"

    --8<-- "src/course/respuestas/cap04/desarrollo/problema_4_85.md"

??? example "Código del problema 4.85"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap04/problemas/problema_4_85.cir"
        ```

    === "Python"

        ```python title="problema_4_85.py"
        --8<-- "src/course/respuestas/cap04/problemas/problema_4_85.py"
        ```

    === "Octave"

        ```matlab title="problema_4_85.m"
        --8<-- "src/course/respuestas/cap04/problemas/problema_4_85.m"
        ```

</div>

<div class="problema" id="p4-86" markdown>

[![Figura 4.143 del libro](img/cap04/fig-4-143.png){ align=right width="160" loading="lazy" }](img/cap04/fig-4-143.png)

**4.86** — VTh = 18 V; RTh = 10 Ω; a) i con 4 Ω = 1.286 A; b) p máx = 8.1 W

V = VTh − RTh·i con las filas de 8 Ω y 14 Ω; luego i = VTh/(RTh + R) y p = VTh²/(4RTh). *Nota: La tabla da 8 V para R = 2 Ω, pero con 1.5 A la tensión debe ser 3 V (V = iR); la corriente de esa fila coincide con el equivalente (18/12 = 1.5 A).*

??? note "Desarrollo del problema 4.86"

    --8<-- "src/course/respuestas/cap04/desarrollo/problema_4_86.md"

??? example "Código del problema 4.86"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap04/problemas/problema_4_86.cir"
        ```

    === "Python"

        ```python title="problema_4_86.py"
        --8<-- "src/course/respuestas/cap04/problemas/problema_4_86.py"
        ```

    === "Octave"

        ```matlab title="problema_4_86.m"
        --8<-- "src/course/respuestas/cap04/problemas/problema_4_86.m"
        ```

</div>

<div class="problema" id="p4-87" markdown>

[![Esquema del problema 4.87](img/cap04/esquema-problema-4-87.png){ align=right width="160" loading="lazy" }](img/cap04/esquema-problema-4-87.png)

**4.87** — a) Is = 9.976 mA; a) Rs = 199.5 kΩ; b) lectura con 4 kΩ = 9.779 mA

Divisor de corriente Is·Rs/(Rs + Rm) con Rm = 20 Ω y 2020 Ω; luego Rm = 4020 Ω. *Nota: Se toma el resistor agregado en serie con el amperímetro; en paralelo, los datos llevan a una Rs negativa.*

??? note "Desarrollo del problema 4.87"

    --8<-- "src/course/respuestas/cap04/desarrollo/problema_4_87.md"

??? example "Código del problema 4.87"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap04/problemas/problema_4_87.cir"
        ```

    === "Python"

        ```python title="problema_4_87.py"
        --8<-- "src/course/respuestas/cap04/problemas/problema_4_87.py"
        ```

    === "Octave"

        ```matlab title="problema_4_87.m"
        --8<-- "src/course/respuestas/cap04/problemas/problema_4_87.m"
        ```

</div>

<div class="problema" id="p4-88" markdown>

[![Figura 4.144 del libro](img/cap04/fig-4-144.png){ align=right width="160" loading="lazy" }](img/cap04/fig-4-144.png)

**4.88** — VTh = 72 V; RTh = 44 kΩ; a) Io con 500 Ω = 1.548 mA; b) Io con 0 Ω = 1.565 mA

Thevenin visto por la rama a-b sin el 2 kΩ; Io = VTh/(RTh + 2 kΩ + Ri). *Nota: Se toma el amperímetro en serie con el 2 kΩ, que es la rama de Io.*

??? note "Desarrollo del problema 4.88"

    --8<-- "src/course/respuestas/cap04/desarrollo/problema_4_88.md"

??? example "Código del problema 4.88"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap04/problemas/problema_4_88.cir"
        ```

    === "Python"

        ```python title="problema_4_88.py"
        --8<-- "src/course/respuestas/cap04/problemas/problema_4_88.py"
        ```

    === "Octave"

        ```matlab title="problema_4_88.m"
        --8<-- "src/course/respuestas/cap04/problemas/problema_4_88.m"
        ```

</div>

<div class="problema" id="p4-89" markdown>

[![Figura 4.145 del libro](img/cap04/fig-4-145.png){ align=right width="160" loading="lazy" }](img/cap04/fig-4-145.png)

**4.89** — a) lectura = 100 µA; b) lectura = 100 µA

Análisis nodal con el amperímetro como cortocircuito; en b) la fuente va en la diagonal L–N. *Nota: Las dos lecturas coinciden, como anticipa el teorema de reciprocidad.*

??? note "Desarrollo del problema 4.89"

    --8<-- "src/course/respuestas/cap04/desarrollo/problema_4_89.md"

??? example "Código del problema 4.89"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap04/problemas/problema_4_89.cir"
        ```

    === "Python"

        ```python title="problema_4_89.py"
        --8<-- "src/course/respuestas/cap04/problemas/problema_4_89.py"
        ```

    === "Octave"

        ```matlab title="problema_4_89.m"
        --8<-- "src/course/respuestas/cap04/problemas/problema_4_89.m"
        ```

</div>

<div class="problema" id="p4-90" markdown>

[![Figura 4.146 del libro](img/cap04/fig-4-146.png){ align=right width="160" loading="lazy" }](img/cap04/fig-4-146.png)

**4.90** — R del cursor = 21.3 Ω; fracción del recorrido = 0.213

Equilibrio del puente: R1/R2 = R3/Rx; la escala del potenciómetro es lineal.

??? note "Desarrollo del problema 4.90"

    --8<-- "src/course/respuestas/cap04/desarrollo/problema_4_90.md"

??? example "Código del problema 4.90"

    === "Python"

        ```python title="problema_4_90.py"
        --8<-- "src/course/respuestas/cap04/problemas/problema_4_90.py"
        ```

    === "Octave"

        ```matlab title="problema_4_90.m"
        --8<-- "src/course/respuestas/cap04/problemas/problema_4_90.m"
        ```

</div>

<div class="problema" id="p4-91" markdown>

[![Figura 4.147 del libro](img/cap04/fig-4-147.png){ align=right width="160" loading="lazy" }](img/cap04/fig-4-147.png)

**4.91** — a) R1 = 1000 Ω; a) R3 = 200 Ω; b) R1 = 1000 Ω; b) R3 = 2000 Ω

Equilibrio: Rx = Rp·R3/R1; R3/R1 = 10/50 en a) y 100/50 en b). *Nota: Es válido cualquier par con esa razón; se eligió R1 = 1 kΩ.*

??? note "Desarrollo del problema 4.91"

    --8<-- "src/course/respuestas/cap04/desarrollo/problema_4_91.md"

??? example "Código del problema 4.91"

    === "Python"

        ```python title="problema_4_91.py"
        --8<-- "src/course/respuestas/cap04/problemas/problema_4_91.py"
        ```

    === "Octave"

        ```matlab title="problema_4_91.m"
        --8<-- "src/course/respuestas/cap04/problemas/problema_4_91.m"
        ```

</div>

<div class="problema" id="p4-92" markdown>

[![Figura 4.148 del libro](img/cap04/fig-4-148.png){ align=right width="160" loading="lazy" }](img/cap04/fig-4-148.png)

**4.92** — equilibrado = sí; VTh con 18 kΩ = −20.62 V; R = 6.398 kΩ; p máx = 16.62 mW

Equilibrio: 3k·10k = 6k·5k. Con 18 kΩ, Thevenin entre a y b (el 2 kΩ de la fuente entra en RTh).

??? note "Desarrollo del problema 4.92"

    --8<-- "src/course/respuestas/cap04/desarrollo/problema_4_92.md"

??? example "Código del problema 4.92"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap04/problemas/problema_4_92.cir"
        ```

    === "Python"

        ```python title="problema_4_92.py"
        --8<-- "src/course/respuestas/cap04/problemas/problema_4_92.py"
        ```

    === "Octave"

        ```matlab title="problema_4_92.m"
        --8<-- "src/course/respuestas/cap04/problemas/problema_4_92.m"
        ```

</div>

## Mayor extensión

<div class="problema" id="p4-93" markdown>

[![Figura 4.149 del libro](img/cap04/fig-4-149.png){ align=right width="160" loading="lazy" }](img/cap04/fig-4-149.png)

**4.93** — ix = $\dfrac{v_s}{R_s + (1+\beta)R_o}$

Transformación de la fuente dependiente y LTK en el único lazo.

??? note "Desarrollo del problema 4.93"

    --8<-- "src/course/respuestas/cap04/desarrollo/problema_4_93.md"

??? example "Código del problema 4.93"

    === "Python"

        ```python title="problema_4_93.py"
        --8<-- "src/course/respuestas/cap04/problemas/problema_4_93.py"
        ```

    === "Octave"

        ```matlab title="problema_4_93.m"
        --8<-- "src/course/respuestas/cap04/problemas/problema_4_93.m"
        ```

</div>

<div class="problema" id="p4-94" markdown>

[![Figura 4.150 del libro](img/cap04/fig-4-150.png){ align=right width="160" loading="lazy" }](img/cap04/fig-4-150.png)

**4.94** — a) Rs = 700 Ω; a) Rp = 114.3 Ω; b) i con 50 Ω = 10 mA

Divisor de tensión y resistencia de salida; en b) Thevenin de 1.5 V y 100 Ω con la carga.

??? note "Desarrollo del problema 4.94"

    --8<-- "src/course/respuestas/cap04/desarrollo/problema_4_94.md"

??? example "Código del problema 4.94"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap04/problemas/problema_4_94.cir"
        ```

    === "Python"

        ```python title="problema_4_94.py"
        --8<-- "src/course/respuestas/cap04/problemas/problema_4_94.py"
        ```

    === "Octave"

        ```matlab title="problema_4_94.m"
        --8<-- "src/course/respuestas/cap04/problemas/problema_4_94.m"
        ```

</div>

<div class="problema" id="p4-95" markdown>

[![Esquema del problema 4.95](img/cap04/esquema-problema-4-95.png){ align=right width="160" loading="lazy" }](img/cap04/esquema-problema-4-95.png)

**4.95** — VTh = 5.333 V; RTh = 66.67 kΩ

Resistencia del voltímetro = sensibilidad × escala; sistema lineal 2×2 en VTh y RTh.

??? note "Desarrollo del problema 4.95"

    --8<-- "src/course/respuestas/cap04/desarrollo/problema_4_95.md"

??? example "Código del problema 4.95"

    === "Python"

        ```python title="problema_4_95.py"
        --8<-- "src/course/respuestas/cap04/problemas/problema_4_95.py"
        ```

    === "Octave"

        ```matlab title="problema_4_95.m"
        --8<-- "src/course/respuestas/cap04/problemas/problema_4_95.m"
        ```

</div>

<div class="problema" id="p4-96" markdown>

[![Figura 4.151 del libro](img/cap04/fig-4-151.png){ align=right width="160" loading="lazy" }](img/cap04/fig-4-151.png)

**4.96** — VTh = 5.143 V; RTh = 37.14 Ω; a) R = 20 Ω; b) R = 0 Ω; b) i máx = 0.1385 A

Thevenin entre 3 y 2; a) divisor Vo = VTh·R/(R + RTh) = 1.8 V; b) la corriente VTh/(R + RTh) es máxima con R = 0.

??? note "Desarrollo del problema 4.96"

    --8<-- "src/course/respuestas/cap04/desarrollo/problema_4_96.md"

??? example "Código del problema 4.96"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap04/problemas/problema_4_96.cir"
        ```

    === "Python"

        ```python title="problema_4_96.py"
        --8<-- "src/course/respuestas/cap04/problemas/problema_4_96.py"
        ```

    === "Octave"

        ```matlab title="problema_4_96.m"
        --8<-- "src/course/respuestas/cap04/problemas/problema_4_96.m"
        ```

</div>

<div class="problema" id="p4-97" markdown>

[![Figura 4.152 del libro](img/cap04/fig-4-152.png){ align=right width="160" loading="lazy" }](img/cap04/fig-4-152.png)

**4.97** — VTh = 4.8 V; RTh = 2.4 kΩ

Divisor de tensión entre B y E; RTh = 6∥4 kΩ con la fuente de 12 V en corto.

??? note "Desarrollo del problema 4.97"

    --8<-- "src/course/respuestas/cap04/desarrollo/problema_4_97.md"

??? example "Código del problema 4.97"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap04/problemas/problema_4_97.cir"
        ```

    === "Python"

        ```python title="problema_4_97.py"
        --8<-- "src/course/respuestas/cap04/problemas/problema_4_97.py"
        ```

    === "Octave"

        ```matlab title="problema_4_97.m"
        --8<-- "src/course/respuestas/cap04/problemas/problema_4_97.m"
        ```

</div>

<div class="problema" id="p4-98" markdown>

[![Figura 4.66 del libro](img/cap04/fig-4-66.png){ align=right width="160" loading="lazy" }](img/cap04/fig-4-66.png)

**4.98** — i 40 Ω = 0.1984 A; p 40 Ω = 1.575 W

Análisis nodal en los vértices del galvanómetro (T y B). *Nota: La figura no marca la polaridad de la batería; se da el módulo de la corriente.*

??? note "Desarrollo del problema 4.98"

    --8<-- "src/course/respuestas/cap04/desarrollo/problema_4_98.md"

??? example "Código del problema 4.98"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap04/problemas/problema_4_98.cir"
        ```

    === "Python"

        ```python title="problema_4_98.py"
        --8<-- "src/course/respuestas/cap04/problemas/problema_4_98.py"
        ```

    === "Octave"

        ```matlab title="problema_4_98.m"
        --8<-- "src/course/respuestas/cap04/problemas/problema_4_98.m"
        ```

</div>
