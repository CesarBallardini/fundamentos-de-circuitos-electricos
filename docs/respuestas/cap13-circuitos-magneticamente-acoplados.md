# Respuestas del capítulo 13: Circuitos magnéticamente acoplados

Respuestas de todos los problemas de fin de capítulo, calculadas con las soluciones de
`src/course/respuestas/cap13/soluciones_cap13.py` y verificadas por sus pruebas.
No provienen del apéndice de respuestas del libro.
Las magnitudes van en unidades del SI y los fasores en forma polar (módulo∠ángulo).
La caja «Código del problema» de cada problema trae su planteo en ngspice (si tiene un circuito), Python
y Octave: tres programas sueltos, que se pueden copiar y correr por separado, y que las pruebas comparan
con estas respuestas.
Los problemas desarrollados tienen además la caja «Desarrollo del problema», con el planteo, las
ecuaciones, la solución y su verificación.

## Sección 13.2

<div class="problema" id="p13-1" markdown>

[![Figura 13.72 del libro](img/cap13/fig-13-72.png){ align=right width="160" loading="lazy" }](img/cap13/fig-13-72.png)

**13.1** — L = 10 H

L = ΣL + 2Σ(±M): la corriente entra por el punto en la de 6 H y en la de 10 H y sale por él en la de 8 H; 24 + 2(−4 − 5 + 2). *Nota: Puntos: 6 H a la izquierda, 8 H a la derecha, 10 H a la izquierda. Con la corriente de izquierda a derecha, el par 6–8 y el par 8–10 se oponen (−M) y el par 6–10 se suma (+M).*

??? note "Desarrollo del problema 13.1"

    --8<-- "src/course/respuestas/cap13/desarrollo/problema_13_1.md"

??? example "Código del problema 13.1"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap13/problemas/problema_13_1.cir"
        ```

    === "Python"

        ```python title="problema_13_1.py"
        --8<-- "src/course/respuestas/cap13/problemas/problema_13_1.py"
        ```

    === "Octave"

        ```matlab title="problema_13_1.m"
        --8<-- "src/course/respuestas/cap13/problemas/problema_13_1.m"
        ```

</div>

<div class="problema" id="p13-2" markdown>

[![Figura 13.73 del libro](img/cap13/fig-13-73.png){ align=right width="160" loading="lazy" }](img/cap13/fig-13-73.png)

**13.2** — L = 22 H

L = ΣL + 2Σ(±M) = 30 + 2(6 − 6 − 4). *Nota: Puntos: 10 H y 12 H a la izquierda, 8 H a la derecha. La corriente entra por el punto en las dos primeras (+M entre ellas) y sale por el de la de 8 H (−M con cada una de las otras).*

??? note "Desarrollo del problema 13.2"

    --8<-- "src/course/respuestas/cap13/desarrollo/problema_13_2.md"

??? example "Código del problema 13.2"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap13/problemas/problema_13_2.cir"
        ```

    === "Python"

        ```python title="problema_13_2.py"
        --8<-- "src/course/respuestas/cap13/problemas/problema_13_2.py"
        ```

    === "Octave"

        ```matlab title="problema_13_2.m"
        --8<-- "src/course/respuestas/cap13/problemas/problema_13_2.m"
        ```

</div>

<div class="problema" id="p13-3" markdown>

[![Esquema del problema 13.3](img/cap13/esquema-problema-13-3.png){ align=right width="160" loading="lazy" }](img/cap13/esquema-problema-13-3.png)

**13.3** — L1 = 0.15 H; L2 = 0.05 H; M = 0.025 H; k = 0.2887

L1 + L2 ± 2M = 250 y 150 mH: 4M = 100 mH y L1 + L2 = 200 mH; con L1 = 3L2; k = M/√(L1L2).

??? note "Desarrollo del problema 13.3"

    --8<-- "src/course/respuestas/cap13/desarrollo/problema_13_3.md"

??? example "Código del problema 13.3"

    === "Python"

        ```python title="problema_13_3.py"
        --8<-- "src/course/respuestas/cap13/problemas/problema_13_3.py"
        ```

    === "Octave"

        ```matlab title="problema_13_3.m"
        --8<-- "src/course/respuestas/cap13/problemas/problema_13_3.m"
        ```

</div>

<div class="problema" id="p13-4" markdown>

[![Figura 13.74 del libro](img/cap13/fig-13-74.png){ align=right width="160" loading="lazy" }](img/cap13/fig-13-74.png)

**13.4** — Leq a) = $L_1 + L_2 + 2M$ H; Leq b) = $(L_1L_2 - M^2)/(L_1 + L_2 - 2M)$ H

a) LTK: v = (L1 + M)di/dt + (L2 + M)di/dt. b) v = L1 di1/dt + M di2/dt = M di1/dt + L2 di2/dt; se despejan di1/dt y di2/dt y Leq = v/(di1/dt + di2/dt). *Nota: En a) la corriente entra por el punto de L1 y, después de recorrerla, por el de L2: las dos mutuas suman. En b) los dos puntos están en el borne superior, y las dos corrientes entran por ellos. Las pruebas comparan las dos fórmulas con el análisis nodal y con ngspice para valores de ejemplo.*

??? note "Desarrollo del problema 13.4"

    --8<-- "src/course/respuestas/cap13/desarrollo/problema_13_4.md"

??? example "Código del problema 13.4"

    === "Python"

        ```python title="problema_13_4.py"
        --8<-- "src/course/respuestas/cap13/problemas/problema_13_4.py"
        ```

    === "Octave"

        ```matlab title="problema_13_4.m"
        --8<-- "src/course/respuestas/cap13/problemas/problema_13_4.m"
        ```

</div>

<div class="problema" id="p13-5" markdown>

[![Figura 13.74 del libro](img/cap13/fig-13-74.png){ align=right width="160" loading="lazy" }](img/cap13/fig-13-74.png)

**13.5** — M = 0.01936 H; Leq serie = 0.1237 H; Leq paralelo = 0.02431 H

M = k√(L1L2); la máxima es la conexión aditiva: serie L1 + L2 + 2M, paralelo (L1L2 − M²)/(L1 + L2 − 2M).

??? note "Desarrollo del problema 13.5"

    --8<-- "src/course/respuestas/cap13/desarrollo/problema_13_5.md"

??? example "Código del problema 13.5"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap13/problemas/problema_13_5.cir"
        ```

    === "Python"

        ```python title="problema_13_5.py"
        --8<-- "src/course/respuestas/cap13/problemas/problema_13_5.py"
        ```

    === "Octave"

        ```matlab title="problema_13_5.m"
        --8<-- "src/course/respuestas/cap13/problemas/problema_13_5.m"
        ```

</div>

<div class="problema" id="p13-6" markdown>

[![Figura 13.75 del libro](img/cap13/fig-13-75.png){ align=right width="160" loading="lazy" }](img/cap13/fig-13-75.png)

**13.6** — I1 = 0.5493∠−90.00° A; i1(t) = $0.5493\cos(2000t - 90^\circ)$ A; V2 = 10.68 V; v2(t) = $10.68\cos(2000t)$ V

V1 = jωL1I1 − jωMI2 y V2 = jωL2I2 − jωMI1 (fasores de pico, ωL1 = 80 Ω, ωL2 = 10 Ω, ωM = 16.97 Ω). *Nota: i1 entra por el punto de L1 (arriba); i2 entra por el borne de arriba de L2, que no tiene punto (está abajo): las corrientes entran por terminales opuestos y las mutuas llevan signo menos.*

??? note "Desarrollo del problema 13.6"

    --8<-- "src/course/respuestas/cap13/desarrollo/problema_13_6.md"

??? example "Código del problema 13.6"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap13/problemas/problema_13_6.cir"
        ```

    === "Python"

        ```python title="problema_13_6.py"
        --8<-- "src/course/respuestas/cap13/problemas/problema_13_6.py"
        ```

    === "Octave"

        ```matlab title="problema_13_6.m"
        --8<-- "src/course/respuestas/cap13/problemas/problema_13_6.m"
        ```

</div>

<div class="problema" id="p13-7" markdown>

[![Figura 13.76 del libro](img/cap13/fig-13-76.png){ align=right width="160" loading="lazy" }](img/cap13/fig-13-76.png)

**13.7** — Vo = 0.5405∠144.16° V

Lazos (o nodal con las bobinas como ramas): Z1 = 2 + j6, Z2 = 2 − j1 + j4, ±jM = j1. *Nota: Punto del primario arriba y del secundario abajo. Con las corrientes de malla en sentido horario, las dos entran por los puntos (la del secundario sube por la bobina), y la mutua lleva +j1 en las dos ecuaciones.*

??? note "Desarrollo del problema 13.7"

    --8<-- "src/course/respuestas/cap13/desarrollo/problema_13_7.md"

??? example "Código del problema 13.7"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap13/problemas/problema_13_7.cir"
        ```

    === "Python"

        ```python title="problema_13_7.py"
        --8<-- "src/course/respuestas/cap13/problemas/problema_13_7.py"
        ```

    === "Octave"

        ```matlab title="problema_13_7.m"
        --8<-- "src/course/respuestas/cap13/problemas/problema_13_7.m"
        ```

</div>

<div class="problema" id="p13-8" markdown>

[![Figura 13.77 del libro](img/cap13/fig-13-77.png){ align=right width="160" loading="lazy" }](img/cap13/fig-13-77.png)

**13.8** — V = 0.4851∠−14.04° V; v(t) = $0.4851\cos(4t - 14.04^\circ)$ V

A ω = 4: j8, j4 y jωM = j4 Ω; dos lazos acoplados sólo por la mutua; fasores de pico. *Nota: Los dos puntos están arriba; las corrientes de malla horarias bajan por la de 2 H (entra por el punto) y suben por la de 1 H (sale por el punto): la mutua lleva −j4 en las ecuaciones de lazo.*

??? note "Desarrollo del problema 13.8"

    --8<-- "src/course/respuestas/cap13/desarrollo/problema_13_8.md"

??? example "Código del problema 13.8"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap13/problemas/problema_13_8.cir"
        ```

    === "Python"

        ```python title="problema_13_8.py"
        --8<-- "src/course/respuestas/cap13/problemas/problema_13_8.py"
        ```

    === "Octave"

        ```matlab title="problema_13_8.m"
        --8<-- "src/course/respuestas/cap13/problemas/problema_13_8.m"
        ```

</div>

<div class="problema" id="p13-9" markdown>

[![Figura 13.78 del libro](img/cap13/fig-13-78.png){ align=right width="160" loading="lazy" }](img/cap13/fig-13-78.png)

**13.9** — Vx = 2.074∠21.11° V

Nodal con las bobinas como ramas (o lazos): la fuente de corriente fija la malla de la derecha. *Nota: Los dos puntos están abajo. Las mallas de la izquierda y del medio, horarias, bajan por la bobina de la izquierda (sale por el punto) y suben por la del medio (entra por el punto): la mutua lleva −j1. Primario y secundario no están unidos; Vx no depende de unir sus referencias.*

??? note "Desarrollo del problema 13.9"

    --8<-- "src/course/respuestas/cap13/desarrollo/problema_13_9.md"

??? example "Código del problema 13.9"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap13/problemas/problema_13_9.cir"
        ```

    === "Python"

        ```python title="problema_13_9.py"
        --8<-- "src/course/respuestas/cap13/problemas/problema_13_9.py"
        ```

    === "Octave"

        ```matlab title="problema_13_9.m"
        --8<-- "src/course/respuestas/cap13/problemas/problema_13_9.m"
        ```

</div>

<div class="problema" id="p13-10" markdown>

[![Figura 13.79 del libro](img/cap13/fig-13-79.png){ align=right width="160" loading="lazy" }](img/cap13/fig-13-79.png)

**13.10** — Vo = −2.182 V; vo(t) = $2.182\cos(2t + 180^\circ)$ V

A ω = 2: j4, j4, jωM = j1 y −j1 Ω; el secundario es j4 en serie con −j1 y la tensión mutua j1·I1. *Nota: Los dos puntos están arriba: la corriente del primario entra por el punto y la del secundario (horaria) sale por el suyo, de modo que la mutua lleva −j1 en las ecuaciones de lazo.*

??? note "Desarrollo del problema 13.10"

    --8<-- "src/course/respuestas/cap13/desarrollo/problema_13_10.md"

??? example "Código del problema 13.10"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap13/problemas/problema_13_10.cir"
        ```

    === "Python"

        ```python title="problema_13_10.py"
        --8<-- "src/course/respuestas/cap13/problemas/problema_13_10.py"
        ```

    === "Octave"

        ```matlab title="problema_13_10.m"
        --8<-- "src/course/respuestas/cap13/problemas/problema_13_10.m"
        ```

</div>

<div class="problema" id="p13-11" markdown>

[![Figura 13.80 del libro](img/cap13/fig-13-80.png){ align=right width="160" loading="lazy" }](img/cap13/fig-13-80.png)

**13.11** — Ix = 1.074∠−65.98° A; ix(t) = $1.074\cos(600t - 65.98^\circ)$ A

Mallas a ω = 600: j480, j720, jωM = j360 y −j138.9 Ω; la fuente de corriente fija la malla de la izquierda; fasores de pico. *Nota: El enunciado da «ix = 4 cos 600t A y vx = 110 cos(600t + 30°)»: se leen como is y vs, las fuentes de la figura (ix es la incógnita). La corriente de la bobina de 800 mH entra por su punto; ix baja por la de 1200 mH hacia su punto, que está abajo, y sale por él: la mutua resta (−j360·I).*

??? note "Desarrollo del problema 13.11"

    --8<-- "src/course/respuestas/cap13/desarrollo/problema_13_11.md"

??? example "Código del problema 13.11"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap13/problemas/problema_13_11.cir"
        ```

    === "Python"

        ```python title="problema_13_11.py"
        --8<-- "src/course/respuestas/cap13/problemas/problema_13_11.py"
        ```

    === "Octave"

        ```matlab title="problema_13_11.m"
        --8<-- "src/course/respuestas/cap13/problemas/problema_13_11.m"
        ```

</div>

<div class="problema" id="p13-12" markdown>

[![Figura 13.81 del libro](img/cap13/fig-13-81.png){ align=right width="160" loading="lazy" }](img/cap13/fig-13-81.png)

**13.12** — Leq = 7.111 H

Impedancia reflejada: Leq = 2 + 6 − M²/(8 + 10) = 8 − 16/18. *Nota: El resultado no depende de los puntos (M aparece al cuadrado); el secundario está aislado del primario.*

??? note "Desarrollo del problema 13.12"

    --8<-- "src/course/respuestas/cap13/desarrollo/problema_13_12.md"

??? example "Código del problema 13.12"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap13/problemas/problema_13_12.cir"
        ```

    === "Python"

        ```python title="problema_13_12.py"
        --8<-- "src/course/respuestas/cap13/problemas/problema_13_12.py"
        ```

    === "Octave"

        ```matlab title="problema_13_12.m"
        --8<-- "src/course/respuestas/cap13/problemas/problema_13_12.m"
        ```

</div>

<div class="problema" id="p13-13" markdown>

[![Figura 13.82 del libro](img/cap13/fig-13-82.png){ align=right width="160" loading="lazy" }](img/cap13/fig-13-82.png)

**13.13** — Z = 6.257∠46.49° Ω

Z = 4 + j5 + ω²M²/(4 + j5 − j1 + j2) = 4 + j5 + 4/(4 + j6). *Nota: La impedancia reflejada no depende de los puntos (M al cuadrado).*

??? note "Desarrollo del problema 13.13"

    --8<-- "src/course/respuestas/cap13/desarrollo/problema_13_13.md"

??? example "Código del problema 13.13"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap13/problemas/problema_13_13.cir"
        ```

    === "Python"

        ```python title="problema_13_13.py"
        --8<-- "src/course/respuestas/cap13/problemas/problema_13_13.py"
        ```

    === "Octave"

        ```matlab title="problema_13_13.m"
        --8<-- "src/course/respuestas/cap13/problemas/problema_13_13.m"
        ```

</div>

<div class="problema" id="p13-14" markdown>

[![Figura 13.83 del libro](img/cap13/fig-13-83.png){ align=right width="160" loading="lazy" }](img/cap13/fig-13-83.png)

**13.14** — VTh = 5.349∠34.11° V; ZTh = 4.072∠68.39° Ω

VTh: lazo único (a abierto) con L1 + L2 − 2M en serie; ZTh: corriente de cortocircuito de a a b. *Nota: Puntos en los extremos exteriores (izquierda de j6, derecha de j8): una corriente que recorre las dos bobinas entra por un punto y sale por el otro, y la mutua resta (j6 + j8 − 2·j2).*

??? note "Desarrollo del problema 13.14"

    --8<-- "src/course/respuestas/cap13/desarrollo/problema_13_14.md"

??? example "Código del problema 13.14"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap13/problemas/problema_13_14.cir"
        ```

    === "Python"

        ```python title="problema_13_14.py"
        --8<-- "src/course/respuestas/cap13/problemas/problema_13_14.py"
        ```

    === "Octave"

        ```matlab title="problema_13_14.m"
        --8<-- "src/course/respuestas/cap13/problemas/problema_13_14.m"
        ```

</div>

<div class="problema" id="p13-15" markdown>

[![Figura 13.84 del libro](img/cap13/fig-13-84.png){ align=right width="160" loading="lazy" }](img/cap13/fig-13-84.png)

**13.15** — IN = 0.6871∠6.37° A; ZN = 19.53∠87.06° Ω

IN: corriente de cortocircuito de a a b; ZN = VTh/IN; nodal con las bobinas como ramas. *Nota: La corriente que baja por j10 sale por su punto (abajo); la que va hacia a por j20 entra por su punto (en a): la mutua cambia de signo según el sentido de cada corriente de malla.*

??? note "Desarrollo del problema 13.15"

    --8<-- "src/course/respuestas/cap13/desarrollo/problema_13_15.md"

??? example "Código del problema 13.15"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap13/problemas/problema_13_15.cir"
        ```

    === "Python"

        ```python title="problema_13_15.py"
        --8<-- "src/course/respuestas/cap13/problemas/problema_13_15.py"
        ```

    === "Octave"

        ```matlab title="problema_13_15.m"
        --8<-- "src/course/respuestas/cap13/problemas/problema_13_15.m"
        ```

</div>

<div class="problema" id="p13-16" markdown>

[![Figura 13.85 del libro](img/cap13/fig-13-85.png){ align=right width="160" loading="lazy" }](img/cap13/fig-13-85.png)

**13.16** — IN = 1.625∠−12.91° A; ZN = 1.885∠18.40° Ω

Cortocircuito en a-b: el secundario queda j6 en corto; IN = jωM·I1/(j6) con I1 de la malla primaria con la reflejada; ZN = VTh/IN. *Nota: Los dos puntos están arriba: IN, de a hacia b por fuera, es la corriente que sale por el punto del secundario. El secundario no tiene conexión con el primario; su borne b se une a la referencia con una fuente de 0 V, por la que no circula corriente.*

??? note "Desarrollo del problema 13.16"

    --8<-- "src/course/respuestas/cap13/desarrollo/problema_13_16.md"

??? example "Código del problema 13.16"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap13/problemas/problema_13_16.cir"
        ```

    === "Python"

        ```python title="problema_13_16.py"
        --8<-- "src/course/respuestas/cap13/problemas/problema_13_16.py"
        ```

    === "Octave"

        ```matlab title="problema_13_16.m"
        --8<-- "src/course/respuestas/cap13/problemas/problema_13_16.m"
        ```

</div>

<div class="problema" id="p13-17" markdown>

[![Figura 13.86 del libro](img/cap13/fig-13-86.png){ align=right width="160" loading="lazy" }](img/cap13/fig-13-86.png)

**13.17** — ω = 2667 rad/s; Zent = 28.97∠63.18° Ω

ω = 40/0.015 = 2667 rad/s; M = 0.6√(12·30) mH; Zent = 10 + jωL1 + ω²M²/(60 + jωL2 + j40). *Nota: La impedancia reflejada no depende de los puntos.*

??? note "Desarrollo del problema 13.17"

    --8<-- "src/course/respuestas/cap13/desarrollo/problema_13_17.md"

??? example "Código del problema 13.17"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap13/problemas/problema_13_17.cir"
        ```

    === "Python"

        ```python title="problema_13_17.py"
        --8<-- "src/course/respuestas/cap13/problemas/problema_13_17.py"
        ```

    === "Octave"

        ```matlab title="problema_13_17.m"
        --8<-- "src/course/respuestas/cap13/problemas/problema_13_17.m"
        ```

</div>

<div class="problema" id="p13-18" markdown>

[![Figura 13.87 del libro](img/cap13/fig-13-87.png){ align=right width="160" loading="lazy" }](img/cap13/fig-13-87.png)

**13.18** — VTh = 174.2∠9.76° V; ZTh = 11.32∠85.01° Ω

jωM = 0.5√(5·20) j = j5 Ω; VTh con a abierto (sólo circula la malla de la fuente); ZTh con la corriente de cortocircuito. *Nota: Los dos puntos están arriba. Con a abierto la corriente baja por j5 (entra por su punto) y en j20 induce j5·I con el + en su punto: VTh = Vm + j5·I. Con carga, la corriente que sube por j20 sale por su punto.*

??? note "Desarrollo del problema 13.18"

    --8<-- "src/course/respuestas/cap13/desarrollo/problema_13_18.md"

??? example "Código del problema 13.18"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap13/problemas/problema_13_18.cir"
        ```

    === "Python"

        ```python title="problema_13_18.py"
        --8<-- "src/course/respuestas/cap13/problemas/problema_13_18.py"
        ```

    === "Octave"

        ```matlab title="problema_13_18.m"
        --8<-- "src/course/respuestas/cap13/problemas/problema_13_18.m"
        ```

</div>

<div class="problema" id="p13-19" markdown>

[![Figura 13.88 del libro](img/cap13/fig-13-88.png){ align=right width="160" loading="lazy" }](img/cap13/fig-13-88.png)

**13.19** — Za = 65∠90.00° Ω; Zb = 55∠90.00° Ω; Zc = 25∠−90.00° Ω

T equivalente con los bornes inferiores comunes: Za = j(ωL1 − ωM), Zb = j(ωL2 − ωM), Zc = jωM, con M = −25 Ω porque los puntos están en extremos opuestos. *Nota: I1 entra por el borne sin punto de j40 e I2 por el borne con punto de j30: V1 = j40I1 − j25I2 y V2 = −j25I1 + j30I2. La T tiene j65 Ω en el primario, j55 Ω en el secundario y −j25 Ω en la rama común (un capacitor a una frecuencia dada).*

??? note "Desarrollo del problema 13.19"

    --8<-- "src/course/respuestas/cap13/desarrollo/problema_13_19.md"

??? example "Código del problema 13.19"

    === "Python"

        ```python title="problema_13_19.py"
        --8<-- "src/course/respuestas/cap13/problemas/problema_13_19.py"
        ```

    === "Octave"

        ```matlab title="problema_13_19.m"
        --8<-- "src/course/respuestas/cap13/problemas/problema_13_19.m"
        ```

</div>

## Sección 13.3

<div class="problema" id="p13-20" markdown>

[![Figura 13.89 del libro](img/cap13/fig-13-89.png){ align=right width="160" loading="lazy" }](img/cap13/fig-13-89.png)

**13.20** — I1 = 2.462∠72.18° A; I2 = 0.878∠−97.48° A; I3 = 3.329∠74.89° A; w(2 ms) = 0.0463 J

Nodal con las bobinas como ramas; L1 = L2 = 10 mH, M = 0.5·10 mH; w = ½L1i1² + ½L2i2² + Mi1i2 con i = √2·Re(I·e^(jωt)) en t = 2 ms. *Nota: Los dos puntos están a la izquierda e I1 e I2 entran por ellos: la mutua suma (+j5 Ω y +Mi1i2). Los fasores de las fuentes son eficaces (sin rótulo, desde 11.4); si se leyeran como de pico, la energía sería la mitad.*

??? note "Desarrollo del problema 13.20"

    --8<-- "src/course/respuestas/cap13/desarrollo/problema_13_20.md"

??? example "Código del problema 13.20"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap13/problemas/problema_13_20.cir"
        ```

    === "Python"

        ```python title="problema_13_20.py"
        --8<-- "src/course/respuestas/cap13/problemas/problema_13_20.py"
        ```

    === "Octave"

        ```matlab title="problema_13_20.m"
        --8<-- "src/course/respuestas/cap13/problemas/problema_13_20.m"
        ```

</div>

<div class="problema" id="p13-21" markdown>

[![Figura 13.90 del libro](img/cap13/fig-13-90.png){ align=right width="160" loading="lazy" }](img/cap13/fig-13-90.png)

**13.21** — I1 = 4.254∠−8.52° A; I2 = 1.564∠27.51° A; P 4 Ω = 9.781 W; con fasor de pico: P 4 Ω = 4.891 W

Mallas horarias: (7 + j6)I1 − 2I2 − jI2 = 36∠30° y −2I1 − jI1 + (6 + j3 − j4)I2 = 0; P = |I2|²·4. *Nota: I1 baja por j6 y entra por su punto; I2 sube por j3 y sale por el suyo: la mutua lleva −j1. El enunciado no dice si el fasor de la fuente es de pico o eficaz, y admite las dos lecturas; las corrientes son las mismas en ambas. La respuesta principal lo toma eficaz, como el libro desde la sección 11.4, así que P = |I2|²·R sin ½; el valor marcado «con fasor de pico» lo toma de pico, P = ½|I2|²·R, la mitad.*

??? note "Desarrollo del problema 13.21"

    --8<-- "src/course/respuestas/cap13/desarrollo/problema_13_21.md"

??? example "Código del problema 13.21"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap13/problemas/problema_13_21.cir"
        ```

    === "Python"

        ```python title="problema_13_21.py"
        --8<-- "src/course/respuestas/cap13/problemas/problema_13_21.py"
        ```

    === "Octave"

        ```matlab title="problema_13_21.m"
        --8<-- "src/course/respuestas/cap13/problemas/problema_13_21.m"
        ```

</div>

<div class="problema" id="p13-22" markdown>

[![Figura 13.91 del libro](img/cap13/fig-13-91.png){ align=right width="160" loading="lazy" }](img/cap13/fig-13-91.png)

**13.22** — Io = 1.304∠62.98° A

Nodal con las tres bobinas como ramas y sus tres mutuas (j20, j10, j30 Ω); Io = (Vs − Vr)/(−j50). *Nota: Los puntos de j40 (izquierda) y j60 (derecha) quedan en los extremos que no tocan el nodo central; el de j80 queda abajo, en la referencia. Con las corrientes entrando por los puntos, las tres mutuas suman; cada signo de las ecuaciones de lazo se obtiene al comparar el sentido de la malla con esos puntos.*

??? note "Desarrollo del problema 13.22"

    --8<-- "src/course/respuestas/cap13/desarrollo/problema_13_22.md"

??? example "Código del problema 13.22"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap13/problemas/problema_13_22.cir"
        ```

    === "Python"

        ```python title="problema_13_22.py"
        --8<-- "src/course/respuestas/cap13/problemas/problema_13_22.py"
        ```

    === "Octave"

        ```matlab title="problema_13_22.m"
        --8<-- "src/course/respuestas/cap13/problemas/problema_13_22.m"
        ```

</div>

<div class="problema" id="p13-23" markdown>

[![Figura 13.92 del libro](img/cap13/fig-13-92.png){ align=right width="160" loading="lazy" }](img/cap13/fig-13-92.png)

**13.23** — i1(t) = $3.082\cos(10t + 40.73^\circ)$ A; i2(t) = $2.367\cos(10t - 99.46^\circ)$ A; w(15 ms) = 0.9947 J

Mallas a ω = 10 (j5, −j4, j10, jωM = j2 Ω; fasores de pico); w = ½(0.5)i1² + ½(1)i2² + 0.2i1i2. *Nota: i1 e i2 entran por los puntos (los dos a la izquierda de su bobina): la mutua suma.*

??? note "Desarrollo del problema 13.23"

    --8<-- "src/course/respuestas/cap13/desarrollo/problema_13_23.md"

??? example "Código del problema 13.23"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap13/problemas/problema_13_23.cir"
        ```

    === "Python"

        ```python title="problema_13_23.py"
        --8<-- "src/course/respuestas/cap13/problemas/problema_13_23.py"
        ```

    === "Octave"

        ```matlab title="problema_13_23.m"
        --8<-- "src/course/respuestas/cap13/problemas/problema_13_23.m"
        ```

</div>

<div class="problema" id="p13-24" markdown>

[![Figura 13.93 del libro](img/cap13/fig-13-93.png){ align=right width="160" loading="lazy" }](img/cap13/fig-13-93.png)

**13.24** — k = 0.3536; Vo = 0.3216∠57.59° V; vo(t) = $0.3216\cos(4t + 57.59^\circ)$ V; w(2 s) = 1.168 J

k = M/√(L1L2); a ω = 4: j16, j8, jωM = j4, −j1 Ω; nodal con las bobinas como ramas (pico); w = ½L1i1² + ½L2i2² + Mi1i2 con las corrientes que entran por los puntos. *Nota: Punto del primario arriba y del secundario abajo; en la energía, i2 es la corriente que entra por el punto del secundario (sube por la bobina), y con esa referencia el término mutuo es +Mi1i2.*

??? note "Desarrollo del problema 13.24"

    --8<-- "src/course/respuestas/cap13/desarrollo/problema_13_24.md"

??? example "Código del problema 13.24"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap13/problemas/problema_13_24.cir"
        ```

    === "Python"

        ```python title="problema_13_24.py"
        --8<-- "src/course/respuestas/cap13/problemas/problema_13_24.py"
        ```

    === "Octave"

        ```matlab title="problema_13_24.m"
        --8<-- "src/course/respuestas/cap13/problemas/problema_13_24.m"
        ```

</div>

<div class="problema" id="p13-25" markdown>

[![Figura 13.94 del libro](img/cap13/fig-13-94.png){ align=right width="160" loading="lazy" }](img/cap13/fig-13-94.png)

**13.25** — Zab = 1.509∠17.91° Ω; Io = 2.2∠−94.88° A; io(t) = $2.2\cos(2t - 94.88^\circ)$ A

A ω = 2: −j1, j2, j2, j4 y jωM = j1 Ω; Zab = (2 − j1) ∥ [1 + j2 + 1/(3 + j6)]; Io = Vs/(4 + Zab) con Vs = 12∠−90° (pico). *Nota: Los dos puntos están arriba; como el secundario no tiene otra conexión, la impedancia reflejada ω²M²/Z22 no depende de ellos.*

??? note "Desarrollo del problema 13.25"

    --8<-- "src/course/respuestas/cap13/desarrollo/problema_13_25.md"

??? example "Código del problema 13.25"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap13/problemas/problema_13_25.cir"
        ```

    === "Python"

        ```python title="problema_13_25.py"
        --8<-- "src/course/respuestas/cap13/problemas/problema_13_25.py"
        ```

    === "Octave"

        ```matlab title="problema_13_25.m"
        --8<-- "src/course/respuestas/cap13/problemas/problema_13_25.m"
        ```

</div>

<div class="problema" id="p13-26" markdown>

[![Figura 13.95 del libro](img/cap13/fig-13-95.png){ align=right width="160" loading="lazy" }](img/cap13/fig-13-95.png)

**13.26** — Io = 1.517∠92.04° A; Io, punto abajo = 1.517∠−87.96° A

jωM = 0.601√(20·40) j = j17 Ω; nodal con las bobinas como ramas; Io = V10/10. *Nota: Con los dos puntos arriba, Io sale por el punto del secundario. Al pasar el punto del secundario abajo, la tensión inducida cambia de signo y Io también (mismo módulo, 180° de diferencia): la impedancia reflejada no cambia.*

??? note "Desarrollo del problema 13.26"

    --8<-- "src/course/respuestas/cap13/desarrollo/problema_13_26.md"

??? example "Código del problema 13.26"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap13/problemas/problema_13_26.cir"
        ```

    === "Python"

        ```python title="problema_13_26.py"
        --8<-- "src/course/respuestas/cap13/problemas/problema_13_26.py"
        ```

    === "Octave"

        ```matlab title="problema_13_26.m"
        --8<-- "src/course/respuestas/cap13/problemas/problema_13_26.m"
        ```

</div>

<div class="problema" id="p13-27" markdown>

[![Figura 13.96 del libro](img/cap13/fig-13-96.png){ align=right width="160" loading="lazy" }](img/cap13/fig-13-96.png)

**13.27** — P 50 Ω = 11.61 W

A ω = 20: j20, j40, jωM = j10 Ω; nodal con las bobinas como ramas; P = ½|V|²/50 (pico). *Nota: Las dos bobinas van del borne con punto (arriba) a la línea común de abajo: las corrientes que bajan por ellas entran por los puntos y la mutua suma.*

??? note "Desarrollo del problema 13.27"

    --8<-- "src/course/respuestas/cap13/desarrollo/problema_13_27.md"

??? example "Código del problema 13.27"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap13/problemas/problema_13_27.cir"
        ```

    === "Python"

        ```python title="problema_13_27.py"
        --8<-- "src/course/respuestas/cap13/problemas/problema_13_27.py"
        ```

    === "Octave"

        ```matlab title="problema_13_27.m"
        --8<-- "src/course/respuestas/cap13/problemas/problema_13_27.m"
        ```

</div>

<div class="problema" id="p13-28" markdown>

[![Figura 13.97 del libro](img/cap13/fig-13-97.png){ align=right width="160" loading="lazy" }](img/cap13/fig-13-97.png)

**13.28** — X = 9.6 Ω

P20 = |jωM·I1/(20 + j15)|²·20 crece con |I1|: se anula la reactancia de Zent = 8 + j12 − jX + 100/(20 + j15) = 11.2 + j(9.6 − X). *Nota: La carga de 20 Ω es fija; sólo X se ajusta, y el máximo no depende de Vs ni de los puntos.*

??? note "Desarrollo del problema 13.28"

    --8<-- "src/course/respuestas/cap13/desarrollo/problema_13_28.md"

??? example "Código del problema 13.28"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap13/problemas/problema_13_28.cir"
        ```

    === "Python"

        ```python title="problema_13_28.py"
        --8<-- "src/course/respuestas/cap13/problemas/problema_13_28.py"
        ```

    === "Octave"

        ```matlab title="problema_13_28.m"
        --8<-- "src/course/respuestas/cap13/problemas/problema_13_28.m"
        ```

</div>

## Sección 13.4

<div class="problema" id="p13-29" markdown>

[![Figura 13.98 del libro](img/cap13/fig-13-98.png){ align=right width="160" loading="lazy" }](img/cap13/fig-13-98.png)

**13.29** — k = 0.8742, 0.9845; w(1.5 s) = 0.1736, 0.1317 J

½|I1|²·10 = 320 W da |I1| = 8 A y |Zent| = 165/8; Zent = 10 + j30 + ω²M²/(20 + j50) lleva a una cuadrática en ω²M² con dos raíces; w = ½L1i1² + ½L2i2² + Mi1i2 en t = 1.5 s (pico). *Nota: Hay dos valores de k que cumplen (los dos menores que 1); se da la energía de cada uno, en el mismo orden. Con los dos puntos arriba, i2 es la corriente que entra por el punto del secundario.*

??? note "Desarrollo del problema 13.29"

    --8<-- "src/course/respuestas/cap13/desarrollo/problema_13_29.md"

??? example "Código del problema 13.29"

    === "Python"

        ```python title="problema_13_29.py"
        --8<-- "src/course/respuestas/cap13/problemas/problema_13_29.py"
        ```

    === "Octave"

        ```matlab title="problema_13_29.m"
        --8<-- "src/course/respuestas/cap13/problemas/problema_13_29.m"
        ```

</div>

<div class="problema" id="p13-30" markdown>

[![Figura 13.99 del libro](img/cap13/fig-13-99.png){ align=right width="160" loading="lazy" }](img/cap13/fig-13-99.png)

**13.30** — Zent a) = 70.45∠66.51° Ω; Zent b) = 70.45∠66.51° Ω

a) Zent = j40 + 25 + j30 + ω²M²/(j20 + 8 − j6). b) T: j20 Ω y j10 Ω en serie y j10 Ω común: Zent = j40 + 25 + j20 + j10 ∥ (j10 + 8 − j6). *Nota: Los dos puntos están arriba, así que la T lleva +M en la rama común; los dos métodos coinciden.*

??? note "Desarrollo del problema 13.30"

    --8<-- "src/course/respuestas/cap13/desarrollo/problema_13_30.md"

??? example "Código del problema 13.30"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap13/problemas/problema_13_30.cir"
        ```

    === "Python"

        ```python title="problema_13_30.py"
        --8<-- "src/course/respuestas/cap13/problemas/problema_13_30.py"
        ```

    === "Octave"

        ```matlab title="problema_13_30.m"
        --8<-- "src/course/respuestas/cap13/problemas/problema_13_30.m"
        ```

</div>

<div class="problema" id="p13-31" markdown>

[![Figura 13.100 del libro](img/cap13/fig-13-100.png){ align=right width="160" loading="lazy" }](img/cap13/fig-13-100.png)

**13.31** — T: La, Lb, Lc = 10, 15, 5 H; Π: LA, LB, LC = 18.33, 27.5, 55 H

T: La = L1 − M, Lb = L2 − M, Lc = M. Π: LA = (L1L2 − M²)/(L2 − M), LB = (L1L2 − M²)/(L1 − M), LC = (L1L2 − M²)/M. *Nota: La es la rama serie del primario y Lb la del secundario; en la Π, LA y LB son las ramas en paralelo con cada puerto y LC la rama serie. Los puntos en el mismo extremo dan M positiva.*

??? note "Desarrollo del problema 13.31"

    --8<-- "src/course/respuestas/cap13/desarrollo/problema_13_31.md"

??? example "Código del problema 13.31"

    === "Python"

        ```python title="problema_13_31.py"
        --8<-- "src/course/respuestas/cap13/problemas/problema_13_31.py"
        ```

    === "Octave"

        ```matlab title="problema_13_31.m"
        --8<-- "src/course/respuestas/cap13/problemas/problema_13_31.m"
        ```

</div>

<div class="problema" id="p13-32" markdown>

[![Figura 13.101 del libro](img/cap13/fig-13-101.png){ align=right width="160" loading="lazy" }](img/cap13/fig-13-101.png)

**13.32** — Zent = $\dfrac{\omega^2R(L_a^2 + L_aL_b - M_a^2) + j\omega^3(L_a^2L_b + L_aL_b^2 - L_aM_b^2 - L_bM_a^2)}{\omega^2(L_aL_b + L_b^2 - M_b^2) - j\omega R(L_a + L_b)}$ Ω

Se refleja dos veces: Z lazo medio = jωLa + jωLb + ω²Mb²/(R + jωLb) y Zent = jωLa + ω²Ma²/Z lazo medio; al simplificar se obtiene la expresión pedida. *Nota: Las pruebas comparan la fórmula con ngspice para valores de ejemplo. Los puntos no influyen: Ma y Mb aparecen al cuadrado.*

??? note "Desarrollo del problema 13.32"

    --8<-- "src/course/respuestas/cap13/desarrollo/problema_13_32.md"

??? example "Código del problema 13.32"

    === "Python"

        ```python title="problema_13_32.py"
        --8<-- "src/course/respuestas/cap13/problemas/problema_13_32.py"
        ```

    === "Octave"

        ```matlab title="problema_13_32.m"
        --8<-- "src/course/respuestas/cap13/problemas/problema_13_32.m"
        ```

</div>

<div class="problema" id="p13-33" markdown>

[![Figura 13.102 del libro](img/cap13/fig-13-102.png){ align=right width="160" loading="lazy" }](img/cap13/fig-13-102.png)

**13.33** — Zent = 14.64∠29.26° Ω

Zent = 10 + j12 + ω²M²/(20 + j40 − j5) = 10 + j12 + 225/(20 + j35). *Nota: El punto del secundario está abajo, pero la impedancia reflejada no depende de los puntos.*

??? note "Desarrollo del problema 13.33"

    --8<-- "src/course/respuestas/cap13/desarrollo/problema_13_33.md"

??? example "Código del problema 13.33"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap13/problemas/problema_13_33.cir"
        ```

    === "Python"

        ```python title="problema_13_33.py"
        --8<-- "src/course/respuestas/cap13/problemas/problema_13_33.py"
        ```

    === "Octave"

        ```matlab title="problema_13_33.m"
        --8<-- "src/course/respuestas/cap13/problemas/problema_13_33.m"
        ```

</div>

<div class="problema" id="p13-34" markdown>

[![Figura 13.103 del libro](img/cap13/fig-13-103.png){ align=right width="160" loading="lazy" }](img/cap13/fig-13-103.png)

**13.34** — Z = 9.22∠79.91° Ω

Mallas: (1 + j12 − j2)I1 − (−j2 + j6)I2 = V y −(−j2 + j6)I1 + (j10 − j2 + 8 + j4)I2 = 0; Z = V/I1. *Nota: Los dos puntos están arriba: la malla 1 baja por j12 (entra por el punto) y la malla 2 sube por j10 (sale por el punto), así que la mutua aparece con −j6 junto al −(−j2) de la rama común.*

??? note "Desarrollo del problema 13.34"

    --8<-- "src/course/respuestas/cap13/desarrollo/problema_13_34.md"

??? example "Código del problema 13.34"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap13/problemas/problema_13_34.cir"
        ```

    === "Python"

        ```python title="problema_13_34.py"
        --8<-- "src/course/respuestas/cap13/problemas/problema_13_34.py"
        ```

    === "Octave"

        ```matlab title="problema_13_34.m"
        --8<-- "src/course/respuestas/cap13/problemas/problema_13_34.m"
        ```

</div>

<div class="problema" id="p13-35" markdown>

[![Figura 13.104 del libro](img/cap13/fig-13-104.png){ align=right width="160" loading="lazy" }](img/cap13/fig-13-104.png)

**13.35** — I1 = 1.475∠−21.41° A; I2 = 0.0775∠−134.85° A; I3 = 0.07697∠−110.41° A

Tres mallas horarias acopladas sólo por las mutuas: (10 + j4)I1 + j2I2 = 16, j2I1 + (30 + j26)I2 − j12I3 = 0, −j12I2 + (5 + j11)I3 = 0. *Nota: I1 baja por j4 y entra por su punto; I2 sube por j6 y entra por su punto (abajo): +j2. I2 baja por j20 y entra por su punto; I3 sube por j15 y sale por su punto (arriba): −j12.*

??? note "Desarrollo del problema 13.35"

    --8<-- "src/course/respuestas/cap13/desarrollo/problema_13_35.md"

??? example "Código del problema 13.35"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap13/problemas/problema_13_35.cir"
        ```

    === "Python"

        ```python title="problema_13_35.py"
        --8<-- "src/course/respuestas/cap13/problemas/problema_13_35.py"
        ```

    === "Octave"

        ```matlab title="problema_13_35.m"
        --8<-- "src/course/respuestas/cap13/problemas/problema_13_35.m"
        ```

</div>

## Sección 13.5

<div class="problema" id="p13-36" markdown>

[![Figura 13.32 del libro](img/cap13/fig-13-32.png){ align=right width="160" loading="lazy" }](img/cap13/fig-13-32.png) [![Figura 13.105 del libro](img/cap13/fig-13-105.png){ align=right width="160" loading="lazy" }](img/cap13/fig-13-105.png)

**13.36** — a) = V2 = −nV1, I2 = I1/n; b) = V2 = −nV1, I2 = −I1/n; c) = V2 = nV1, I2 = I1/n; d) = V2 = nV1, I2 = −I1/n

Regla 1: si V1 y V2 tienen el + en el punto (o los dos en el borne sin punto), V2 = nV1; si no, −n. Regla 2: si I1 e I2 entran las dos por los puntos (o salen las dos), I2 = −I1/n; si no, +I1/n. *Nota: a) puntos arriba y abajo, I2 entra arriba (sale por el punto); b) puntos abajo y arriba, I2 sale arriba (sale por el punto, igual que I1); c) los dos puntos abajo, I2 sale arriba (entra por el punto); d) los dos abajo, I2 entra arriba (sale por el punto, igual que I1).*

??? note "Desarrollo del problema 13.36"

    --8<-- "src/course/respuestas/cap13/desarrollo/problema_13_36.md"

??? example "Código del problema 13.36"

    === "Python"

        ```python title="problema_13_36.py"
        --8<-- "src/course/respuestas/cap13/problemas/problema_13_36.py"
        ```

    === "Octave"

        ```matlab title="problema_13_36.m"
        --8<-- "src/course/respuestas/cap13/problemas/problema_13_36.m"
        ```

</div>

<div class="problema" id="p13-37" markdown>

[![Esquema del problema 13.37](img/cap13/esquema-problema-13-37.png){ align=right width="160" loading="lazy" }](img/cap13/esquema-problema-13-37.png)

**13.37** — n = 5; I1 = 104.2 A; I2 = 20.83 A

n = V2/V1; con carga resistiva y sin pérdidas, I1 = P/V1 e I2 = P/V2 (rms).

??? note "Desarrollo del problema 13.37"

    --8<-- "src/course/respuestas/cap13/desarrollo/problema_13_37.md"

??? example "Código del problema 13.37"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap13/problemas/problema_13_37.cir"
        ```

    === "Python"

        ```python title="problema_13_37.py"
        --8<-- "src/course/respuestas/cap13/problemas/problema_13_37.py"
        ```

    === "Octave"

        ```matlab title="problema_13_37.m"
        --8<-- "src/course/respuestas/cap13/problemas/problema_13_37.m"
        ```

</div>

<div class="problema" id="p13-38" markdown>

[![Esquema del problema 13.38](img/cap13/esquema-problema-13-38.png){ align=right width="160" loading="lazy" }](img/cap13/esquema-problema-13-38.png)

**13.38** — ZL = 13.22∠−53.13° Ω; Zent = 1323∠−53.05° Ω

ZL = V2²/S∠−53.13° (carga nominal a 230 V); Zent = 2∠10° + ZL/n² con n = 0.1. *Nota: El enunciado no da el tamaño de la carga: se supone que toma los 4 kVA nominales a 230 V. Con otra potencia, ZL cambia en proporción inversa.*

??? note "Desarrollo del problema 13.38"

    --8<-- "src/course/respuestas/cap13/desarrollo/problema_13_38.md"

??? example "Código del problema 13.38"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap13/problemas/problema_13_38.cir"
        ```

    === "Python"

        ```python title="problema_13_38.py"
        --8<-- "src/course/respuestas/cap13/problemas/problema_13_38.py"
        ```

    === "Octave"

        ```matlab title="problema_13_38.m"
        --8<-- "src/course/respuestas/cap13/problemas/problema_13_38.m"
        ```

</div>

<div class="problema" id="p13-39" markdown>

[![Esquema del problema 13.39](img/cap13/esquema-problema-13-39.png){ align=right width="160" loading="lazy" }](img/cap13/esquema-problema-13-39.png)

**13.39** — I1 = 15.7∠20.31° A; I2 = 78.52∠20.31° A

La carga reflejada al primario es 0.8∠10°·25 = 20∠10° Ω; I1 = 1200/(60∠−30° + 20∠10°); I2 = I1/n. *Nota: Corrientes eficaces; I2 con la referencia que sale por el punto del secundario (I1 entra por el del primario).*

??? note "Desarrollo del problema 13.39"

    --8<-- "src/course/respuestas/cap13/desarrollo/problema_13_39.md"

??? example "Código del problema 13.39"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap13/problemas/problema_13_39.cir"
        ```

    === "Python"

        ```python title="problema_13_39.py"
        --8<-- "src/course/respuestas/cap13/problemas/problema_13_39.py"
        ```

    === "Octave"

        ```matlab title="problema_13_39.m"
        --8<-- "src/course/respuestas/cap13/problemas/problema_13_39.m"
        ```

</div>

<div class="problema" id="p13-40" markdown>

[![Esquema del problema 13.40](img/cap13/esquema-problema-13-40.png){ align=right width="160" loading="lazy" }](img/cap13/esquema-problema-13-40.png)

**13.40** — P = 0.03429 W

La carga reflejada es 200/n² = 8 Ω; I1 = 10/108 A de pico y P = ½|I1|²·8. *Nota: Se toma n = N2/N1 = 5 (elevador). Con n = 1/5 (reductor), la reflejada sería 5000 Ω y P = 9.612 mW.*

??? note "Desarrollo del problema 13.40"

    --8<-- "src/course/respuestas/cap13/desarrollo/problema_13_40.md"

??? example "Código del problema 13.40"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap13/problemas/problema_13_40.cir"
        ```

    === "Python"

        ```python title="problema_13_40.py"
        --8<-- "src/course/respuestas/cap13/problemas/problema_13_40.py"
        ```

    === "Octave"

        ```matlab title="problema_13_40.m"
        --8<-- "src/course/respuestas/cap13/problemas/problema_13_40.m"
        ```

</div>

<div class="problema" id="p13-41" markdown>

[![Figura 13.106 del libro](img/cap13/fig-13-106.png){ align=right width="160" loading="lazy" }](img/cap13/fig-13-106.png)

**13.41** — I1 = 0.5 A; I2 = −1.5 A

n = 1/3; reflejada 2/n² = 18 Ω; I1 = 14/28; |I2| = |I1|/n. *Nota: I1 entra por el punto del primario; I2 sale por el borne superior del secundario, que no tiene punto (está abajo), es decir, entra por el punto: I2 = −I1/n.*

??? note "Desarrollo del problema 13.41"

    --8<-- "src/course/respuestas/cap13/desarrollo/problema_13_41.md"

??? example "Código del problema 13.41"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap13/problemas/problema_13_41.cir"
        ```

    === "Python"

        ```python title="problema_13_41.py"
        --8<-- "src/course/respuestas/cap13/problemas/problema_13_41.py"
        ```

    === "Octave"

        ```matlab title="problema_13_41.m"
        --8<-- "src/course/respuestas/cap13/problemas/problema_13_41.m"
        ```

</div>

<div class="problema" id="p13-42" markdown>

[![Figura 13.107 del libro](img/cap13/fig-13-107.png){ align=right width="160" loading="lazy" }](img/cap13/fig-13-107.png)

**13.42** — P 2 Ω = 1.247 W

Reflejada (2 + j20)/4 = 0.5 + j5 Ω; I1 = 80/(50.5 + j4); I2 = I1/2; P = |I2|²·2 (rms).

??? note "Desarrollo del problema 13.42"

    --8<-- "src/course/respuestas/cap13/desarrollo/problema_13_42.md"

??? example "Código del problema 13.42"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap13/problemas/problema_13_42.cir"
        ```

    === "Python"

        ```python title="problema_13_42.py"
        --8<-- "src/course/respuestas/cap13/problemas/problema_13_42.py"
        ```

    === "Octave"

        ```matlab title="problema_13_42.m"
        --8<-- "src/course/respuestas/cap13/problemas/problema_13_42.m"
        ```

</div>

<div class="problema" id="p13-43" markdown>

[![Figura 13.108 del libro](img/cap13/fig-13-108.png){ align=right width="160" loading="lazy" }](img/cap13/fig-13-108.png)

**13.43** — V1 = 4.186 V; V2 = 16.74 V

V2 = 4V1 e I1 = 4I2 (puntos arriba); nodal en los dos lados: 2 = V1/10 + I1 y 1 = V2/12 − I2. *Nota: V1 y V2 tienen el + en los puntos: V2 = +nV1.*

??? note "Desarrollo del problema 13.43"

    --8<-- "src/course/respuestas/cap13/desarrollo/problema_13_43.md"

??? example "Código del problema 13.43"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap13/problemas/problema_13_43.cir"
        ```

    === "Python"

        ```python title="problema_13_43.py"
        --8<-- "src/course/respuestas/cap13/problemas/problema_13_43.py"
        ```

    === "Octave"

        ```matlab title="problema_13_43.m"
        --8<-- "src/course/respuestas/cap13/problemas/problema_13_43.m"
        ```

</div>

<div class="problema" id="p13-44" markdown>

[![Figura 13.109 del libro](img/cap13/fig-13-109.png){ align=right width="160" loading="lazy" }](img/cap13/fig-13-109.png)

**13.44** — i1(t) = $V_o/R + V_m\cos(\omega t)/(nR)$ A; i2(t) = $V_m\cos(\omega t)/(n^2R)$ A

Superposición: la cd no se transmite (el primario es un cortocircuito para ella) y da Vo/R sólo en el primario; en ca, v1 = −v2/n = −(Vm/n)cos ωt, i1 = (Vm/(nR))cos ωt e i2 = i1/n. *Nota: El punto del primario está arriba y el del secundario abajo, y la fuente tiene el + arriba: v1 = −v2/n. i1 entra por el punto del primario e i2 entra por el borne sin punto del secundario, así que i2 = +i1/n. El modelo ideal con fuentes controladas transmitiría también la cd (i2 tendría Vo/(nR)), lo que no ocurre en un transformador real.*

??? note "Desarrollo del problema 13.44"

    --8<-- "src/course/respuestas/cap13/desarrollo/problema_13_44.md"

??? example "Código del problema 13.44"

    === "Python"

        ```python title="problema_13_44.py"
        --8<-- "src/course/respuestas/cap13/problemas/problema_13_44.py"
        ```

    === "Octave"

        ```matlab title="problema_13_44.m"
        --8<-- "src/course/respuestas/cap13/problemas/problema_13_44.m"
        ```

</div>

<div class="problema" id="p13-45" markdown>

[![Figura 13.110 del libro](img/cap13/fig-13-110.png){ align=right width="160" loading="lazy" }](img/cap13/fig-13-110.png)

**13.45** — P 8 Ω = 0.0367 W

A ω = 30, 1/120 F es −j4 Ω; reflejada (8 − j4)·9 = 72 − j36 Ω; I1 = 4/(120 − j36) de pico; P = ½|I1|²·72. *Nota: La potencia no depende de los puntos.*

??? note "Desarrollo del problema 13.45"

    --8<-- "src/course/respuestas/cap13/desarrollo/problema_13_45.md"

??? example "Código del problema 13.45"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap13/problemas/problema_13_45.cir"
        ```

    === "Python"

        ```python title="problema_13_45.py"
        --8<-- "src/course/respuestas/cap13/problemas/problema_13_45.py"
        ```

    === "Octave"

        ```matlab title="problema_13_45.m"
        --8<-- "src/course/respuestas/cap13/problemas/problema_13_45.m"
        ```

</div>

<div class="problema" id="p13-46" markdown>

[![Figura 13.111 del libro](img/cap13/fig-13-111.png){ align=right width="160" loading="lazy" }](img/cap13/fig-13-111.png)

**13.46** — a) I1 = 1.072∠5.87° A; a) I2 = 0.5361∠−174.13° A; b) I1 = 0.6247∠24.97° A; b) I2 = 0.3123∠24.97° A

Reflejando el secundario al primario: (12 − j8)/4 y la fuente 10∠30°/n con el signo de los puntos; I1 = (16∠60° ∓ 5∠30°)/(13 + j14) e I2 = ∓I1/2. *Nota: a) El punto del primario está abajo y el del secundario arriba: V2 = −2V1 e I2 (sale por el punto del secundario) vale −I1/2. b) Se pasa el punto del primario arriba: cambian de signo la fuente reflejada y la relación de corrientes.*

??? note "Desarrollo del problema 13.46"

    --8<-- "src/course/respuestas/cap13/desarrollo/problema_13_46.md"

??? example "Código del problema 13.46"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap13/problemas/problema_13_46.cir"
        ```

    === "Python"

        ```python title="problema_13_46.py"
        --8<-- "src/course/respuestas/cap13/problemas/problema_13_46.py"
        ```

    === "Octave"

        ```matlab title="problema_13_46.m"
        --8<-- "src/course/respuestas/cap13/problemas/problema_13_46.m"
        ```

</div>

<div class="problema" id="p13-47" markdown>

[![Figura 13.112 del libro](img/cap13/fig-13-112.png){ align=right width="160" loading="lazy" }](img/cap13/fig-13-112.png)

**13.47** — V = 2.656∠5.48° V; v(t) = $2.656\cos(3t + 5.481^\circ)$ V

A ω = 3, ⅓ F es −j1 Ω; nodal con V2 = 4V1 e I1 = 4I2 (fasores de pico); el capacitor une los dos lados y no se puede reflejar. *Nota: Los dos puntos están arriba y los dos devanados van a la línea común de abajo.*

??? note "Desarrollo del problema 13.47"

    --8<-- "src/course/respuestas/cap13/desarrollo/problema_13_47.md"

??? example "Código del problema 13.47"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap13/problemas/problema_13_47.cir"
        ```

    === "Python"

        ```python title="problema_13_47.py"
        --8<-- "src/course/respuestas/cap13/problemas/problema_13_47.py"
        ```

    === "Octave"

        ```matlab title="problema_13_47.m"
        --8<-- "src/course/respuestas/cap13/problemas/problema_13_47.m"
        ```

</div>

<div class="problema" id="p13-48" markdown>

[![Figura 13.113 del libro](img/cap13/fig-13-113.png){ align=right width="160" loading="lazy" }](img/cap13/fig-13-113.png)

**13.48** — Ix = 1.923∠157.38° A

Mallas con V2 = V1/2 e I1 = I2/2 (n = 1/2); la rama −j4 Ω lleva la suma de las dos corrientes que bajan por los devanados. *Nota: Los dos puntos están arriba; la corriente del primario entra por su punto y la del secundario sale por el suyo. Como los dos lados comparten la rama −j4 Ω, no se puede reflejar.*

??? note "Desarrollo del problema 13.48"

    --8<-- "src/course/respuestas/cap13/desarrollo/problema_13_48.md"

??? example "Código del problema 13.48"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap13/problemas/problema_13_48.cir"
        ```

    === "Python"

        ```python title="problema_13_48.py"
        --8<-- "src/course/respuestas/cap13/problemas/problema_13_48.py"
        ```

    === "Octave"

        ```matlab title="problema_13_48.m"
        --8<-- "src/course/respuestas/cap13/problemas/problema_13_48.m"
        ```

</div>

<div class="problema" id="p13-49" markdown>

[![Figura 13.114 del libro](img/cap13/fig-13-114.png){ align=right width="160" loading="lazy" }](img/cap13/fig-13-114.png)

**13.49** — Ix = 0.937∠51.34° A; ix(t) = $0.937\cos(2t + 51.34^\circ)$ A

A ω = 2, 1/20 F es −j10 Ω; nodal con V2 = −3V1 (el + del secundario arriba, sin punto); pico. *Nota: El punto del secundario está abajo, así que la tensión del borne de arriba es −3V1: el capacitor ve V1 − (−3V1) = 4V1.*

??? note "Desarrollo del problema 13.49"

    --8<-- "src/course/respuestas/cap13/desarrollo/problema_13_49.md"

??? example "Código del problema 13.49"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap13/problemas/problema_13_49.cir"
        ```

    === "Python"

        ```python title="problema_13_49.py"
        --8<-- "src/course/respuestas/cap13/problemas/problema_13_49.py"
        ```

    === "Octave"

        ```matlab title="problema_13_49.m"
        --8<-- "src/course/respuestas/cap13/problemas/problema_13_49.m"
        ```

</div>

<div class="problema" id="p13-50" markdown>

[![Figura 13.115 del libro](img/cap13/fig-13-115.png){ align=right width="160" loading="lazy" }](img/cap13/fig-13-115.png)

**13.50** — Zent = 13.97∠23.63° Ω

Se refleja dos veces: (6 − j10)·4² = 96 − j160; + 24; ÷ 5² → 4.8 − j6.4; Zent = 8 + j12 + ese valor. *Nota: Las impedancias reflejadas no dependen de los puntos.*

??? note "Desarrollo del problema 13.50"

    --8<-- "src/course/respuestas/cap13/desarrollo/problema_13_50.md"

??? example "Código del problema 13.50"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap13/problemas/problema_13_50.cir"
        ```

    === "Python"

        ```python title="problema_13_50.py"
        --8<-- "src/course/respuestas/cap13/problemas/problema_13_50.py"
        ```

    === "Octave"

        ```matlab title="problema_13_50.m"
        --8<-- "src/course/respuestas/cap13/problemas/problema_13_50.m"
        ```

</div>

<div class="problema" id="p13-51" markdown>

[![Figura 13.116 del libro](img/cap13/fig-13-116.png){ align=right width="160" loading="lazy" }](img/cap13/fig-13-116.png)

**13.51** — Zent = 8.139∠−10.62° Ω; I1 = 2.949∠10.62° A

Reflejada: (36 + j18)/9 = 4 + j2; + 8; ÷ 4 → 3 + j0.5; Zent = 5 − j2 + 3 + j0.5 = 8 − j1.5; I1 = 24/Zent. *Nota: Los puntos no cambian las impedancias reflejadas.*

??? note "Desarrollo del problema 13.51"

    --8<-- "src/course/respuestas/cap13/desarrollo/problema_13_51.md"

??? example "Código del problema 13.51"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap13/problemas/problema_13_51.cir"
        ```

    === "Python"

        ```python title="problema_13_51.py"
        --8<-- "src/course/respuestas/cap13/problemas/problema_13_51.py"
        ```

    === "Octave"

        ```matlab title="problema_13_51.m"
        --8<-- "src/course/respuestas/cap13/problemas/problema_13_51.m"
        ```

</div>

<div class="problema" id="p13-52" markdown>

[![Figura 13.117 del libro](img/cap13/fig-13-117.png){ align=right width="160" loading="lazy" }](img/cap13/fig-13-117.png)

**13.52** — n = 0.5; Pmáx = 90 W

10/n² = 40 da n = 0.5; Pmáx = V²/(4R) = 120²/160 (rms).

??? note "Desarrollo del problema 13.52"

    --8<-- "src/course/respuestas/cap13/desarrollo/problema_13_52.md"

??? example "Código del problema 13.52"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap13/problemas/problema_13_52.cir"
        ```

    === "Python"

        ```python title="problema_13_52.py"
        --8<-- "src/course/respuestas/cap13/problemas/problema_13_52.py"
        ```

    === "Octave"

        ```matlab title="problema_13_52.m"
        --8<-- "src/course/respuestas/cap13/problemas/problema_13_52.m"
        ```

</div>

<div class="problema" id="p13-53" markdown>

[![Figura 13.118 del libro](img/cap13/fig-13-118.png){ align=right width="160" loading="lazy" }](img/cap13/fig-13-118.png)

**13.53** — n = 5; Pmáx = 12.5 W; P con n = 10 = 8 W

Thévenin del primario: 20 V y 8 Ω; 200/n² = 8 da n = 5; con n = 10 la reflejada es 2 Ω, I = 2 A y P = 2²·2 (rms).

??? note "Desarrollo del problema 13.53"

    --8<-- "src/course/respuestas/cap13/desarrollo/problema_13_53.md"

??? example "Código del problema 13.53"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap13/problemas/problema_13_53.cir"
        ```

    === "Python"

        ```python title="problema_13_53.py"
        --8<-- "src/course/respuestas/cap13/problemas/problema_13_53.py"
        ```

    === "Octave"

        ```matlab title="problema_13_53.m"
        --8<-- "src/course/respuestas/cap13/problemas/problema_13_53.m"
        ```

</div>

<div class="problema" id="p13-54" markdown>

[![Figura 13.119 del libro](img/cap13/fig-13-119.png){ align=right width="160" loading="lazy" }](img/cap13/fig-13-119.png)

**13.54** — n = 0.25; I1 = 0.03906 A; I2 = 0.1562 A; V1 = 5 V; V2 = 1.25 V

8/n² = 128 da n = 1/4; I1 = 10/256; I2 = I1/n; V1 = 128·I1 = 5 V; V2 = nV1. *Nota: Los valores son del mismo tipo que VTh (eficaces si VTh lo es, como en el libro desde 11.4).*

??? note "Desarrollo del problema 13.54"

    --8<-- "src/course/respuestas/cap13/desarrollo/problema_13_54.md"

??? example "Código del problema 13.54"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap13/problemas/problema_13_54.cir"
        ```

    === "Python"

        ```python title="problema_13_54.py"
        --8<-- "src/course/respuestas/cap13/problemas/problema_13_54.py"
        ```

    === "Octave"

        ```matlab title="problema_13_54.m"
        --8<-- "src/course/respuestas/cap13/problemas/problema_13_54.m"
        ```

</div>

<div class="problema" id="p13-55" markdown>

[![Figura 13.120 del libro](img/cap13/fig-13-120.png){ align=right width="160" loading="lazy" }](img/cap13/fig-13-120.png)

**13.55** — Req = 1.667 Ω

60/3² = 6.667 Ω; + 20 Ω; ÷ 4² → Req.

??? note "Desarrollo del problema 13.55"

    --8<-- "src/course/respuestas/cap13/desarrollo/problema_13_55.md"

??? example "Código del problema 13.55"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap13/problemas/problema_13_55.cir"
        ```

    === "Python"

        ```python title="problema_13_55.py"
        --8<-- "src/course/respuestas/cap13/problemas/problema_13_55.py"
        ```

    === "Octave"

        ```matlab title="problema_13_55.m"
        --8<-- "src/course/respuestas/cap13/problemas/problema_13_55.m"
        ```

</div>

<div class="problema" id="p13-56" markdown>

[![Figura 13.121 del libro](img/cap13/fig-13-121.png){ align=right width="160" loading="lazy" }](img/cap13/fig-13-121.png)

**13.56** — P 10 Ω = 160 W

Mallas con V2 = 2V1 e I1 = 2I2; el 5 Ω lleva la diferencia de las corrientes de los devanados; P = |I|²·10 (rms). *Nota: Los dos puntos están arriba. El fasor de la fuente es eficaz (sin rótulo); con fasor de pico la potencia sería la mitad.*

??? note "Desarrollo del problema 13.56"

    --8<-- "src/course/respuestas/cap13/desarrollo/problema_13_56.md"

??? example "Código del problema 13.56"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap13/problemas/problema_13_56.cir"
        ```

    === "Python"

        ```python title="problema_13_56.py"
        --8<-- "src/course/respuestas/cap13/problemas/problema_13_56.py"
        ```

    === "Octave"

        ```matlab title="problema_13_56.m"
        --8<-- "src/course/respuestas/cap13/problemas/problema_13_56.m"
        ```

</div>

<div class="problema" id="p13-57" markdown>

[![Figura 13.122 del libro](img/cap13/fig-13-122.png){ align=right width="160" loading="lazy" }](img/cap13/fig-13-122.png)

**13.57** — I1 = 25.9∠69.95° A; I2 = 12.95∠69.95° A; V1 = 21.07∠147.43° V; V2 = 42.13∠147.43° V; Vo = 42.13∠147.43° V; S fuente = 1554∠20.05° VA

ZL = (12 − j6) ∥ j3; reflejada ZL/4; I1 = 60∠90°/(2 + ZL/4); I2 = I1/2; V2 = 2V1 = Vo; S = VsI1∗. *Nota: Los dos puntos están arriba, con los + de V1 y V2 en ellos e I2 saliendo por el punto del secundario: V2 = 2V1 e I2 = I1/2. Vo es la tensión de la bobina, igual a V2.*

??? note "Desarrollo del problema 13.57"

    --8<-- "src/course/respuestas/cap13/desarrollo/problema_13_57.md"

??? example "Código del problema 13.57"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap13/problemas/problema_13_57.cir"
        ```

    === "Python"

        ```python title="problema_13_57.py"
        --8<-- "src/course/respuestas/cap13/problemas/problema_13_57.py"
        ```

    === "Octave"

        ```matlab title="problema_13_57.m"
        --8<-- "src/course/respuestas/cap13/problemas/problema_13_57.m"
        ```

</div>

<div class="problema" id="p13-58" markdown>

[![Figura 13.123 del libro](img/cap13/fig-13-123.png){ align=right width="160" loading="lazy" }](img/cap13/fig-13-123.png)

**13.58** — P 20 Ω (primario) = 204 W; P 20 Ω (de arriba) = 20.15 W; P 100 Ω = 13.32 W

Nodal con V(q) = −5V(p) (el + del secundario arriba, sin punto) e I1 = −5·I(sec); P = ½|V|²/R. *Nota: El punto del secundario está abajo, sobre la línea común: la tensión de su borne superior es −5 veces la del primario.*

??? note "Desarrollo del problema 13.58"

    --8<-- "src/course/respuestas/cap13/desarrollo/problema_13_58.md"

??? example "Código del problema 13.58"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap13/problemas/problema_13_58.cir"
        ```

    === "Python"

        ```python title="problema_13_58.py"
        --8<-- "src/course/respuestas/cap13/problemas/problema_13_58.py"
        ```

    === "Octave"

        ```matlab title="problema_13_58.m"
        --8<-- "src/course/respuestas/cap13/problemas/problema_13_58.m"
        ```

</div>

<div class="problema" id="p13-59" markdown>

[![Figura 13.124 del libro](img/cap13/fig-13-124.png){ align=right width="160" loading="lazy" }](img/cap13/fig-13-124.png)

**13.59** — P 10 Ω = 24.69 W; P 12 Ω = 16.67 W; P 20 Ω = 3.086 W

Mallas con V2 = 4V1 e I1 = 4I2; el 12 Ω es común a los dos lados; P = ½|I|²R (pico).

??? note "Desarrollo del problema 13.59"

    --8<-- "src/course/respuestas/cap13/desarrollo/problema_13_59.md"

??? example "Código del problema 13.59"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap13/problemas/problema_13_59.cir"
        ```

    === "Python"

        ```python title="problema_13_59.py"
        --8<-- "src/course/respuestas/cap13/problemas/problema_13_59.py"
        ```

    === "Octave"

        ```matlab title="problema_13_59.m"
        --8<-- "src/course/respuestas/cap13/problemas/problema_13_59.m"
        ```

</div>

<div class="problema" id="p13-60" markdown>

[![Figura 13.125 del libro](img/cap13/fig-13-125.png){ align=right width="160" loading="lazy" }](img/cap13/fig-13-125.png)

**13.60** — I1 = 27.43 A; I2 = 6.857 A; I3 = 1.371 A; P 40 Ω = 75.23 W

40/2² = 10 Ω; + 5 = 15 Ω ∥ 10 Ω = 6 Ω; ÷ 4² = 0.375 Ω; I1 = 120/4.375; I2 = I1/4; la rama de 15 Ω lleva 10/25 de I2 e I3 es esa corriente dividida por 2; P = |I3|²·40 (rms). *Nota: Todos los puntos están arriba e I2, I3 salen por ellos: cada una es la anterior dividida por n.*

??? note "Desarrollo del problema 13.60"

    --8<-- "src/course/respuestas/cap13/desarrollo/problema_13_60.md"

??? example "Código del problema 13.60"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap13/problemas/problema_13_60.cir"
        ```

    === "Python"

        ```python title="problema_13_60.py"
        --8<-- "src/course/respuestas/cap13/problemas/problema_13_60.py"
        ```

    === "Octave"

        ```matlab title="problema_13_60.m"
        --8<-- "src/course/respuestas/cap13/problemas/problema_13_60.m"
        ```

</div>

<div class="problema" id="p13-61" markdown>

[![Figura 13.126 del libro](img/cap13/fig-13-126.png){ align=right width="160" loading="lazy" }](img/cap13/fig-13-126.png)

**13.61** — I1 = 6 A; I2 = 0.36 A; Vo = −60 V

160/(4/3)² = 90 Ω ∥ 60 = 36 Ω; + 14 = 50 Ω; ÷ 25 = 2 Ω; I1 = 24/4 = 6 A; luego V y I lado por lado con los signos de los puntos. *Nota: Primer transformador: punto del primario arriba y del secundario abajo, así que Vo (+ arriba) = −5V1. Segundo: punto del primario abajo y del secundario arriba, de modo que su V2 = −(4/3)·V60.*

??? note "Desarrollo del problema 13.61"

    --8<-- "src/course/respuestas/cap13/desarrollo/problema_13_61.md"

??? example "Código del problema 13.61"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap13/problemas/problema_13_61.cir"
        ```

    === "Python"

        ```python title="problema_13_61.py"
        --8<-- "src/course/respuestas/cap13/problemas/problema_13_61.py"
        ```

    === "Octave"

        ```matlab title="problema_13_61.m"
        --8<-- "src/course/respuestas/cap13/problemas/problema_13_61.m"
        ```

</div>

<div class="problema" id="p13-62" markdown>

[![Figura 13.127 del libro](img/cap13/fig-13-127.png){ align=right width="160" loading="lazy" }](img/cap13/fig-13-127.png)

**13.62** — S fuente = 206∠11.89° VA; P 18 Ω = 8.488 W

(18 + j45)/9 = 2 + j5; + 8 − j20 = 10 − j15; ÷ (5/2)² → 1.6 − j2.4; Zent = 7.6 + j1.6; S = |Vs|²/Zent∗ (rms); P18 = P de la parte real reflejada. *Nota: Fasor eficaz (sin rótulo). Los puntos no cambian las potencias.*

??? note "Desarrollo del problema 13.62"

    --8<-- "src/course/respuestas/cap13/desarrollo/problema_13_62.md"

??? example "Código del problema 13.62"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap13/problemas/problema_13_62.cir"
        ```

    === "Python"

        ```python title="problema_13_62.py"
        --8<-- "src/course/respuestas/cap13/problemas/problema_13_62.py"
        ```

    === "Octave"

        ```matlab title="problema_13_62.m"
        --8<-- "src/course/respuestas/cap13/problemas/problema_13_62.m"
        ```

</div>

<div class="problema" id="p13-63" markdown>

[![Figura 13.128 del libro](img/cap13/fig-13-128.png){ align=right width="160" loading="lazy" }](img/cap13/fig-13-128.png)

**13.63** — I1 = 3.795∠18.43° A; I2 = 1.897∠18.43° A; I3 = 0.6325∠−161.57° A

Reflejada: (9 + j18)/9 = 1 + j2; + 7 − j6 = 8 − j4; ÷ 4 = 2 − j1; I1 = 12/(3 − j1); I2 = I1/2; I3 = −I2/3 por el punto de abajo. *Nota: La figura rotula I1 también a la malla de la derecha: es I3 (errata). Mallas horarias: I1 entra por el punto del primero e I2 sale por el del secundario (I2 = I1/2); I2 entra por el punto del segundo primario e I3 sube por su secundario entrando por el punto de abajo (I3 = −I2/3).*

??? note "Desarrollo del problema 13.63"

    --8<-- "src/course/respuestas/cap13/desarrollo/problema_13_63.md"

??? example "Código del problema 13.63"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap13/problemas/problema_13_63.cir"
        ```

    === "Python"

        ```python title="problema_13_63.py"
        --8<-- "src/course/respuestas/cap13/problemas/problema_13_63.py"
        ```

    === "Octave"

        ```matlab title="problema_13_63.m"
        --8<-- "src/course/respuestas/cap13/problemas/problema_13_63.m"
        ```

</div>

<div class="problema" id="p13-64" markdown>

[![Figura 13.129 del libro](img/cap13/fig-13-129.png){ align=right width="160" loading="lazy" }](img/cap13/fig-13-129.png)

**13.64** — n = 1.936; Pmáx = 0.0045 W

30 kΩ/n² = 8 kΩ; Pmáx = V²/(4R) con 12 V eficaces.

??? note "Desarrollo del problema 13.64"

    --8<-- "src/course/respuestas/cap13/desarrollo/problema_13_64.md"

??? example "Código del problema 13.64"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap13/problemas/problema_13_64.cir"
        ```

    === "Python"

        ```python title="problema_13_64.py"
        --8<-- "src/course/respuestas/cap13/problemas/problema_13_64.py"
        ```

    === "Octave"

        ```matlab title="problema_13_64.m"
        --8<-- "src/course/respuestas/cap13/problemas/problema_13_64.m"
        ```

</div>

<div class="problema" id="p13-65" markdown>

[![Figura 13.130 del libro](img/cap13/fig-13-130.png){ align=right width="160" loading="lazy" }](img/cap13/fig-13-130.png)

**13.65** — P 20 Ω = 11.05 W

Nodal con las relaciones de los dos ideales como ecuaciones; el 40 Ω une los dos extremos y no se puede reflejar. *Nota: Todos los devanados van a la línea común. El secundario del primero tiene el punto abajo: la tensión de su borne superior es −2 veces la del primario.*

??? note "Desarrollo del problema 13.65"

    --8<-- "src/course/respuestas/cap13/desarrollo/problema_13_65.md"

??? example "Código del problema 13.65"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap13/problemas/problema_13_65.cir"
        ```

    === "Python"

        ```python title="problema_13_65.py"
        --8<-- "src/course/respuestas/cap13/problemas/problema_13_65.py"
        ```

    === "Octave"

        ```matlab title="problema_13_65.m"
        --8<-- "src/course/respuestas/cap13/problemas/problema_13_65.m"
        ```

</div>

## Sección 13.6

<div class="problema" id="p13-66" markdown>

[![Esquema del problema 13.66](img/cap13/esquema-problema-13-66.png){ align=right width="160" loading="lazy" }](img/cap13/esquema-problema-13-66.png)

**13.66** — V2 = 1680 V; I2 = 14 A; I1 = 56 A

V2 = 4·420 V; I2 = V2/120; sin pérdidas V1I1 = V2I2, así que I1 = 4I2. *Nota: Se lee 1:4 como la relación de tensiones V1:V2 del autotransformador (elevador).*

??? note "Desarrollo del problema 13.66"

    --8<-- "src/course/respuestas/cap13/desarrollo/problema_13_66.md"

??? example "Código del problema 13.66"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap13/problemas/problema_13_66.cir"
        ```

    === "Python"

        ```python title="problema_13_66.py"
        --8<-- "src/course/respuestas/cap13/problemas/problema_13_66.py"
        ```

    === "Octave"

        ```matlab title="problema_13_66.m"
        --8<-- "src/course/respuestas/cap13/problemas/problema_13_66.m"
        ```

</div>

<div class="problema" id="p13-67" markdown>

[![Esquema del problema 13.67](img/cap13/esquema-problema-13-67.png){ align=right width="160" loading="lazy" }](img/cap13/esquema-problema-13-67.png)

**13.67** — V2 = 160 V; I2 = 31.25 A; I1 = 12.5 A

V2 = 0.4·400 V (la toma abarca el 40 % de las vueltas); I2 = S/V2; I1 = S/V1.

??? note "Desarrollo del problema 13.67"

    --8<-- "src/course/respuestas/cap13/desarrollo/problema_13_67.md"

??? example "Código del problema 13.67"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap13/problemas/problema_13_67.cir"
        ```

    === "Python"

        ```python title="problema_13_67.py"
        --8<-- "src/course/respuestas/cap13/problemas/problema_13_67.py"
        ```

    === "Octave"

        ```matlab title="problema_13_67.m"
        --8<-- "src/course/respuestas/cap13/problemas/problema_13_67.m"
        ```

</div>

<div class="problema" id="p13-68" markdown>

[![Figura 13.131 del libro](img/cap13/fig-13-131.png){ align=right width="160" loading="lazy" }](img/cap13/fig-13-131.png)

**13.68** — I1 = 5.095∠74.16° A; I2 = 1.456∠74.16° A; Io = 3.639∠−105.84° A; P carga = 21.19 W

Elevador: V2 = (280/80)V1 = 3.5V1; ZL/3.5² reflejada; I1 = 20∠30°/(2 − j6 + ZL/12.25); I2 = I1/3.5; Io = I2 − I1 (LCK en el devanado); P = |I2|²·10. *Nota: Los puntos están en el extremo superior de cada parte, de modo que las tensiones de las dos partes se suman. Se modela con un ideal cuyo primario es la parte común (toma–línea) y cuyo secundario es la parte serie, n = 200/80.*

??? note "Desarrollo del problema 13.68"

    --8<-- "src/course/respuestas/cap13/desarrollo/problema_13_68.md"

??? example "Código del problema 13.68"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap13/problemas/problema_13_68.cir"
        ```

    === "Python"

        ```python title="problema_13_68.py"
        --8<-- "src/course/respuestas/cap13/problemas/problema_13_68.py"
        ```

    === "Octave"

        ```matlab title="problema_13_68.m"
        --8<-- "src/course/respuestas/cap13/problemas/problema_13_68.m"
        ```

</div>

<div class="problema" id="p13-69" markdown>

[![Figura 13.132 del libro](img/cap13/fig-13-132.png){ align=right width="160" loading="lazy" }](img/cap13/fig-13-132.png)

**13.69** — ZL = 583.1∠−59.04° Ω; Pmáx = 48 W

Elevador con V2 = (1 + N1/N2)V1 = 2V1; la carga se ve como ZL/4 desde la fuente; ZL/4 = (75 + j125)∗; Pmáx = 120²/(4·75).

??? note "Desarrollo del problema 13.69"

    --8<-- "src/course/respuestas/cap13/desarrollo/problema_13_69.md"

??? example "Código del problema 13.69"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap13/problemas/problema_13_69.cir"
        ```

    === "Python"

        ```python title="problema_13_69.py"
        --8<-- "src/course/respuestas/cap13/problemas/problema_13_69.py"
        ```

    === "Octave"

        ```matlab title="problema_13_69.m"
        --8<-- "src/course/respuestas/cap13/problemas/problema_13_69.m"
        ```

</div>

<div class="problema" id="p13-70" markdown>

[![Figura 13.133 del libro](img/cap13/fig-13-133.png){ align=right width="160" loading="lazy" }](img/cap13/fig-13-133.png)

**13.70** — P carga = 3.985 W

Reductor: V2 = (200/1200)V1; la carga se ve como (20 − j40)·36; I1 = 120/(30 + j12 + 720 − j1440); I2 = 6I1; P = |I2|²·20. *Nota: Los dos puntos (extremo superior de cada parte) indican que las tensiones de las partes se suman.*

??? note "Desarrollo del problema 13.70"

    --8<-- "src/course/respuestas/cap13/desarrollo/problema_13_70.md"

??? example "Código del problema 13.70"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap13/problemas/problema_13_70.cir"
        ```

    === "Python"

        ```python title="problema_13_70.py"
        --8<-- "src/course/respuestas/cap13/problemas/problema_13_70.py"
        ```

    === "Octave"

        ```matlab title="problema_13_70.m"
        --8<-- "src/course/respuestas/cap13/problemas/problema_13_70.m"
        ```

</div>

<div class="problema" id="p13-71" markdown>

[![Figura 13.134 del libro](img/cap13/fig-13-134.png){ align=right width="160" loading="lazy" }](img/cap13/fig-13-134.png)

**13.71** — Zent = $(1 + N_1/N_2)^2 Z_L$

V1/V2 = (N1 + N2)/N2 y I1/I2 = N2/(N1 + N2); Zent = V1/I1 = [(N1 + N2)/N2]²·V2/I2. *Nota: Las pruebas comparan la fórmula con ngspice (un ideal entre la parte común y la parte serie).*

??? note "Desarrollo del problema 13.71"

    --8<-- "src/course/respuestas/cap13/desarrollo/problema_13_71.md"

??? example "Código del problema 13.71"

    === "Python"

        ```python title="problema_13_71.py"
        --8<-- "src/course/respuestas/cap13/problemas/problema_13_71.py"
        ```

    === "Octave"

        ```matlab title="problema_13_71.m"
        --8<-- "src/course/respuestas/cap13/problemas/problema_13_71.m"
        ```

</div>

## Sección 13.7

<div class="problema" id="p13-72" markdown>

[![Esquema del problema 13.72](img/cap13/esquema-problema-13-72.png){ align=right width="160" loading="lazy" }](img/cap13/esquema-problema-13-72.png)

**13.72** — n = 0.5774; I devanado primario = 1604 A; I devanado secundario = 2778 A; I línea entrada = 2778 A; I línea salida = 2778 A; V línea salida = $1.247\times 10^{4}$ V

Cada unidad lleva 20 MVA: I = 20 MVA/V del devanado; delta: IL = √3·Ifase; estrella: IL = Ifase; comprobación: S = √3·VL·IL en los dos lados (rms).

??? note "Desarrollo del problema 13.72"

    --8<-- "src/course/respuestas/cap13/desarrollo/problema_13_72.md"

??? example "Código del problema 13.72"

    === "Python"

        ```python title="problema_13_72.py"
        --8<-- "src/course/respuestas/cap13/problemas/problema_13_72.py"
        ```

    === "Octave"

        ```matlab title="problema_13_72.m"
        --8<-- "src/course/respuestas/cap13/problemas/problema_13_72.m"
        ```

</div>

<div class="problema" id="p13-73" markdown>

[![Figura 13.135 del libro](img/cap13/fig-13-135.png){ align=right width="160" loading="lazy" }](img/cap13/fig-13-135.png)

**13.73** — conexión = Δ-Y; I2 = 15∠−83.13° A; Ic = 25.98∠−173.13° A; P carga = $1.62\times 10^{4}$ W

Cada secundario da (VLp)/3: Van = (450√3∠30°)/3 = 259.8∠30° V; Ia = Van/(8 − j6); las líneas del primario llevan la diferencia de dos corrientes de devanado; P = 3|Ia|²·8 (rms). *Nota: La figura no tiene puntos: se toma la polaridad que da un sistema equilibrado (el devanado conectado a las líneas 3 y 1 da la fase c con V3 − V1). Los 450 V se leen como tensiones de fase eficaces de la fuente; el neutro de la estrella no está unido al de la carga, lo que no influye con carga equilibrada.*

??? note "Desarrollo del problema 13.73"

    --8<-- "src/course/respuestas/cap13/desarrollo/problema_13_73.md"

??? example "Código del problema 13.73"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap13/problemas/problema_13_73.cir"
        ```

    === "Python"

        ```python title="problema_13_73.py"
        --8<-- "src/course/respuestas/cap13/problemas/problema_13_73.py"
        ```

    === "Octave"

        ```matlab title="problema_13_73.m"
        --8<-- "src/course/respuestas/cap13/problemas/problema_13_73.m"
        ```

</div>

<div class="problema" id="p13-74" markdown>

[![Figura 13.136 del libro](img/cap13/fig-13-136.png){ align=right width="160" loading="lazy" }](img/cap13/fig-13-136.png)

**13.74** — conexión = Δ-Δ; ILS = 144.3 A; IPS = 83.33 A; ILP = 36.08 A; IPP = 20.83 A; S por fase = 50 kVA

S = 120/0.8 = 150 kVA; VLs = 2400/4 = 600 V; IL = S/(√3·VL) en cada lado; en delta, Ifase = IL/√3; cada unidad lleva S/3.

??? note "Desarrollo del problema 13.74"

    --8<-- "src/course/respuestas/cap13/desarrollo/problema_13_74.md"

??? example "Código del problema 13.74"

    === "Python"

        ```python title="problema_13_74.py"
        --8<-- "src/course/respuestas/cap13/problemas/problema_13_74.py"
        ```

    === "Octave"

        ```matlab title="problema_13_74.m"
        --8<-- "src/course/respuestas/cap13/problemas/problema_13_74.m"
        ```

</div>

<div class="problema" id="p13-75" markdown>

[![Figura 13.137 del libro](img/cap13/fig-13-137.png){ align=right width="160" loading="lazy" }](img/cap13/fig-13-137.png)

**13.75** — n = 0.1155; ILp = 15.4 A; ILs = 76.98 A

Cada devanado primario (delta) tiene 4500 V y cada secundario (estrella) 900/√3 V: n = 900/(√3·4500); IL = S/(√3·VL) en cada lado (rms). *Nota: El texto dice 120 kVA y la figura 42 kVA (probable errata de uno de los dos); con 42 kVA, ILp = 5.389 A e ILs = 26.94 A.*

??? note "Desarrollo del problema 13.75"

    --8<-- "src/course/respuestas/cap13/desarrollo/problema_13_75.md"

??? example "Código del problema 13.75"

    === "Python"

        ```python title="problema_13_75.py"
        --8<-- "src/course/respuestas/cap13/problemas/problema_13_75.py"
        ```

    === "Octave"

        ```matlab title="problema_13_75.m"
        --8<-- "src/course/respuestas/cap13/problemas/problema_13_75.m"
        ```

</div>

<div class="problema" id="p13-76" markdown>

[![Figura 13.138 del libro](img/cap13/fig-13-138.png){ align=right width="160" loading="lazy" }](img/cap13/fig-13-138.png)

**13.76** — IL carga = 144.3 A; VL secundario = 239.1 V; IL primario = 13.07 A

IL = S/(√3·240); equivalente por fase en estrella: Vs = 240/√3 + IL∠31.79°·(0.05 + j0.1); VLs = √3|Vs|; el ideal conserva S: ILp = |3VsIL∗|/(√3·2640). *Nota: Los 240 V se toman en la carga. La fase de la corriente se refiere a la tensión de fase de la carga; el desfase de 30° de la conexión Y-Δ no cambia los módulos.*

??? note "Desarrollo del problema 13.76"

    --8<-- "src/course/respuestas/cap13/desarrollo/problema_13_76.md"

??? example "Código del problema 13.76"

    === "Python"

        ```python title="problema_13_76.py"
        --8<-- "src/course/respuestas/cap13/problemas/problema_13_76.py"
        ```

    === "Octave"

        ```matlab title="problema_13_76.m"
        --8<-- "src/course/respuestas/cap13/problemas/problema_13_76.m"
        ```

</div>

<div class="problema" id="p13-77" markdown>

[![Figura 13.139 del libro](img/cap13/fig-13-139.png){ align=right width="160" loading="lazy" }](img/cap13/fig-13-139.png)

**13.77** — n = 0.01575; I línea = 0.01312 A; con 13.2 kV en el primario: n = 0.009091; con 13.2 kV en el primario: I línea = 0.007576 A

El primario ve la tensión de fase 13.2 kV/√3 = 7621 V; n = 120/7621 (1:63.5); I = (100/120)·n. *Nota: El enunciado admite dos lecturas. El texto da 13.2 kV como tensión de línea y conecta el primario entre un conductor y tierra, así que el primario ve la tensión de fase, 13.2 kV/√3: es la respuesta principal. La figura rotula 13.2 kV sobre el primario; los valores marcados «con 13.2 kV en el primario» siguen esa lectura, con n = 120/13 200 = 1/110.*

??? note "Desarrollo del problema 13.77"

    --8<-- "src/course/respuestas/cap13/desarrollo/problema_13_77.md"

??? example "Código del problema 13.77"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap13/problemas/problema_13_77.cir"
        ```

    === "Python"

        ```python title="problema_13_77.py"
        --8<-- "src/course/respuestas/cap13/problemas/problema_13_77.py"
        ```

    === "Octave"

        ```matlab title="problema_13_77.m"
        --8<-- "src/course/respuestas/cap13/problemas/problema_13_77.m"
        ```

</div>

## Sección 13.8

<div class="problema" id="p13-78" markdown>

[![Figura 13.140 del libro](img/cap13/fig-13-140.png){ align=right width="160" loading="lazy" }](img/cap13/fig-13-140.png)

**13.78** — I1 = 1.347∠−84.88° A; I2 = 0.6589∠−77.68° A

ngspice con L80 = 80 H, L60 = 60 H y K = 0.5 a ω = 1 (.ac de un punto); coincide con mallas. *Nota: La figura no da la mutua: se supone k = 0.5 (jωM = j34.64 Ω). I1 baja por j80 y entra por su punto; I2 sube por j60 y sale por el suyo: la mutua resta en las ecuaciones de malla.*

??? note "Desarrollo del problema 13.78"

    --8<-- "src/course/respuestas/cap13/desarrollo/problema_13_78.md"

??? example "Código del problema 13.78"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap13/problemas/problema_13_78.cir"
        ```

    === "Python"

        ```python title="problema_13_78.py"
        --8<-- "src/course/respuestas/cap13/problemas/problema_13_78.py"
        ```

    === "Octave"

        ```matlab title="problema_13_78.m"
        --8<-- "src/course/respuestas/cap13/problemas/problema_13_78.m"
        ```

</div>

<div class="problema" id="p13-79" markdown>

[![Figura 13.141 del libro](img/cap13/fig-13-141.png){ align=right width="160" loading="lazy" }](img/cap13/fig-13-141.png)

**13.79** — I1 = 1.306∠−68.00° A; I2 = 0.4069∠−77.85° A; I3 = 1.336∠125.09° A

ngspice a ω = 1 con L = X henrios y K = M/√(L1L2); la mutua j0 no lleva línea K. Igual al nodal con las bobinas como ramas. *Nota: Puntos: j100 a la izquierda, j50 a la izquierda (lado de la fuente de 60 V), j80 arriba (nodo central). I1 e I3 salen por el + de cada fuente; I2 recorre j100 de izquierda a derecha, entrando por su punto.*

??? note "Desarrollo del problema 13.79"

    --8<-- "src/course/respuestas/cap13/desarrollo/problema_13_79.md"

??? example "Código del problema 13.79"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap13/problemas/problema_13_79.cir"
        ```

    === "Python"

        ```python title="problema_13_79.py"
        --8<-- "src/course/respuestas/cap13/problemas/problema_13_79.py"
        ```

    === "Octave"

        ```matlab title="problema_13_79.m"
        --8<-- "src/course/respuestas/cap13/problemas/problema_13_79.m"
        ```

</div>

<div class="problema" id="p13-80" markdown>

[![Figura 13.91 del libro](img/cap13/fig-13-91.png){ align=right width="160" loading="lazy" }](img/cap13/fig-13-91.png)

**13.80** — Io = 1.304∠62.98° A

ngspice a ω = 1 con L = 40, 60 y 80 H y K = 20/√2400, 10/√3200 y 30/√4800 (.ac de un punto). *Nota: Las bobinas se escriben con el borne con punto primero, como en el problema 13.22.*

??? note "Desarrollo del problema 13.80"

    --8<-- "src/course/respuestas/cap13/desarrollo/problema_13_80.md"

??? example "Código del problema 13.80"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap13/problemas/problema_13_80.cir"
        ```

    === "Python"

        ```python title="problema_13_80.py"
        --8<-- "src/course/respuestas/cap13/problemas/problema_13_80.py"
        ```

    === "Octave"

        ```matlab title="problema_13_80.m"
        --8<-- "src/course/respuestas/cap13/problemas/problema_13_80.m"
        ```

</div>

<div class="problema" id="p13-81" markdown>

[![Figura 13.142 del libro](img/cap13/fig-13-142.png){ align=right width="160" loading="lazy" }](img/cap13/fig-13-142.png)

**13.81** — I1 = 0.02761∠−87.37° A; I2 = 0.007738∠101.02° A; I3 = 0.01379∠−73.03° A

ngspice .ac a 100 Hz con K = 2/√(8·4) entre 8 H y 4 H y K = 1/√(8·2) entre 8 H y 2 H. *Nota: Puntos: 8 H arriba; 4 H abajo y 2 H arriba, los dos en el nodo que los une. La figura no da mutua entre 4 H y 2 H: se toma nula. I2 recorre el 100 Ω hacia la derecha e I3 el conductor inferior hacia la izquierda (baja por el capacitor de 60 µF). Los dos lados no tienen conexión; se unen las referencias, lo que no cambia el resultado.*

??? note "Desarrollo del problema 13.81"

    --8<-- "src/course/respuestas/cap13/desarrollo/problema_13_81.md"

??? example "Código del problema 13.81"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap13/problemas/problema_13_81.cir"
        ```

    === "Python"

        ```python title="problema_13_81.py"
        --8<-- "src/course/respuestas/cap13/problemas/problema_13_81.py"
        ```

    === "Octave"

        ```matlab title="problema_13_81.m"
        --8<-- "src/course/respuestas/cap13/problemas/problema_13_81.m"
        ```

</div>

<div class="problema" id="p13-82" markdown>

[![Figura 13.143 del libro](img/cap13/fig-13-143.png){ align=right width="160" loading="lazy" }](img/cap13/fig-13-143.png)

**13.82** — V1 = 25.61∠54.45° V; V2 = 51.22∠54.45° V; Io = 0.4447∠−152.18° A

ngspice .ac con el subcircuito ideal (fuente E para V2 = 2V1 y fuente F para I1 = 2I2), a ω = 1. *Nota: Los dos puntos están arriba y los dos devanados van a la línea común. Io sube por el conductor de la derecha hacia el j8 Ω.*

??? note "Desarrollo del problema 13.82"

    --8<-- "src/course/respuestas/cap13/desarrollo/problema_13_82.md"

??? example "Código del problema 13.82"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap13/problemas/problema_13_82.cir"
        ```

    === "Python"

        ```python title="problema_13_82.py"
        --8<-- "src/course/respuestas/cap13/problemas/problema_13_82.py"
        ```

    === "Octave"

        ```matlab title="problema_13_82.m"
        --8<-- "src/course/respuestas/cap13/problemas/problema_13_82.m"
        ```

</div>

<div class="problema" id="p13-83" markdown>

[![Figura 13.144 del libro](img/cap13/fig-13-144.png){ align=right width="160" loading="lazy" }](img/cap13/fig-13-144.png)

**13.83** — Ix = 0.6141∠37.77° A; Vx = 7.132∠28.01° V; Vo = 2.725∠−145.41° V

ngspice .ac con dos subcircuitos ideales (E y F) y la fuente controlada E de ganancia 2. *Nota: Primer transformador: puntos arriba. Segundo (2:1, n = 1/2): los dos puntos abajo, así que sus bornes de arriba también se corresponden. La fuente 2Vx tiene el + del lado del 6 Ω.*

??? note "Desarrollo del problema 13.83"

    --8<-- "src/course/respuestas/cap13/desarrollo/problema_13_83.md"

??? example "Código del problema 13.83"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap13/problemas/problema_13_83.cir"
        ```

    === "Python"

        ```python title="problema_13_83.py"
        --8<-- "src/course/respuestas/cap13/problemas/problema_13_83.py"
        ```

    === "Octave"

        ```matlab title="problema_13_83.m"
        --8<-- "src/course/respuestas/cap13/problemas/problema_13_83.m"
        ```

</div>

<div class="problema" id="p13-84" markdown>

[![Figura 13.145 del libro](img/cap13/fig-13-145.png){ align=right width="160" loading="lazy" }](img/cap13/fig-13-145.png)

**13.84** — I1 = 4.286∠−49.50° A; I2 = 2.143∠130.50° A; I3 = 1.429∠130.50° A

Los primarios en serie llevan la misma I1; cada carga se refleja: (40 − j30)/4 + (60 + j50)/9; I1 = 440/(50 + j80 + reflejadas); ngspice con dos subcircuitos ideales lo confirma. *Nota: Primer transformador: punto del primario arriba (I1 entra por él) y del secundario abajo, así que I2, que sale por el borne de arriba, vale −I1/2. Segundo: punto del primario abajo (I1 entra por el borne sin punto) y del secundario arriba, de donde sale I3: I3 = −I1/3.*

??? note "Desarrollo del problema 13.84"

    --8<-- "src/course/respuestas/cap13/desarrollo/problema_13_84.md"

??? example "Código del problema 13.84"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap13/problemas/problema_13_84.cir"
        ```

    === "Python"

        ```python title="problema_13_84.py"
        --8<-- "src/course/respuestas/cap13/problemas/problema_13_84.py"
        ```

    === "Octave"

        ```matlab title="problema_13_84.m"
        --8<-- "src/course/respuestas/cap13/problemas/problema_13_84.m"
        ```

</div>

## Sección 13.9

<div class="problema" id="p13-85" markdown>

[![Esquema del problema 13.85](img/cap13/esquema-problema-13-85.png){ align=right width="160" loading="lazy" }](img/cap13/esquema-problema-13-85.png)

**13.85** — N2 = 100 vueltas

Acoplamiento: 8/n² = 7200 Ω, n = 1/30; N2 = nN1.

??? note "Desarrollo del problema 13.85"

    --8<-- "src/course/respuestas/cap13/desarrollo/problema_13_85.md"

??? example "Código del problema 13.85"

    === "Python"

        ```python title="problema_13_85.py"
        --8<-- "src/course/respuestas/cap13/problemas/problema_13_85.py"
        ```

    === "Octave"

        ```matlab title="problema_13_85.m"
        --8<-- "src/course/respuestas/cap13/problemas/problema_13_85.m"
        ```

</div>

<div class="problema" id="p13-86" markdown>

[![Esquema del problema 13.86](img/cap13/esquema-problema-13-86.png){ align=right width="160" loading="lazy" }](img/cap13/esquema-problema-13-86.png)

**13.86** — Z reflejada = 7500 Ω

Z = ZL/n² con n = 48/2400 = 1/50.

??? note "Desarrollo del problema 13.86"

    --8<-- "src/course/respuestas/cap13/desarrollo/problema_13_86.md"

??? example "Código del problema 13.86"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap13/problemas/problema_13_86.cir"
        ```

    === "Python"

        ```python title="problema_13_86.py"
        --8<-- "src/course/respuestas/cap13/problemas/problema_13_86.py"
        ```

    === "Octave"

        ```matlab title="problema_13_86.m"
        --8<-- "src/course/respuestas/cap13/problemas/problema_13_86.m"
        ```

</div>

<div class="problema" id="p13-87" markdown>

[![Esquema del problema 13.87](img/cap13/esquema-problema-13-87.png){ align=right width="160" loading="lazy" }](img/cap13/esquema-problema-13-87.png)

**13.87** — n = 2; con n = N1/N2: n = 0.5

Con la antena en el primario y el receptor en el secundario: 300/n² = 75 Ω, n = 2 (1:2). *Nota: El enunciado pide la relación de vueltas sin decir en qué sentido, y admite dos lecturas. La respuesta principal usa la definición del capítulo, n = N2/N1 = 2; el valor marcado «con n = N1/N2» da la relación inversa, 0.5: el mismo transformador 1:2, expresado como primario sobre secundario.*

??? note "Desarrollo del problema 13.87"

    --8<-- "src/course/respuestas/cap13/desarrollo/problema_13_87.md"

??? example "Código del problema 13.87"

    === "Python"

        ```python title="problema_13_87.py"
        --8<-- "src/course/respuestas/cap13/problemas/problema_13_87.py"
        ```

    === "Octave"

        ```matlab title="problema_13_87.m"
        --8<-- "src/course/respuestas/cap13/problemas/problema_13_87.m"
        ```

</div>

<div class="problema" id="p13-88" markdown>

[![Esquema del problema 13.88](img/cap13/esquema-problema-13-88.png){ align=right width="160" loading="lazy" }](img/cap13/esquema-problema-13-88.png)

**13.88** — I2 = 25 A; P = 315 W

I2 = I1/n = 25 A; P = V2I2 (carga resistiva, rms).

??? note "Desarrollo del problema 13.88"

    --8<-- "src/course/respuestas/cap13/desarrollo/problema_13_88.md"

??? example "Código del problema 13.88"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap13/problemas/problema_13_88.cir"
        ```

    === "Python"

        ```python title="problema_13_88.py"
        --8<-- "src/course/respuestas/cap13/problemas/problema_13_88.py"
        ```

    === "Octave"

        ```matlab title="problema_13_88.m"
        --8<-- "src/course/respuestas/cap13/problemas/problema_13_88.m"
        ```

</div>

<div class="problema" id="p13-89" markdown>

**13.89** — n = 0.5; I1 = 41.67 A; I2 = 83.33 A

n = V2/V1; corrientes nominales I = S/V en cada lado.

??? note "Desarrollo del problema 13.89"

    --8<-- "src/course/respuestas/cap13/desarrollo/problema_13_89.md"

??? example "Código del problema 13.89"

    === "Python"

        ```python title="problema_13_89.py"
        --8<-- "src/course/respuestas/cap13/problemas/problema_13_89.py"
        ```

    === "Octave"

        ```matlab title="problema_13_89.m"
        --8<-- "src/course/respuestas/cap13/problemas/problema_13_89.m"
        ```

</div>

<div class="problema" id="p13-90" markdown>

**13.90** — n = 0.1; N2 = 250 vueltas; N1 = 2500 vueltas; I1 = 1.667 A; I2 = 16.67 A

n = 240/2400 = 0.1; N1 = N2/n; I = S/V en cada lado. *Nota: El enunciado da 250 vueltas en el secundario y pide el número del secundario: probable errata por «250 vueltas en el primario», que daría N2 = 25 vueltas. Las corrientes no cambian.*

??? note "Desarrollo del problema 13.90"

    --8<-- "src/course/respuestas/cap13/desarrollo/problema_13_90.md"

??? example "Código del problema 13.90"

    === "Python"

        ```python title="problema_13_90.py"
        --8<-- "src/course/respuestas/cap13/problemas/problema_13_90.py"
        ```

    === "Octave"

        ```matlab title="problema_13_90.m"
        --8<-- "src/course/respuestas/cap13/problemas/problema_13_90.m"
        ```

</div>

<div class="problema" id="p13-91" markdown>

**13.91** — S = 1875 kVA; I2 = 7812 A

S = V1I1; I2 = S/V2.

??? note "Desarrollo del problema 13.91"

    --8<-- "src/course/respuestas/cap13/desarrollo/problema_13_91.md"

??? example "Código del problema 13.91"

    === "Python"

        ```python title="problema_13_91.py"
        --8<-- "src/course/respuestas/cap13/problemas/problema_13_91.py"
        ```

    === "Octave"

        ```matlab title="problema_13_91.m"
        --8<-- "src/course/respuestas/cap13/problemas/problema_13_91.m"
        ```

</div>

<div class="problema" id="p13-92" markdown>

[![Esquema del problema 13.92](img/cap13/esquema-problema-13-92.png){ align=right width="160" loading="lazy" }](img/cap13/esquema-problema-13-92.png)

**13.92** — V2 = 112 V; I1 = 0.2613 A; I2 = 11.2 A; P = 1254 W

V2 = nV1 con n = 28/1200; I2 = V2/10; I1 = nI2; P = V2I2 (rms).

??? note "Desarrollo del problema 13.92"

    --8<-- "src/course/respuestas/cap13/desarrollo/problema_13_92.md"

??? example "Código del problema 13.92"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap13/problemas/problema_13_92.cir"
        ```

    === "Python"

        ```python title="problema_13_92.py"
        --8<-- "src/course/respuestas/cap13/problemas/problema_13_92.py"
        ```

    === "Octave"

        ```matlab title="problema_13_92.m"
        --8<-- "src/course/respuestas/cap13/problemas/problema_13_92.m"
        ```

</div>

## Mayor extensión

<div class="problema" id="p13-93" markdown>

[![Figura 13.146 del libro](img/cap13/fig-13-146.png){ align=right width="160" loading="lazy" }](img/cap13/fig-13-146.png)

**13.93** — a) = 14 V con 110 V: primarios en paralelo (a con d, b con c); f unido con h y salida entre e y g (32 − 18); b) = 50 V con 220 V: primarios en serie (b unido con d, entrada entre a y c); f unido con g y salida entre e y h (32 + 18)

En paralelo se unen los bornes con punto entre sí; en serie aditiva el borne sin punto de un devanado se une al borne con punto del otro, y en serie opuesta, los dos bornes sin punto. *Nota: Las pruebas suman las tensiones de cada conexión con sus signos. En a), unir e con g y tomar la salida entre f y h también da 14 V.*

??? note "Desarrollo del problema 13.93"

    --8<-- "src/course/respuestas/cap13/desarrollo/problema_13_93.md"

??? example "Código del problema 13.93"

    === "Python"

        ```python title="problema_13_93.py"
        --8<-- "src/course/respuestas/cap13/problemas/problema_13_93.py"
        ```

    === "Octave"

        ```matlab title="problema_13_93.m"
        --8<-- "src/course/respuestas/cap13/problemas/problema_13_93.m"
        ```

</div>

<div class="problema" id="p13-94" markdown>

**13.94** — V salida incorrecta = 330 V; V salida correcta = 550 V

Con 440 V en el devanado de 440 V, la salida es la suma de los dos devanados en serie: 440 + 110 si se suman (polaridad aditiva) y 440 − 110 si se oponen. *Nota: De las cuatro conexiones, dos ponen los devanados en serie aditiva (correctas) y dos en serie opuesta (incorrectas). Si en cambio se aplican 550 V a la serie, la conexión correcta da 440 V y la incorrecta 440·550/330 = 733.3 V en el devanado de 440 V.*

??? note "Desarrollo del problema 13.94"

    --8<-- "src/course/respuestas/cap13/desarrollo/problema_13_94.md"

??? example "Código del problema 13.94"

    === "Python"

        ```python title="problema_13_94.py"
        --8<-- "src/course/respuestas/cap13/problemas/problema_13_94.py"
        ```

    === "Octave"

        ```matlab title="problema_13_94.m"
        --8<-- "src/course/respuestas/cap13/problemas/problema_13_94.m"
        ```

</div>

<div class="problema" id="p13-95" markdown>

[![Figura 13.147 del libro](img/cap13/fig-13-147.png){ align=right width="160" loading="lazy" }](img/cap13/fig-13-147.png)

**13.95** — n = 0.01667; I1 = 0.1389 A

n = 120/7200 = 1/60; los diez focos son 14.4 Ω e I2 = 120/14.4; I1 = nI2.

??? note "Desarrollo del problema 13.95"

    --8<-- "src/course/respuestas/cap13/desarrollo/problema_13_95.md"

??? example "Código del problema 13.95"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap13/problemas/problema_13_95.cir"
        ```

    === "Python"

        ```python title="problema_13_95.py"
        --8<-- "src/course/respuestas/cap13/problemas/problema_13_95.py"
        ```

    === "Octave"

        ```matlab title="problema_13_95.m"
        --8<-- "src/course/respuestas/cap13/problemas/problema_13_95.m"
        ```

</div>
