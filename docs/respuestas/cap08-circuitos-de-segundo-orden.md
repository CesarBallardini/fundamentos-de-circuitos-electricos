# Respuestas del capítulo 8: Circuitos de segundo orden

Respuestas de todos los problemas de fin de capítulo, calculadas con las soluciones de
`src/course/respuestas/cap08/soluciones_cap08.py` y verificadas por sus pruebas.
No provienen del apéndice de respuestas del libro.
Las magnitudes van en unidades del SI.
La caja «Código del problema» de cada problema trae su planteo en ngspice (si tiene un circuito), Python
y Octave: tres programas sueltos, que se pueden copiar y correr por separado, y que las pruebas comparan
con estas respuestas.
Los problemas desarrollados tienen además la caja «Desarrollo del problema», con el planteo, las
ecuaciones, la solución y su verificación.

## Sección 8.2

<div class="problema" id="p8-1" markdown>

[![Figura 8.62 del libro](img/cap08/fig-8-62.png){ align=right width="160" loading="lazy" }](img/cap08/fig-8-62.png)

**8.1** — α = 2.5 Np/s; ω0 = 1.118 rad/s; caso = sobreamortiguado; i(0+) = 2 A; di/dt(0+) = −4 A/s; i(∞) = 0 A; i(t) = $1.224e^{-0.2639t} + 0.7764e^{-4.736t}$ A; v(0+) = 12 V; dv/dt(0+) = −5 V/s; v(∞) = 0 V; v(t) = $11.59e^{-0.2639t} + 0.4098e^{-4.736t}$ V

Valores en cd antes de abrir; después, lazo RLC serie sin fuente: L·di/dt = v − 10i, C·dv/dt = −i. *Nota: La flecha de la llave se aleja del contacto: la llave se abre en t = 0.*

??? note "Desarrollo del problema 8.1"

    --8<-- "src/course/respuestas/cap08/desarrollo/problema_8_1.md"

??? example "Código del problema 8.1"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap08/problemas/problema_8_1.cir"
        ```

    === "Python"

        ```python title="problema_8_1.py"
        --8<-- "src/course/respuestas/cap08/problemas/problema_8_1.py"
        ```

    === "Octave"

        ```matlab title="problema_8_1.m"
        --8<-- "src/course/respuestas/cap08/problemas/problema_8_1.m"
        ```

</div>

<div class="problema" id="p8-2" markdown>

[![Figura 8.63 del libro](img/cap08/fig-8-63.png){ align=right width="160" loading="lazy" }](img/cap08/fig-8-63.png)

**8.2** — α = 13.28 Np/s; ω0 = $2.236\times 10^{4}$ rad/s; ωd = $2.236\times 10^{4}$ rad/s; caso = subamortiguado; iR(0+) = 2 mA; diR/dt(0+) = 5.208 mA/s; iR(∞) = 2 mA; iR(t) = $2 + 0.0002329e^{-13.28t}\sin(2.236\times 10^{4}t)$ mA; iL(0+) = 1.778 mA; diL/dt(0+) = 0 mA/s; iL(∞) = 1.5 mA; iL(t) = $1.5 + e^{-13.28t}(0.2778\cos(2.236\times 10^{4}t) + 0.000165\sin(2.236\times 10^{4}t))$ mA; iC(0+) = −0.2778 mA; diC/dt(0+) = 7.378 mA/s; iC(∞) = 0 mA; iC(t) = $e^{-13.28t}(-0.2778\cos(2.236\times 10^{4}t) + 0.000165\sin(2.236\times 10^{4}t))$ mA

Antes, cd con la llave abierta; en 0+, vC e iL continuos y LCK en b; al final, inductor en corto. *Nota: La flecha de la llave gira hacia el contacto: se toma que la llave se cierra en t = 0 y conecta el 60 kΩ.*

??? note "Desarrollo del problema 8.2"

    --8<-- "src/course/respuestas/cap08/desarrollo/problema_8_2.md"

??? example "Código del problema 8.2"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap08/problemas/problema_8_2.cir"
        ```

    === "Python"

        ```python title="problema_8_2.py"
        --8<-- "src/course/respuestas/cap08/problemas/problema_8_2.py"
        ```

    === "Octave"

        ```matlab title="problema_8_2.m"
        --8<-- "src/course/respuestas/cap08/problemas/problema_8_2.m"
        ```

</div>

<div class="problema" id="p8-3" markdown>

[![Figura 8.64 del libro](img/cap08/fig-8-64.png){ align=right width="160" loading="lazy" }](img/cap08/fig-8-64.png)

**8.3** — α = 160.2 Np/s; ω0 = 12.65 rad/s; caso = sobreamortiguado; iL(0+) = 0 A; diL/dt(0+) = 0 A/s; iL(∞) = 0.4 A; iL(t) = $0.4 - 0.4006e^{-0.5002t} + 0.0006264e^{-319.9t}$ A; vC(0+) = −10 V; dvC/dt(0+) = 8 V/s; vC(∞) = 6 V; vC(t) = $6 - 16e^{-0.5002t} + 7.842\times 10^{-6}e^{-319.9t}$ V; vR(0+) = 0 V; dvR/dt(0+) = 8 V/s; vR(∞) = 16 V; vR(t) = $16 - 16e^{-0.5002t} + 7.842\times 10^{-6}e^{-319.9t}$ V

Antes, cd sin la fuente de 2 A (va = 0); en 0+, LCK en a con vC e iL continuos; al final, cd.

??? note "Desarrollo del problema 8.3"

    --8<-- "src/course/respuestas/cap08/desarrollo/problema_8_3.md"

??? example "Código del problema 8.3"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap08/problemas/problema_8_3.cir"
        ```

    === "Python"

        ```python title="problema_8_3.py"
        --8<-- "src/course/respuestas/cap08/problemas/problema_8_3.py"
        ```

    === "Octave"

        ```matlab title="problema_8_3.m"
        --8<-- "src/course/respuestas/cap08/problemas/problema_8_3.m"
        ```

</div>

<div class="problema" id="p8-4" markdown>

[![Figura 8.65 del libro](img/cap08/fig-8-65.png){ align=right width="160" loading="lazy" }](img/cap08/fig-8-65.png)

**8.4** — α = 7 Np/s; ω0 = 8 rad/s; ωd = 3.873 rad/s; caso = subamortiguado; v(0+) = 25 V; dv/dt(0+) = 40 V/s; v(∞) = 7.5 V; v(t) = $7.5 + e^{-7t}(17.5\cos(3.873t) + 41.96\sin(3.873t))$ V; i(0+) = 5 A; di/dt(0+) = −160 A/s; i(∞) = −2.5 A; i(t) = $-2.5 + e^{-7t}(7.5\cos(3.873t) - 27.76\sin(3.873t))$ A

Antes, cd con 40 V; después, la fuente de tensión es un corto y entra la de 4 A; LCK y LTK.

??? note "Desarrollo del problema 8.4"

    --8<-- "src/course/respuestas/cap08/desarrollo/problema_8_4.md"

??? example "Código del problema 8.4"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap08/problemas/problema_8_4.cir"
        ```

    === "Python"

        ```python title="problema_8_4.py"
        --8<-- "src/course/respuestas/cap08/problemas/problema_8_4.py"
        ```

    === "Octave"

        ```matlab title="problema_8_4.m"
        --8<-- "src/course/respuestas/cap08/problemas/problema_8_4.m"
        ```

</div>

<div class="problema" id="p8-5" markdown>

[![Figura 8.66 del libro](img/cap08/fig-8-66.png){ align=right width="160" loading="lazy" }](img/cap08/fig-8-66.png)

**8.5** — i(0+) = 0 A; v(0+) = 0 V; di/dt(0+) = 4 A/s; dv/dt(0+) = 0 V/s; i(∞) = 2.4 A; v(∞) = 9.6 V

Todo descargado en 0+; dvC/dt = 4 A/C da di/dt; en cd, divisor de corriente 4 Ω y 6 Ω.

??? note "Desarrollo del problema 8.5"

    --8<-- "src/course/respuestas/cap08/desarrollo/problema_8_5.md"

??? example "Código del problema 8.5"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap08/problemas/problema_8_5.cir"
        ```

    === "Python"

        ```python title="problema_8_5.py"
        --8<-- "src/course/respuestas/cap08/problemas/problema_8_5.py"
        ```

    === "Octave"

        ```matlab title="problema_8_5.m"
        --8<-- "src/course/respuestas/cap08/problemas/problema_8_5.m"
        ```

</div>

<div class="problema" id="p8-6" markdown>

[![Figura 8.67 del libro](img/cap08/fig-8-67.png){ align=right width="160" loading="lazy" }](img/cap08/fig-8-67.png)

**8.6** — a) vR(0+) = 0 V; a) vL(0+) = 0 V; b) dvR/dt(0+) = 0 V/s; b) dvL/dt(0+) = $V_s/(R_sC)$ V/s; c) vR(∞) = $RV_s/(R_s + R)$ V; c) vL(∞) = 0 V

En 0+ vC = 0 e iL = 0; la corriente Vs/Rs carga el capacitor; en cd, divisor Rs y R. *Nota: dvR/dt = R·vL/L = 0 y dvL/dt = dvC/dt − R·diL/dt = Vs/(Rs·C) en 0+.*

??? note "Desarrollo del problema 8.6"

    --8<-- "src/course/respuestas/cap08/desarrollo/problema_8_6.md"

??? example "Código del problema 8.6"

    === "Python"

        ```python title="problema_8_6.py"
        --8<-- "src/course/respuestas/cap08/problemas/problema_8_6.py"
        ```

    === "Octave"

        ```matlab title="problema_8_6.m"
        --8<-- "src/course/respuestas/cap08/problemas/problema_8_6.m"
        ```

</div>

## Sección 8.3

<div class="problema" id="p8-7" markdown>

[![Esquema del problema 8.7](img/cap08/esquema-problema-8-7.png){ align=right width="160" loading="lazy" }](img/cap08/esquema-problema-8-7.png)

**8.7** — α = $5\times 10^{7}$ Np/s; ω0 = $3.162\times 10^{4}$ rad/s; caso = sobreamortiguado

α = R/2L y ω0 = 1/√(LC); se comparan.

??? note "Desarrollo del problema 8.7"

    --8<-- "src/course/respuestas/cap08/desarrollo/problema_8_7.md"

??? example "Código del problema 8.7"

    === "Python"

        ```python title="problema_8_7.py"
        --8<-- "src/course/respuestas/cap08/problemas/problema_8_7.py"
        ```

    === "Octave"

        ```matlab title="problema_8_7.m"
        --8<-- "src/course/respuestas/cap08/problemas/problema_8_7.m"
        ```

</div>

<div class="problema" id="p8-8" markdown>

**8.8** — a) ecuación característica = $s^2 + 4s + 10 = 0$; a) raíces = $-2 \pm j2.449$ 1/s; b) caso = subamortiguado; c) i(t) = $e^{-2t}(\cos(2.449t) + 1.633\sin(2.449t))$ A

Raíces de s² + 4s + 10 = 0; constantes con i(0) y di(0)/dt.

??? note "Desarrollo del problema 8.8"

    --8<-- "src/course/respuestas/cap08/desarrollo/problema_8_8.md"

??? example "Código del problema 8.8"

    === "Python"

        ```python title="problema_8_8.py"
        --8<-- "src/course/respuestas/cap08/problemas/problema_8_8.py"
        ```

    === "Octave"

        ```matlab title="problema_8_8.m"
        --8<-- "src/course/respuestas/cap08/problemas/problema_8_8.m"
        ```

</div>

<div class="problema" id="p8-9" markdown>

**8.9** — α = 5 Np/s; ω0 = 5 rad/s; caso = críticamente amortiguado; i(t) = $(10 + 50t)e^{-5t}$ A

Raíz doble s = −5: i = (A + Bt)e^(−5t), con A = i(0) y B − 5A = di(0)/dt.

??? note "Desarrollo del problema 8.9"

    --8<-- "src/course/respuestas/cap08/desarrollo/problema_8_9.md"

??? example "Código del problema 8.9"

    === "Python"

        ```python title="problema_8_9.py"
        --8<-- "src/course/respuestas/cap08/problemas/problema_8_9.py"
        ```

    === "Octave"

        ```matlab title="problema_8_9.m"
        --8<-- "src/course/respuestas/cap08/problemas/problema_8_9.m"
        ```

</div>

<div class="problema" id="p8-10" markdown>

**8.10** — α = 2.5 Np/s; ω0 = 2 rad/s; caso = sobreamortiguado; v(t) = $3.333e^{-t} - 3.333e^{-4t}$ V

Raíces −1 y −4; constantes con v(0) y dv(0)/dt.

??? note "Desarrollo del problema 8.10"

    --8<-- "src/course/respuestas/cap08/desarrollo/problema_8_10.md"

??? example "Código del problema 8.10"

    === "Python"

        ```python title="problema_8_10.py"
        --8<-- "src/course/respuestas/cap08/problemas/problema_8_10.py"
        ```

    === "Octave"

        ```matlab title="problema_8_10.m"
        --8<-- "src/course/respuestas/cap08/problemas/problema_8_10.m"
        ```

</div>

<div class="problema" id="p8-11" markdown>

**8.11** — α = 1 Np/s; ω0 = 1 rad/s; caso = críticamente amortiguado; v(t) = $(10 + 10t)e^{-t}$ V

Raíz doble s = −1: v = (A + Bt)e^(−t).

??? note "Desarrollo del problema 8.11"

    --8<-- "src/course/respuestas/cap08/desarrollo/problema_8_11.md"

??? example "Código del problema 8.11"

    === "Python"

        ```python title="problema_8_11.py"
        --8<-- "src/course/respuestas/cap08/problemas/problema_8_11.py"
        ```

    === "Octave"

        ```matlab title="problema_8_11.m"
        --8<-- "src/course/respuestas/cap08/problemas/problema_8_11.m"
        ```

</div>

<div class="problema" id="p8-12" markdown>

[![Esquema del problema 8.12](img/cap08/esquema-problema-8-12.png){ align=right width="160" loading="lazy" }](img/cap08/esquema-problema-8-12.png)

**8.12** — C crítico = 6 mF; a) sobreamortiguado = C > 6 mF; b) críticamente amortiguado = C = 6 mF; c) subamortiguado = C < 6 mF

α = R/2L = 16.67 Np/s fijo; se compara con ω0 = 1/√(LC).

??? note "Desarrollo del problema 8.12"

    --8<-- "src/course/respuestas/cap08/desarrollo/problema_8_12.md"

??? example "Código del problema 8.12"

    === "Python"

        ```python title="problema_8_12.py"
        --8<-- "src/course/respuestas/cap08/problemas/problema_8_12.py"
        ```

    === "Octave"

        ```matlab title="problema_8_12.m"
        --8<-- "src/course/respuestas/cap08/problemas/problema_8_12.m"
        ```

</div>

<div class="problema" id="p8-13" markdown>

[![Figura 8.68 del libro](img/cap08/fig-8-68.png){ align=right width="160" loading="lazy" }](img/cap08/fig-8-68.png)

**8.13** — Req = 40 Ω; R = 120 Ω

Req = 2√(L/C) para α = ω0; luego el paralelo 60 Ω ∥ R = Req. *Nota: La respuesta natural del lazo serie supone los bornes unidos (por ejemplo, una fuente de tensión apagada); con los bornes abiertos no circularía corriente.*

??? note "Desarrollo del problema 8.13"

    --8<-- "src/course/respuestas/cap08/desarrollo/problema_8_13.md"

??? example "Código del problema 8.13"

    === "Python"

        ```python title="problema_8_13.py"
        --8<-- "src/course/respuestas/cap08/problemas/problema_8_13.py"
        ```

    === "Octave"

        ```matlab title="problema_8_13.m"
        --8<-- "src/course/respuestas/cap08/problemas/problema_8_13.m"
        ```

</div>

<div class="problema" id="p8-14" markdown>

[![Figura 8.69 del libro](img/cap08/fig-8-69.png){ align=right width="160" loading="lazy" }](img/cap08/fig-8-69.png)

**8.14** — α = 1.25 Np/s; ω0 = 1 rad/s; caso = sobreamortiguado; v(0+) = 0 V; dv/dt(0+) = −2 V/s; v(∞) = 0 V; v(t) = $-1.333e^{-0.5t} + 1.333e^{-2t}$ V

iL(0) = 20/40 A por el lazo de la fuente; después, RLC serie con C·dv/dt = −i. *Nota: El capacitor estaba desconectado y se toma descargado, v(0) = 0. La conexión antes de la interrupción sólo garantiza que la corriente del inductor no se corte.*

??? note "Desarrollo del problema 8.14"

    --8<-- "src/course/respuestas/cap08/desarrollo/problema_8_14.md"

??? example "Código del problema 8.14"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap08/problemas/problema_8_14.cir"
        ```

    === "Python"

        ```python title="problema_8_14.py"
        --8<-- "src/course/respuestas/cap08/problemas/problema_8_14.py"
        ```

    === "Octave"

        ```matlab title="problema_8_14.m"
        --8<-- "src/course/respuestas/cap08/problemas/problema_8_14.m"
        ```

</div>

<div class="problema" id="p8-15" markdown>

**8.15** — R = 750 Ω; L = 25 H; C = 200 µF

C = iL/(dvC/dt) término a término; L = 1/(s1·s2·C) y R = −(s1 + s2)·L.

??? note "Desarrollo del problema 8.15"

    --8<-- "src/course/respuestas/cap08/desarrollo/problema_8_15.md"

??? example "Código del problema 8.15"

    === "Python"

        ```python title="problema_8_15.py"
        --8<-- "src/course/respuestas/cap08/problemas/problema_8_15.py"
        ```

    === "Octave"

        ```matlab title="problema_8_15.m"
        --8<-- "src/course/respuestas/cap08/problemas/problema_8_15.m"
        ```

</div>

<div class="problema" id="p8-16" markdown>

[![Figura 8.70 del libro](img/cap08/fig-8-70.png){ align=right width="160" loading="lazy" }](img/cap08/fig-8-70.png)

**8.16** — α = 20 Np/s; ω0 = 20 rad/s; caso = críticamente amortiguado; i(0+) = 0 A; di/dt(0+) = −9.6 A/s; i(∞) = 0 A; i(t) = $-9.6te^{-20t}$ A

vC(0) = 30·40/50 V; después, RLC serie de 100 Ω; L·di/dt(0+) = −vC(0). *Nota: La flecha de la llave se aleja del contacto: la llave se abre en t = 0.*

??? note "Desarrollo del problema 8.16"

    --8<-- "src/course/respuestas/cap08/desarrollo/problema_8_16.md"

??? example "Código del problema 8.16"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap08/problemas/problema_8_16.cir"
        ```

    === "Python"

        ```python title="problema_8_16.py"
        --8<-- "src/course/respuestas/cap08/problemas/problema_8_16.py"
        ```

    === "Octave"

        ```matlab title="problema_8_16.m"
        --8<-- "src/course/respuestas/cap08/problemas/problema_8_16.m"
        ```

</div>

<div class="problema" id="p8-17" markdown>

[![Figura 8.71 del libro](img/cap08/fig-8-71.png){ align=right width="160" loading="lazy" }](img/cap08/fig-8-71.png)

**8.17** — α = 20 Np/s; ω0 = 10 rad/s; caso = sobreamortiguado; v(t), t < 0 = 60 V; v(0+) = 60 V; dv/dt(0+) = 0 V/s; v(∞) = 0 V; v(t) = $64.64e^{-2.679t} - 4.641e^{-37.32t}$ V

Antes, el capacitor toma la tensión del 4 Ω; después, RLC serie con 10 Ω, i(0) = 0.

??? note "Desarrollo del problema 8.17"

    --8<-- "src/course/respuestas/cap08/desarrollo/problema_8_17.md"

??? example "Código del problema 8.17"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap08/problemas/problema_8_17.cir"
        ```

    === "Python"

        ```python title="problema_8_17.py"
        --8<-- "src/course/respuestas/cap08/problemas/problema_8_17.py"
        ```

    === "Octave"

        ```matlab title="problema_8_17.m"
        --8<-- "src/course/respuestas/cap08/problemas/problema_8_17.m"
        ```

</div>

<div class="problema" id="p8-18" markdown>

[![Figura 8.72 del libro](img/cap08/fig-8-72.png){ align=right width="160" loading="lazy" }](img/cap08/fig-8-72.png)

**8.18** — α = 0.5 Np/s; ω0 = 2 rad/s; ωd = 1.936 rad/s; caso = subamortiguado; v(0+) = 0 V; dv/dt(0+) = −4 V/s; v(∞) = 0 V; v(t) = $-2.066e^{-0.5t}\sin(1.936t)$ V

En cd el inductor cortocircuita el nodo; después, RLC paralelo: C·dv/dt(0+) = −iL(0). *Nota: La flecha de la llave se aleja del contacto: la llave se abre en t = 0.*

??? note "Desarrollo del problema 8.18"

    --8<-- "src/course/respuestas/cap08/desarrollo/problema_8_18.md"

??? example "Código del problema 8.18"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap08/problemas/problema_8_18.cir"
        ```

    === "Python"

        ```python title="problema_8_18.py"
        --8<-- "src/course/respuestas/cap08/problemas/problema_8_18.py"
        ```

    === "Octave"

        ```matlab title="problema_8_18.m"
        --8<-- "src/course/respuestas/cap08/problemas/problema_8_18.m"
        ```

</div>

<div class="problema" id="p8-19" markdown>

[![Figura 8.73 del libro](img/cap08/fig-8-73.png){ align=right width="160" loading="lazy" }](img/cap08/fig-8-73.png)

**8.19** — α = 0 Np/s; ω0 = 0.5 rad/s; caso = no amortiguado; v(0+) = 0 V; dv/dt(0+) = 12 V/s; v(∞) = 0 V; v(t) = $24\sin(0.5t)$ V

iL(0) = 12 A y v(0) = 0; después, lazo LC sin pérdidas: ω0 = 1/√(LC). *Nota: La llave se abre (la flecha se aleja del contacto). El terminal + del capacitor va por el cable de la derecha a la referencia, así que la corriente del inductor lo carga con v positiva.*

??? note "Desarrollo del problema 8.19"

    --8<-- "src/course/respuestas/cap08/desarrollo/problema_8_19.md"

??? example "Código del problema 8.19"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap08/problemas/problema_8_19.cir"
        ```

    === "Python"

        ```python title="problema_8_19.py"
        --8<-- "src/course/respuestas/cap08/problemas/problema_8_19.py"
        ```

    === "Octave"

        ```matlab title="problema_8_19.m"
        --8<-- "src/course/respuestas/cap08/problemas/problema_8_19.m"
        ```

</div>

<div class="problema" id="p8-20" markdown>

[![Figura 8.74 del libro](img/cap08/fig-8-74.png){ align=right width="160" loading="lazy" }](img/cap08/fig-8-74.png)

**8.20** — α = 2 Np/s; ω0 = 2.828 rad/s; ωd = 2 rad/s; caso = subamortiguado; i(0+) = 6 A; di/dt(0+) = 0 A/s; i(∞) = 0 A; i(t) = $e^{-2t}(6\cos(2t) + 6\sin(2t))$ A

Antes, la fuente fija vC = 12 V e i = 12/2 A; después, RLC serie: L·di/dt = vC − 2i.

??? note "Desarrollo del problema 8.20"

    --8<-- "src/course/respuestas/cap08/desarrollo/problema_8_20.md"

??? example "Código del problema 8.20"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap08/problemas/problema_8_20.cir"
        ```

    === "Python"

        ```python title="problema_8_20.py"
        --8<-- "src/course/respuestas/cap08/problemas/problema_8_20.py"
        ```

    === "Octave"

        ```matlab title="problema_8_20.m"
        --8<-- "src/course/respuestas/cap08/problemas/problema_8_20.m"
        ```

</div>

<div class="problema" id="p8-21" markdown>

[![Figura 8.75 del libro](img/cap08/fig-8-75.png){ align=right width="160" loading="lazy" }](img/cap08/fig-8-75.png)

**8.21** — α = 5 Np/s; ω0 = 3 rad/s; caso = sobreamortiguado; v(0+) = 16 V; dv/dt(0+) = 0 V/s; v(∞) = 0 V; v(t) = $18e^{-t} - 2e^{-9t}$ V

v(0) por divisor 12 Ω / (60 ∥ 40) Ω; después, RLC serie con 6 + 24 Ω. *Nota: El cruce del cable de la llave con la vertical de 15 Ω y 60 Ω es una unión (nodo a). La llave se abre en t = 0.*

??? note "Desarrollo del problema 8.21"

    --8<-- "src/course/respuestas/cap08/desarrollo/problema_8_21.md"

??? example "Código del problema 8.21"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap08/problemas/problema_8_21.cir"
        ```

    === "Python"

        ```python title="problema_8_21.py"
        --8<-- "src/course/respuestas/cap08/problemas/problema_8_21.py"
        ```

    === "Octave"

        ```matlab title="problema_8_21.m"
        --8<-- "src/course/respuestas/cap08/problemas/problema_8_21.m"
        ```

</div>

## Sección 8.4

<div class="problema" id="p8-22" markdown>

[![Esquema del problema 8.22](img/cap08/esquema-problema-8-22.png){ align=right width="160" loading="lazy" }](img/cap08/esquema-problema-8-22.png)

**8.22** — C = 5 µF; L = 0.2 H

Se igualan los coeficientes con s² + s/(RC) + 1/(LC). *Nota: R, L y C van los tres en paralelo; α = 50 Np/s y ω0 = 1000 rad/s (subamortiguado).*

??? note "Desarrollo del problema 8.22"

    --8<-- "src/course/respuestas/cap08/desarrollo/problema_8_22.md"

??? example "Código del problema 8.22"

    === "Python"

        ```python title="problema_8_22.py"
        --8<-- "src/course/respuestas/cap08/problemas/problema_8_22.py"
        ```

    === "Octave"

        ```matlab title="problema_8_22.m"
        --8<-- "src/course/respuestas/cap08/problemas/problema_8_22.m"
        ```

</div>

<div class="problema" id="p8-23" markdown>

[![Figura 8.76 del libro](img/cap08/fig-8-76.png){ align=right width="160" loading="lazy" }](img/cap08/fig-8-76.png)

**8.23** — C = 40 mF; ω0 = 6.325 rad/s

α = 1/(2R·Ct) con Ct = C + 10 mF; se comprueba que ω0 > α (subamortiguado).

??? note "Desarrollo del problema 8.23"

    --8<-- "src/course/respuestas/cap08/desarrollo/problema_8_23.md"

??? example "Código del problema 8.23"

    === "Python"

        ```python title="problema_8_23.py"
        --8<-- "src/course/respuestas/cap08/problemas/problema_8_23.py"
        ```

    === "Octave"

        ```matlab title="problema_8_23.m"
        --8<-- "src/course/respuestas/cap08/problemas/problema_8_23.m"
        ```

</div>

<div class="problema" id="p8-24" markdown>

[![Figura 8.77 del libro](img/cap08/fig-8-77.png){ align=right width="160" loading="lazy" }](img/cap08/fig-8-77.png)

**8.24** — α = 5 Np/s; ω0 = 20 rad/s; ωd = 19.36 rad/s; caso = subamortiguado; i(0+) = 4 A; di/dt(0+) = 0 A/s; i(∞) = 0 A; i(t) = $e^{-5t}(4\cos(19.36t) + 1.033\sin(19.36t))$ A

En cd el inductor toma los 4 A; después, RLC paralelo con di/dt(0+) = v(0)/L = 0. *Nota: El capacitor estaba desconectado y se toma descargado, v(0) = 0.*

??? note "Desarrollo del problema 8.24"

    --8<-- "src/course/respuestas/cap08/desarrollo/problema_8_24.md"

??? example "Código del problema 8.24"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap08/problemas/problema_8_24.cir"
        ```

    === "Python"

        ```python title="problema_8_24.py"
        --8<-- "src/course/respuestas/cap08/problemas/problema_8_24.py"
        ```

    === "Octave"

        ```matlab title="problema_8_24.m"
        --8<-- "src/course/respuestas/cap08/problemas/problema_8_24.m"
        ```

</div>

<div class="problema" id="p8-25" markdown>

[![Figura 8.78 del libro](img/cap08/fig-8-78.png){ align=right width="160" loading="lazy" }](img/cap08/fig-8-78.png)

**8.25** — α = 0.25 Np/s; ω0 = 2 rad/s; ωd = 1.984 rad/s; caso = subamortiguado; vo(0+) = 24 V; dvo/dt(0+) = 0 V/s; vo(∞) = 0 V; vo(t) = $e^{-0.25t}(24\cos(1.984t) + 3.024\sin(1.984t))$ V; io(0+) = 0 A; dio/dt(0+) = −24 A/s; io(∞) = 0 A; io(t) = $-12.09e^{-0.25t}\sin(1.984t)$ A

Antes, cd con 30 V; después, el inductor va a la referencia: RLC paralelo; io = C·dvo/dt. *Nota: La flecha va del contacto de la fuente al de la referencia: en t = 0 el inductor deja la fuente de 30 V y pasa a 0.*

??? note "Desarrollo del problema 8.25"

    --8<-- "src/course/respuestas/cap08/desarrollo/problema_8_25.md"

??? example "Código del problema 8.25"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap08/problemas/problema_8_25.cir"
        ```

    === "Python"

        ```python title="problema_8_25.py"
        --8<-- "src/course/respuestas/cap08/problemas/problema_8_25.py"
        ```

    === "Octave"

        ```matlab title="problema_8_25.m"
        --8<-- "src/course/respuestas/cap08/problemas/problema_8_25.m"
        ```

</div>

## Sección 8.5

<div class="problema" id="p8-26" markdown>

**8.26** — α = 1 Np/s; ω0 = 2.236 rad/s; ωd = 2 rad/s; caso = subamortiguado; i(∞) = 2 A; i(t) = $2 + 2e^{-t}\sin(2t)$ A

Respuesta forzada 10/5; raíces −1 ± j2; constantes con i(0) y di(0)/dt.

??? note "Desarrollo del problema 8.26"

    --8<-- "src/course/respuestas/cap08/desarrollo/problema_8_26.md"

??? example "Código del problema 8.26"

    === "Python"

        ```python title="problema_8_26.py"
        --8<-- "src/course/respuestas/cap08/problemas/problema_8_26.py"
        ```

    === "Octave"

        ```matlab title="problema_8_26.m"
        --8<-- "src/course/respuestas/cap08/problemas/problema_8_26.m"
        ```

</div>

<div class="problema" id="p8-27" markdown>

**8.27** — α = 2 Np/s; ω0 = 2.828 rad/s; ωd = 2 rad/s; caso = subamortiguado; v(∞) = 3 V; v(t) = $3 - e^{-2t}(3\cos(2t) + 3\sin(2t))$ V

Respuesta forzada 24/8; raíces −2 ± j2.

??? note "Desarrollo del problema 8.27"

    --8<-- "src/course/respuestas/cap08/desarrollo/problema_8_27.md"

??? example "Código del problema 8.27"

    === "Python"

        ```python title="problema_8_27.py"
        --8<-- "src/course/respuestas/cap08/problemas/problema_8_27.py"
        ```

    === "Octave"

        ```matlab title="problema_8_27.m"
        --8<-- "src/course/respuestas/cap08/problemas/problema_8_27.m"
        ```

</div>

<div class="problema" id="p8-28" markdown>

**8.28** — α = 4 Np/s; ω0 = 3.162 rad/s; caso = sobreamortiguado; i(0+) = 1 A; i(∞) = 0.4 A; i(t) = $0.4 + 0.7899e^{-1.551t} - 0.1899e^{-6.449t}$ A

Se divide por L: s² + 8s + 10 = 0, raíces −4 ± √6; forzada i = 2C.

??? note "Desarrollo del problema 8.28"

    --8<-- "src/course/respuestas/cap08/desarrollo/problema_8_28.md"

??? example "Código del problema 8.28"

    === "Python"

        ```python title="problema_8_28.py"
        --8<-- "src/course/respuestas/cap08/problemas/problema_8_28.py"
        ```

    === "Octave"

        ```matlab title="problema_8_28.m"
        --8<-- "src/course/respuestas/cap08/problemas/problema_8_28.m"
        ```

</div>

<div class="problema" id="p8-29" markdown>

**8.29** — a) v(t) = $3 - 3\cos(2t) + \sin(2t)$ V; a) caso = no amortiguado; b) i(t) = $2 - 4e^{-t} + e^{-4t}$ A; b) caso = sobreamortiguado; c) v(t) = $3 + (2 + 3t)e^{-t}$ V; c) caso = críticamente amortiguado; d) i(t) = $2 + 2e^{-t}\cos(2t)$ A; d) caso = subamortiguado

Forzada = constante/a0; natural según las raíces; constantes con x(0) y dx(0)/dt.

??? note "Desarrollo del problema 8.29"

    --8<-- "src/course/respuestas/cap08/desarrollo/problema_8_29.md"

??? example "Código del problema 8.29"

    === "Python"

        ```python title="problema_8_29.py"
        --8<-- "src/course/respuestas/cap08/problemas/problema_8_29.py"
        ```

    === "Octave"

        ```matlab title="problema_8_29.m"
        --8<-- "src/course/respuestas/cap08/problemas/problema_8_29.m"
        ```

</div>

<div class="problema" id="p8-30" markdown>

**8.30** — a) C = 0.15 µF; b) caso = sobreamortiguado

iL = C·dvC/dt término a término; raíces reales distintas −2000 y −4000.

??? note "Desarrollo del problema 8.30"

    --8<-- "src/course/respuestas/cap08/desarrollo/problema_8_30.md"

??? example "Código del problema 8.30"

    === "Python"

        ```python title="problema_8_30.py"
        --8<-- "src/course/respuestas/cap08/problemas/problema_8_30.py"
        ```

    === "Octave"

        ```matlab title="problema_8_30.m"
        --8<-- "src/course/respuestas/cap08/problemas/problema_8_30.m"
        ```

</div>

<div class="problema" id="p8-31" markdown>

[![Figura 8.79 del libro](img/cap08/fig-8-79.png){ align=right width="160" loading="lazy" }](img/cap08/fig-8-79.png)

**8.31** — vL(0+) = 80 V; vC(0+) = 40 V

Antes, cd sin la fuente de 2 A: iL = 1 A y vC = 40 V; en 0+, LCK en a con iL y vC continuos.

??? note "Desarrollo del problema 8.31"

    --8<-- "src/course/respuestas/cap08/desarrollo/problema_8_31.md"

??? example "Código del problema 8.31"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap08/problemas/problema_8_31.cir"
        ```

    === "Python"

        ```python title="problema_8_31.py"
        --8<-- "src/course/respuestas/cap08/problemas/problema_8_31.py"
        ```

    === "Octave"

        ```matlab title="problema_8_31.m"
        --8<-- "src/course/respuestas/cap08/problemas/problema_8_31.m"
        ```

</div>

<div class="problema" id="p8-32" markdown>

[![Figura 8.80 del libro](img/cap08/fig-8-80.png){ align=right width="160" loading="lazy" }](img/cap08/fig-8-80.png)

**8.32** — α = 3 Np/s; ω0 = 5 rad/s; ωd = 4 rad/s; caso = subamortiguado; v(0+) = −12 V; dv/dt(0+) = 0 V/s; v(∞) = 50 V; v(t) = $50 - e^{-3t}(62\cos(4t) + 46.5\sin(4t))$ V

Antes, la fuente de 2 A circula por 2 Ω y 4 Ω: v = −(8 + 4) V; después, RLC serie con 50 V.

??? note "Desarrollo del problema 8.32"

    --8<-- "src/course/respuestas/cap08/desarrollo/problema_8_32.md"

??? example "Código del problema 8.32"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap08/problemas/problema_8_32.cir"
        ```

    === "Python"

        ```python title="problema_8_32.py"
        --8<-- "src/course/respuestas/cap08/problemas/problema_8_32.py"
        ```

    === "Octave"

        ```matlab title="problema_8_32.m"
        --8<-- "src/course/respuestas/cap08/problemas/problema_8_32.m"
        ```

</div>

<div class="problema" id="p8-33" markdown>

[![Figura 8.81 del libro](img/cap08/fig-8-81.png){ align=right width="160" loading="lazy" }](img/cap08/fig-8-81.png)

**8.33** — α = 2.5 Np/s; ω0 = 0.5 rad/s; caso = sobreamortiguado; v(0+) = 10 V; dv/dt(0+) = −0.5 V/s; v(∞) = 20 V; v(t) = $20 - 10.21e^{-0.05051t} + 0.2052e^{-4.949t}$ V

Antes, 3 A en 10 ∥ 5 Ω dan v = 10 V e iL = 2 A; después, RLC serie con Thevenin 20 V y 5 Ω. *Nota: La llave se abre en t = 0 (la flecha se aleja del contacto).*

??? note "Desarrollo del problema 8.33"

    --8<-- "src/course/respuestas/cap08/desarrollo/problema_8_33.md"

??? example "Código del problema 8.33"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap08/problemas/problema_8_33.cir"
        ```

    === "Python"

        ```python title="problema_8_33.py"
        --8<-- "src/course/respuestas/cap08/problemas/problema_8_33.py"
        ```

    === "Octave"

        ```matlab title="problema_8_33.m"
        --8<-- "src/course/respuestas/cap08/problemas/problema_8_33.m"
        ```

</div>

<div class="problema" id="p8-34" markdown>

[![Figura 8.82 del libro](img/cap08/fig-8-82.png){ align=right width="160" loading="lazy" }](img/cap08/fig-8-82.png)

**8.34** — α = 0 Np/s; ω0 = 8 rad/s; caso = no amortiguado; i(0+) = 0 A; di/dt(0+) = −80 A/s; i(∞) = 0 A; i(t) = $-10\sin(8t)$ A

v(0) = 20 V, i(0) = 0; después, la fuente apagada es un corto que deja un lazo LC sin pérdidas. *Nota: La fuente apagada pone el nodo a en la referencia y cortocircuita el 5 Ω: la respuesta no se amortigua.*

??? note "Desarrollo del problema 8.34"

    --8<-- "src/course/respuestas/cap08/desarrollo/problema_8_34.md"

??? example "Código del problema 8.34"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap08/problemas/problema_8_34.cir"
        ```

    === "Python"

        ```python title="problema_8_34.py"
        --8<-- "src/course/respuestas/cap08/problemas/problema_8_34.py"
        ```

    === "Octave"

        ```matlab title="problema_8_34.m"
        --8<-- "src/course/respuestas/cap08/problemas/problema_8_34.m"
        ```

</div>

<div class="problema" id="p8-35" markdown>

[![Figura 8.83 del libro](img/cap08/fig-8-83.png){ align=right width="160" loading="lazy" }](img/cap08/fig-8-83.png)

**8.35** — α = 1 Np/s; ω0 = 2.236 rad/s; ωd = 2 rad/s; caso = subamortiguado; v(0+) = 8 V; dv/dt(0+) = 0 V/s; v(∞) = 12 V; v(t) = $12 - e^{-t}(4\cos(2t) + 2\sin(2t))$ V

RLC serie que pasa de 8 V a 12 V; dv/dt(0+) = i(0)/C = 0. *Nota: Según la flecha, la llave pasa del contacto de 8 V al de 12 V.*

??? note "Desarrollo del problema 8.35"

    --8<-- "src/course/respuestas/cap08/desarrollo/problema_8_35.md"

??? example "Código del problema 8.35"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap08/problemas/problema_8_35.cir"
        ```

    === "Python"

        ```python title="problema_8_35.py"
        --8<-- "src/course/respuestas/cap08/problemas/problema_8_35.py"
        ```

    === "Octave"

        ```matlab title="problema_8_35.m"
        --8<-- "src/course/respuestas/cap08/problemas/problema_8_35.m"
        ```

</div>

<div class="problema" id="p8-36" markdown>

[![Figura 8.84 del libro](img/cap08/fig-8-84.png){ align=right width="160" loading="lazy" }](img/cap08/fig-8-84.png)

**8.36** — α = 0.8 Np/s; ω0 = 1 rad/s; ωd = 0.6 rad/s; caso = subamortiguado; v(0+) = 20 V; dv/dt(0+) = 0 V/s; v(∞) = 35 V; v(t) = $35 - e^{-0.8t}(15\cos(0.6t) + 20\sin(0.6t))$ V; i(0+) = 0 A; di/dt(0+) = 3 A/s; i(∞) = 0 A; i(t) = $5e^{-0.8t}\sin(0.6t)$ A

Antes, sólo la fuente de 20 V: v = 20 V; después, Thevenin 15 V y 5 Ω: RLC serie de 8 Ω.

??? note "Desarrollo del problema 8.36"

    --8<-- "src/course/respuestas/cap08/desarrollo/problema_8_36.md"

??? example "Código del problema 8.36"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap08/problemas/problema_8_36.cir"
        ```

    === "Python"

        ```python title="problema_8_36.py"
        --8<-- "src/course/respuestas/cap08/problemas/problema_8_36.py"
        ```

    === "Octave"

        ```matlab title="problema_8_36.m"
        --8<-- "src/course/respuestas/cap08/problemas/problema_8_36.m"
        ```

</div>

<div class="problema" id="p8-37" markdown>

[![Figura 8.85 del libro](img/cap08/fig-8-85.png){ align=right width="160" loading="lazy" }](img/cap08/fig-8-85.png)

**8.37** — α = 4 Np/s; ω0 = 4 rad/s; caso = críticamente amortiguado; i(0+) = 5 A; di/dt(0+) = −20 A/s; i(∞) = 0 A; i(t) = $5e^{-4t}$ A

Antes, cd: P = 30 V, Q = 10 V, T = 20 V; i = 20/6 + 10/6 A. Después, RLC serie con 6 ∥ 12 Ω. *Nota: La llave se abre en t = 0 (la flecha se aleja del contacto); sin ella, P queda en serie entre dos 6 Ω.*

??? note "Desarrollo del problema 8.37"

    --8<-- "src/course/respuestas/cap08/desarrollo/problema_8_37.md"

??? example "Código del problema 8.37"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap08/problemas/problema_8_37.cir"
        ```

    === "Python"

        ```python title="problema_8_37.py"
        --8<-- "src/course/respuestas/cap08/problemas/problema_8_37.py"
        ```

    === "Octave"

        ```matlab title="problema_8_37.m"
        --8<-- "src/course/respuestas/cap08/problemas/problema_8_37.m"
        ```

</div>

<div class="problema" id="p8-38" markdown>

[![Figura 8.86 del libro](img/cap08/fig-8-86.png){ align=right width="160" loading="lazy" }](img/cap08/fig-8-86.png)

**8.38** — α = 2.667 Np/s; ω0 = 2 rad/s; caso = sobreamortiguado; i(0+) = 2 A; di/dt(0+) = −5.333 A/s; i(∞) = 0 A; i(t) = $e^{-0.9028t} + e^{-4.431t}$ A

Antes, 2 A por el inductor y 10 ∥ 15 Ω: vC = 5 Ω·0.8 A; después, RLC serie con 5 ∥ 20 Ω.

??? note "Desarrollo del problema 8.38"

    --8<-- "src/course/respuestas/cap08/desarrollo/problema_8_38.md"

??? example "Código del problema 8.38"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap08/problemas/problema_8_38.cir"
        ```

    === "Python"

        ```python title="problema_8_38.py"
        --8<-- "src/course/respuestas/cap08/problemas/problema_8_38.py"
        ```

    === "Octave"

        ```matlab title="problema_8_38.m"
        --8<-- "src/course/respuestas/cap08/problemas/problema_8_38.m"
        ```

</div>

<div class="problema" id="p8-39" markdown>

[![Figura 8.87 del libro](img/cap08/fig-8-87.png){ align=right width="160" loading="lazy" }](img/cap08/fig-8-87.png)

**8.39** — α = 24 Np/s; ω0 = 2.828 rad/s; caso = sobreamortiguado; v(0+) = 0 V; dv/dt(0+) = 0 V/s; v(∞) = −6 V; v(t) = $-6 + 6.021e^{-0.1672t} - 0.02105e^{-47.83t}$ V

Thevenin en a: 24 V y 12 Ω; RLC serie con 30 V en el otro extremo; condiciones iniciales nulas.

??? note "Desarrollo del problema 8.39"

    --8<-- "src/course/respuestas/cap08/desarrollo/problema_8_39.md"

??? example "Código del problema 8.39"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap08/problemas/problema_8_39.cir"
        ```

    === "Python"

        ```python title="problema_8_39.py"
        --8<-- "src/course/respuestas/cap08/problemas/problema_8_39.py"
        ```

    === "Octave"

        ```matlab title="problema_8_39.m"
        --8<-- "src/course/respuestas/cap08/problemas/problema_8_39.m"
        ```

</div>

<div class="problema" id="p8-40" markdown>

[![Figura 8.88 del libro](img/cap08/fig-8-88.png){ align=right width="160" loading="lazy" }](img/cap08/fig-8-88.png)

**8.40** — α = 5 Np/s; ω0 = 5 rad/s; caso = críticamente amortiguado; i(0+) = 3 A; di/dt(0+) = −24 A/s; i(∞) = 0 A; i(t) = $(3 - 9t)e^{-5t}$ A

Antes, divisor de corriente 6 Ω / 2 Ω: i = 3 A; después, RLC serie de 20 Ω con 24 − 12 V. *Nota: El capacitor estaba desconectado en b y se toma descargado, vC(0) = 0.*

??? note "Desarrollo del problema 8.40"

    --8<-- "src/course/respuestas/cap08/desarrollo/problema_8_40.md"

??? example "Código del problema 8.40"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap08/problemas/problema_8_40.cir"
        ```

    === "Python"

        ```python title="problema_8_40.py"
        --8<-- "src/course/respuestas/cap08/problemas/problema_8_40.py"
        ```

    === "Octave"

        ```matlab title="problema_8_40.m"
        --8<-- "src/course/respuestas/cap08/problemas/problema_8_40.m"
        ```

</div>

<div class="problema" id="p8-41" markdown>

[![Figura 8.89 del libro](img/cap08/fig-8-89.png){ align=right width="160" loading="lazy" }](img/cap08/fig-8-89.png)

**8.41** — α = 2 Np/s; ω0 = 5 rad/s; ωd = 4.583 rad/s; caso = subamortiguado; i(0+) = 0 A; di/dt(0+) = 3.333 A/s; i(∞) = 0 A; i(t) = $0.7274e^{-2t}\sin(4.583t)$ A

Antes, divisor 25 Ω / 5 Ω: vC = 16.67 V; la llave pone en corto el 5 Ω de arriba: Thevenin 20 V, 4 Ω. *Nota: El cable de la llave cruza en recto la vertical del 5 Ω de arriba y del 5 Ω de abajo: es una unión, así que la llave queda en paralelo con el 5 Ω de arriba. La flecha gira hacia el contacto: se cierra.*

??? note "Desarrollo del problema 8.41"

    --8<-- "src/course/respuestas/cap08/desarrollo/problema_8_41.md"

??? example "Código del problema 8.41"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap08/problemas/problema_8_41.cir"
        ```

    === "Python"

        ```python title="problema_8_41.py"
        --8<-- "src/course/respuestas/cap08/problemas/problema_8_41.py"
        ```

    === "Octave"

        ```matlab title="problema_8_41.m"
        --8<-- "src/course/respuestas/cap08/problemas/problema_8_41.m"
        ```

</div>

<div class="problema" id="p8-42" markdown>

[![Figura 8.90 del libro](img/cap08/fig-8-90.png){ align=right width="160" loading="lazy" }](img/cap08/fig-8-90.png)

**8.42** — α = 3 Np/s; ω0 = 5 rad/s; ωd = 4 rad/s; caso = subamortiguado; v(0+) = −8 V; dv/dt(0+) = 0 V/s; v(∞) = −12 V; v(t) = $-12 + e^{-3t}(4\cos(4t) + 3\sin(4t))$ V

Antes, cd: va = 4 V y vb = va − 12 V; después, a queda en la referencia y b ve −12 V con 6 Ω. *Nota: El cable vertical de la fuente de 2 A cruza en recto el cable de a: es una unión, así que la fuente va de b a a y la llave une a con la referencia. La flecha gira hacia el contacto: se cierra. Con la otra lectura la fuente de 2 A quedaría en serie con la llave abierta antes de t = 0, lo que no es posible.*

??? note "Desarrollo del problema 8.42"

    --8<-- "src/course/respuestas/cap08/desarrollo/problema_8_42.md"

??? example "Código del problema 8.42"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap08/problemas/problema_8_42.cir"
        ```

    === "Python"

        ```python title="problema_8_42.py"
        --8<-- "src/course/respuestas/cap08/problemas/problema_8_42.py"
        ```

    === "Octave"

        ```matlab title="problema_8_42.m"
        --8<-- "src/course/respuestas/cap08/problemas/problema_8_42.m"
        ```

</div>

<div class="problema" id="p8-43" markdown>

[![Figura 8.91 del libro](img/cap08/fig-8-91.png){ align=right width="160" loading="lazy" }](img/cap08/fig-8-91.png)

**8.43** — R = 8 Ω; C = 2.075 mF

R = 2Lα; ω0² = ωd² + α² = 1/(LC).

??? note "Desarrollo del problema 8.43"

    --8<-- "src/course/respuestas/cap08/desarrollo/problema_8_43.md"

??? example "Código del problema 8.43"

    === "Python"

        ```python title="problema_8_43.py"
        --8<-- "src/course/respuestas/cap08/problemas/problema_8_43.py"
        ```

    === "Octave"

        ```matlab title="problema_8_43.m"
        --8<-- "src/course/respuestas/cap08/problemas/problema_8_43.m"
        ```

</div>

<div class="problema" id="p8-44" markdown>

[![Esquema del problema 8.44](img/cap08/esquema-problema-8-44.png){ align=right width="160" loading="lazy" }](img/cap08/esquema-problema-8-44.png)

**8.44** — α = 500 Np/s; ω0 = $1\times 10^{4}$ rad/s; caso = subamortiguado

α = R/2L frente a ω0 = 1/√(LC).

??? note "Desarrollo del problema 8.44"

    --8<-- "src/course/respuestas/cap08/desarrollo/problema_8_44.md"

??? example "Código del problema 8.44"

    === "Python"

        ```python title="problema_8_44.py"
        --8<-- "src/course/respuestas/cap08/problemas/problema_8_44.py"
        ```

    === "Octave"

        ```matlab title="problema_8_44.m"
        --8<-- "src/course/respuestas/cap08/problemas/problema_8_44.m"
        ```

</div>

## Sección 8.6

<div class="problema" id="p8-45" markdown>

[![Figura 8.92 del libro](img/cap08/fig-8-92.png){ align=right width="160" loading="lazy" }](img/cap08/fig-8-92.png)

**8.45** — α = 0.5 Np/s; ω0 = 1.414 rad/s; ωd = 1.323 rad/s; caso = subamortiguado; i(0+) = 1 A; di/dt(0+) = 0 A/s; i(∞) = 4 A; i(t) = $4 - e^{-0.5t}(3\cos(1.323t) + 1.134\sin(1.323t))$ A; v(0+) = 0 V; dv/dt(0+) = 6 V/s; v(∞) = 0 V; v(t) = $4.536e^{-0.5t}\sin(1.323t)$ V

Forzada i = 4 A; RLC paralelo con di/dt(0+) = v(0)/L = 0; v = L·di/dt.

??? note "Desarrollo del problema 8.45"

    --8<-- "src/course/respuestas/cap08/desarrollo/problema_8_45.md"

??? example "Código del problema 8.45"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap08/problemas/problema_8_45.cir"
        ```

    === "Python"

        ```python title="problema_8_45.py"
        --8<-- "src/course/respuestas/cap08/problemas/problema_8_45.py"
        ```

    === "Octave"

        ```matlab title="problema_8_45.m"
        --8<-- "src/course/respuestas/cap08/problemas/problema_8_45.m"
        ```

</div>

<div class="problema" id="p8-46" markdown>

[![Figura 8.93 del libro](img/cap08/fig-8-93.png){ align=right width="160" loading="lazy" }](img/cap08/fig-8-93.png)

**8.46** — α = 50 Np/s; ω0 = 5000 rad/s; ωd = 5000 rad/s; caso = subamortiguado; i(0+) = 0 mA; di/dt(0+) = 0 mA/s; i(∞) = 6 mA; i(t) = $6 - e^{-50t}(6\cos(5000t) + 0.06\sin(5000t))$ mA

La fuente con 2 kΩ es una Norton para el LC paralelo: s² + s/(RC) + 1/(LC) = 0; iL(∞) = 12 V/2 kΩ.

??? note "Desarrollo del problema 8.46"

    --8<-- "src/course/respuestas/cap08/desarrollo/problema_8_46.md"

??? example "Código del problema 8.46"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap08/problemas/problema_8_46.cir"
        ```

    === "Python"

        ```python title="problema_8_46.py"
        --8<-- "src/course/respuestas/cap08/problemas/problema_8_46.py"
        ```

    === "Octave"

        ```matlab title="problema_8_46.m"
        --8<-- "src/course/respuestas/cap08/problemas/problema_8_46.m"
        ```

</div>

<div class="problema" id="p8-47" markdown>

[![Figura 8.94 del libro](img/cap08/fig-8-94.png){ align=right width="160" loading="lazy" }](img/cap08/fig-8-94.png)

**8.47** — α = 10 Np/s; ω0 = 10 rad/s; caso = críticamente amortiguado; vo(0+) = 0 V; dvo/dt(0+) = 200 V/s; vo(∞) = 0 V; vo(t) = $200te^{-10t}$ V

Antes, divisor 5 Ω / 10 Ω hacia el inductor (iL = 1 A, vo = 0); la llave une a y b: RLC paralelo. *Nota: Los extremos de la llave bajan en recto hasta los nodos del 10 Ω (los cruces son uniones), así que la llave lo pone en cortocircuito. La flecha gira hacia el contacto: se cierra.*

??? note "Desarrollo del problema 8.47"

    --8<-- "src/course/respuestas/cap08/desarrollo/problema_8_47.md"

??? example "Código del problema 8.47"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap08/problemas/problema_8_47.cir"
        ```

    === "Python"

        ```python title="problema_8_47.py"
        --8<-- "src/course/respuestas/cap08/problemas/problema_8_47.py"
        ```

    === "Octave"

        ```matlab title="problema_8_47.m"
        --8<-- "src/course/respuestas/cap08/problemas/problema_8_47.m"
        ```

</div>

<div class="problema" id="p8-48" markdown>

[![Figura 8.95 del libro](img/cap08/fig-8-95.png){ align=right width="160" loading="lazy" }](img/cap08/fig-8-95.png)

**8.48** — α = 2 Np/s; ω0 = 2 rad/s; caso = críticamente amortiguado; i(0+) = −2 A; di/dt(0+) = 2 A/s; i(∞) = 0 A; i(t) = $-(2 + 2t)e^{-2t}$ A; v(0+) = 2 V; dv/dt(0+) = 0 V/s; v(∞) = 0 V; v(t) = $(2 + 4t)e^{-2t}$ V

Antes, 6 V por 2 + 1 Ω: 2 A suben por el inductor, v = 2 V; después, M a tierra: RLC paralelo. *Nota: La flecha gira hacia el contacto: la llave se cierra en t = 0 y deja la rama de 6 V y 2 Ω en cortocircuito, aparte del resto.*

??? note "Desarrollo del problema 8.48"

    --8<-- "src/course/respuestas/cap08/desarrollo/problema_8_48.md"

??? example "Código del problema 8.48"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap08/problemas/problema_8_48.cir"
        ```

    === "Python"

        ```python title="problema_8_48.py"
        --8<-- "src/course/respuestas/cap08/problemas/problema_8_48.py"
        ```

    === "Octave"

        ```matlab title="problema_8_48.m"
        --8<-- "src/course/respuestas/cap08/problemas/problema_8_48.m"
        ```

</div>

<div class="problema" id="p8-49" markdown>

[![Figura 8.96 del libro](img/cap08/fig-8-96.png){ align=right width="160" loading="lazy" }](img/cap08/fig-8-96.png)

**8.49** — α = 2 Np/s; ω0 = 2 rad/s; caso = críticamente amortiguado; i(0+) = 6 A; di/dt(0+) = 0 A/s; i(∞) = 3 A; i(t) = $3 + (3 + 6t)e^{-2t}$ A

En cd el inductor toma 3 A de la rama de 12 V y los 3 A de la fuente; después, RLC paralelo. *Nota: La llave se abre en t = 0 (la flecha se aleja del contacto).*

??? note "Desarrollo del problema 8.49"

    --8<-- "src/course/respuestas/cap08/desarrollo/problema_8_49.md"

??? example "Código del problema 8.49"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap08/problemas/problema_8_49.cir"
        ```

    === "Python"

        ```python title="problema_8_49.py"
        --8<-- "src/course/respuestas/cap08/problemas/problema_8_49.py"
        ```

    === "Octave"

        ```matlab title="problema_8_49.m"
        --8<-- "src/course/respuestas/cap08/problemas/problema_8_49.m"
        ```

</div>

<div class="problema" id="p8-50" markdown>

[![Figura 8.97 del libro](img/cap08/fig-8-97.png){ align=right width="160" loading="lazy" }](img/cap08/fig-8-97.png)

**8.50** — α = 6.25 Np/s; ω0 = 5 rad/s; caso = sobreamortiguado; i(0+) = 3 A; di/dt(0+) = 0 A/s; i(∞) = 9 A; i(t) = $9 - 8e^{-2.5t} + 2e^{-10t}$ A

Antes, i = 30/10 A; después, Norton 9 A con 8 Ω: RLC paralelo, di/dt(0+) = 0.

??? note "Desarrollo del problema 8.50"

    --8<-- "src/course/respuestas/cap08/desarrollo/problema_8_50.md"

??? example "Código del problema 8.50"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap08/problemas/problema_8_50.cir"
        ```

    === "Python"

        ```python title="problema_8_50.py"
        --8<-- "src/course/respuestas/cap08/problemas/problema_8_50.py"
        ```

    === "Octave"

        ```matlab title="problema_8_50.m"
        --8<-- "src/course/respuestas/cap08/problemas/problema_8_50.m"
        ```

</div>

<div class="problema" id="p8-51" markdown>

[![Figura 8.98 del libro](img/cap08/fig-8-98.png){ align=right width="160" loading="lazy" }](img/cap08/fig-8-98.png)

**8.51** — ω0 = $1/\sqrt{LC}$ rad/s; v(t) = $-i_o\sqrt{L/C}\,\sin(t/\sqrt{LC})$ V

Antes, el inductor lleva io y v = 0; después, LC sin pérdidas: C·dv/dt(0+) = −io. *Nota: La llave se abre en t = 0 (la flecha se aleja del contacto) y R queda sólo con la fuente.*

??? note "Desarrollo del problema 8.51"

    --8<-- "src/course/respuestas/cap08/desarrollo/problema_8_51.md"

??? example "Código del problema 8.51"

    === "Python"

        ```python title="problema_8_51.py"
        --8<-- "src/course/respuestas/cap08/problemas/problema_8_51.py"
        ```

    === "Octave"

        ```matlab title="problema_8_51.m"
        --8<-- "src/course/respuestas/cap08/problemas/problema_8_51.m"
        ```

</div>

<div class="problema" id="p8-52" markdown>

**8.52** — ω0 = 500 rad/s; R = 20.83 Ω; C = 80 µF

ω0 = √(α² + ωd²) da C con L; α = 1/(2RC) da R.

??? note "Desarrollo del problema 8.52"

    --8<-- "src/course/respuestas/cap08/desarrollo/problema_8_52.md"

??? example "Código del problema 8.52"

    === "Python"

        ```python title="problema_8_52.py"
        --8<-- "src/course/respuestas/cap08/problemas/problema_8_52.py"
        ```

    === "Octave"

        ```matlab title="problema_8_52.m"
        --8<-- "src/course/respuestas/cap08/problemas/problema_8_52.m"
        ```

</div>

## Sección 8.7

<div class="problema" id="p8-53" markdown>

[![Figura 8.99 del libro](img/cap08/fig-8-99.png){ align=right width="160" loading="lazy" }](img/cap08/fig-8-99.png)

**8.53** — ecuación = $\frac{d^2i}{dt^2} + 1.25\frac{di}{dt} + 400i = 600$; i(0+) = 0 A; di/dt(0+) = 480 A/s; i(t) = $1.5 + e^{-0.625t}(-1.5\cos(19.99t) + 23.96\sin(19.99t))$ A

LCK en a con v = L·di/dt: LC·i'' + (L/80)·i' + i = 1.5; se divide por LC.

??? note "Desarrollo del problema 8.53"

    --8<-- "src/course/respuestas/cap08/desarrollo/problema_8_53.md"

??? example "Código del problema 8.53"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap08/problemas/problema_8_53.cir"
        ```

    === "Python"

        ```python title="problema_8_53.py"
        --8<-- "src/course/respuestas/cap08/problemas/problema_8_53.py"
        ```

    === "Octave"

        ```matlab title="problema_8_53.m"
        --8<-- "src/course/respuestas/cap08/problemas/problema_8_53.m"
        ```

</div>

<div class="problema" id="p8-54" markdown>

[![Figura 8.100 del libro](img/cap08/fig-8-100.png){ align=right width="160" loading="lazy" }](img/cap08/fig-8-100.png)

**8.54** — α = 1252 Np/s; ω0 = 132.3 rad/s; caso = sobreamortiguado; i(0+) = 4 A; di/dt(0+) = 0 A/s; i(∞) = 0 A; i(t) = $4.011e^{-7.006t} - 0.01125e^{-2498t}$ A; v(0+) = 200 V; dv/dt(0+) = −1400 V/s; v(∞) = 0 V; v(t) = $200e^{-7.006t} - 0.0004512e^{-2498t}$ V

Antes, 9 A en 40 ∥ 50 Ω: v = 200 V, i = 4 A; después, el capacitor y la rama RL con 20 Ω.

??? note "Desarrollo del problema 8.54"

    --8<-- "src/course/respuestas/cap08/desarrollo/problema_8_54.md"

??? example "Código del problema 8.54"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap08/problemas/problema_8_54.cir"
        ```

    === "Python"

        ```python title="problema_8_54.py"
        --8<-- "src/course/respuestas/cap08/problemas/problema_8_54.py"
        ```

    === "Octave"

        ```matlab title="problema_8_54.m"
        --8<-- "src/course/respuestas/cap08/problemas/problema_8_54.m"
        ```

</div>

<div class="problema" id="p8-55" markdown>

[![Figura 8.101 del libro](img/cap08/fig-8-101.png){ align=right width="160" loading="lazy" }](img/cap08/fig-8-101.png)

**8.55** — ecuación característica = $s^2 + 7.25s = 0$; raíces = 0, −7.25 1/s; v(0+) = 4 V; dv/dt(0+) = 25 V/s; v(∞) = 7.448 V; v(t) = $7.448 - 3.448e^{-7.25t}$ V

LCK: 0.1·dv/dt = i/4 + i e i = −0.5·d(v + 2i)/dt; resulta di/dt = −7.25i y dv/dt = 12.5i. *Nota: Una raíz es nula: la carga total de los capacitores, corregida por la fuente dependiente, se conserva y v tiende a un valor constante, no a cero.*

??? note "Desarrollo del problema 8.55"

    --8<-- "src/course/respuestas/cap08/desarrollo/problema_8_55.md"

??? example "Código del problema 8.55"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap08/problemas/problema_8_55.cir"
        ```

    === "Python"

        ```python title="problema_8_55.py"
        --8<-- "src/course/respuestas/cap08/problemas/problema_8_55.py"
        ```

    === "Octave"

        ```matlab title="problema_8_55.m"
        --8<-- "src/course/respuestas/cap08/problemas/problema_8_55.m"
        ```

</div>

<div class="problema" id="p8-56" markdown>

[![Figura 8.102 del libro](img/cap08/fig-8-102.png){ align=right width="160" loading="lazy" }](img/cap08/fig-8-102.png)

**8.56** — α = 15.12 Np/s; ω0 = 15.81 rad/s; ωd = 4.608 rad/s; caso = subamortiguado; i(0+) = 0 A; di/dt(0+) = −80 A/s; i(∞) = −2 A; i(t) = $-2 + e^{-15.12t}(2\cos(4.608t) - 10.8\sin(4.608t))$ A

LTK en el lazo y LCK en el paralelo RC: s² + 30.25s + 250 = 0; condiciones iniciales nulas. *Nota: La llave se cierra en t = 0 (la flecha gira hacia el contacto). La flecha de i apunta hacia arriba, contra la corriente que impone la fuente, por eso i(∞) = −2 A.*

??? note "Desarrollo del problema 8.56"

    --8<-- "src/course/respuestas/cap08/desarrollo/problema_8_56.md"

??? example "Código del problema 8.56"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap08/problemas/problema_8_56.cir"
        ```

    === "Python"

        ```python title="problema_8_56.py"
        --8<-- "src/course/respuestas/cap08/problemas/problema_8_56.py"
        ```

    === "Octave"

        ```matlab title="problema_8_56.m"
        --8<-- "src/course/respuestas/cap08/problemas/problema_8_56.m"
        ```

</div>

<div class="problema" id="p8-57" markdown>

[![Figura 8.103 del libro](img/cap08/fig-8-103.png){ align=right width="160" loading="lazy" }](img/cap08/fig-8-103.png)

**8.57** — a) ecuación característica = $s^2 + 20s + 36 = 0$; α = 10 Np/s; ω0 = 6 rad/s; caso = sobreamortiguado; ix(0+) = −2 A; dix/dt(0+) = 24 A/s; ix(∞) = 0 A; ix(t) = $-0.75e^{-2t} - 1.25e^{-18t}$ A; vR(0+) = 16 V; dvR/dt(0+) = −192 V/s; vR(∞) = 0 V; vR(t) = $6e^{-2t} + 10e^{-18t}$ V

Antes, iL = 16/8 A y vC = 16 V; después, las dos ramas forman un RLC serie de 20 Ω. *Nota: La llave se abre en t = 0. ix baja por la rama del capacitor, así que es la corriente del lazo con signo cambiado.*

??? note "Desarrollo del problema 8.57"

    --8<-- "src/course/respuestas/cap08/desarrollo/problema_8_57.md"

??? example "Código del problema 8.57"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap08/problemas/problema_8_57.cir"
        ```

    === "Python"

        ```python title="problema_8_57.py"
        --8<-- "src/course/respuestas/cap08/problemas/problema_8_57.py"
        ```

    === "Octave"

        ```matlab title="problema_8_57.m"
        --8<-- "src/course/respuestas/cap08/problemas/problema_8_57.m"
        ```

</div>

<div class="problema" id="p8-58" markdown>

[![Figura 8.104 del libro](img/cap08/fig-8-104.png){ align=right width="160" loading="lazy" }](img/cap08/fig-8-104.png)

**8.58** — α = 1 Np/s; ω0 = 2 rad/s; ωd = 1.732 rad/s; caso = subamortiguado; v(0+) = 4 V; dv/dt(0+) = −8 V/s; v(∞) = 0 V; v(t) = $e^{-t}(4\cos(1.732t) - 2.309\sin(1.732t))$ V

Antes, v = 4 V (sin corriente en cd) e iL = 0; después, RLC paralelo sin fuente.

??? note "Desarrollo del problema 8.58"

    --8<-- "src/course/respuestas/cap08/desarrollo/problema_8_58.md"

??? example "Código del problema 8.58"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap08/problemas/problema_8_58.cir"
        ```

    === "Python"

        ```python title="problema_8_58.py"
        --8<-- "src/course/respuestas/cap08/problemas/problema_8_58.py"
        ```

    === "Octave"

        ```matlab title="problema_8_58.m"
        --8<-- "src/course/respuestas/cap08/problemas/problema_8_58.m"
        ```

</div>

<div class="problema" id="p8-59" markdown>

[![Figura 8.105 del libro](img/cap08/fig-8-105.png){ align=right width="160" loading="lazy" }](img/cap08/fig-8-105.png)

**8.59** — α = 2 Np/s; ω0 = 2 rad/s; caso = críticamente amortiguado; v(0+) = 0 V; dv/dt(0+) = −32 V/s; v(∞) = 0 V; v(t) = $-32te^{-2t}$ V

iL(0) = 40/20 A; después, RLC serie 16 Ω, 4 H y 1/16 F con C·dv/dt = −i. *Nota: El capacitor estaba desconectado y se toma descargado, v(0) = 0.*

??? note "Desarrollo del problema 8.59"

    --8<-- "src/course/respuestas/cap08/desarrollo/problema_8_59.md"

??? example "Código del problema 8.59"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap08/problemas/problema_8_59.cir"
        ```

    === "Python"

        ```python title="problema_8_59.py"
        --8<-- "src/course/respuestas/cap08/problemas/problema_8_59.py"
        ```

    === "Octave"

        ```matlab title="problema_8_59.m"
        --8<-- "src/course/respuestas/cap08/problemas/problema_8_59.m"
        ```

</div>

<div class="problema" id="p8-60" markdown>

[![Figura 8.106 del libro](img/cap08/fig-8-106.png){ align=right width="160" loading="lazy" }](img/cap08/fig-8-106.png)

**8.60** — α = 3.5 Np/s; ω0 = 2.449 rad/s; caso = sobreamortiguado; i1(0+) = 0 A; di1/dt(0+) = 8 A/s; i1(∞) = 4 A; i1(t) = $4 - 3.2e^{-t} - 0.8e^{-6t}$ A; i2(0+) = 0 A; di2/dt(0+) = 8 A/s; i2(∞) = 0 A; i2(t) = $1.6e^{-t} - 1.6e^{-6t}$ A

LCK en a y LTK en la malla de 3 Ω: s² + 7s + 6 = 0; al final, i1 toma los 4 A (corto directo).

??? note "Desarrollo del problema 8.60"

    --8<-- "src/course/respuestas/cap08/desarrollo/problema_8_60.md"

??? example "Código del problema 8.60"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap08/problemas/problema_8_60.cir"
        ```

    === "Python"

        ```python title="problema_8_60.py"
        --8<-- "src/course/respuestas/cap08/problemas/problema_8_60.py"
        ```

    === "Octave"

        ```matlab title="problema_8_60.m"
        --8<-- "src/course/respuestas/cap08/problemas/problema_8_60.m"
        ```

</div>

<div class="problema" id="p8-61" markdown>

[![Figura 8.66 del libro](img/cap08/fig-8-66.png){ align=right width="160" loading="lazy" }](img/cap08/fig-8-66.png)

**8.61** — α = 3.5 Np/s; ω0 = 3.162 rad/s; caso = sobreamortiguado; i(0+) = 0 A; i(∞) = 2.4 A; i(t) = $2.4 - 2.667e^{-2t} + 0.2667e^{-5t}$ A; v(0+) = 0 V; v(∞) = 9.6 V; v(t) = $9.6 - 16e^{-2t} + 6.4e^{-5t}$ V

C·dvC/dt = 4 − vC/4 − iL y L·diL/dt = vC − 6iL: s² + 7s + 10 = 0, raíces −2 y −5.

??? note "Desarrollo del problema 8.61"

    --8<-- "src/course/respuestas/cap08/desarrollo/problema_8_61.md"

??? example "Código del problema 8.61"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap08/problemas/problema_8_61.cir"
        ```

    === "Python"

        ```python title="problema_8_61.py"
        --8<-- "src/course/respuestas/cap08/problemas/problema_8_61.py"
        ```

    === "Octave"

        ```matlab title="problema_8_61.m"
        --8<-- "src/course/respuestas/cap08/problemas/problema_8_61.m"
        ```

</div>

<div class="problema" id="p8-62" markdown>

[![Figura 8.107 del libro](img/cap08/fig-8-107.png){ align=right width="160" loading="lazy" }](img/cap08/fig-8-107.png)

**8.62** — α = 3 Np/s; ω0 = 3 rad/s; caso = críticamente amortiguado; vR(0+) = 10 V; dvR/dt(0+) = −60 V/s; vR(∞) = 10 V; vR(t) = $10 - 60te^{-3t}$ V

RLC paralelo con la fuente y R como Norton; v(0+) = 0, C·dv/dt(0+) = 10/3 A; vR = 10 − v.

??? note "Desarrollo del problema 8.62"

    --8<-- "src/course/respuestas/cap08/desarrollo/problema_8_62.md"

??? example "Código del problema 8.62"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap08/problemas/problema_8_62.cir"
        ```

    === "Python"

        ```python title="problema_8_62.py"
        --8<-- "src/course/respuestas/cap08/problemas/problema_8_62.py"
        ```

    === "Octave"

        ```matlab title="problema_8_62.m"
        --8<-- "src/course/respuestas/cap08/problemas/problema_8_62.m"
        ```

</div>

## Sección 8.8

<div class="problema" id="p8-63" markdown>

[![Figura 8.108 del libro](img/cap08/fig-8-108.png){ align=right width="160" loading="lazy" }](img/cap08/fig-8-108.png)

**8.63** — ecuación = $\frac{d^2i}{dt^2} = -\frac{v_s}{RLC}$

Salida del integrador: dvo/dt = −vs/(RC); en el inductor, vo = L·di/dt. *Nota: Es una ecuación de segundo orden sin término en di/dt ni en i: la salida es la doble integral de vs.*

??? note "Desarrollo del problema 8.63"

    --8<-- "src/course/respuestas/cap08/desarrollo/problema_8_63.md"

??? example "Código del problema 8.63"

    === "Python"

        ```python title="problema_8_63.py"
        --8<-- "src/course/respuestas/cap08/problemas/problema_8_63.py"
        ```

    === "Octave"

        ```matlab title="problema_8_63.m"
        --8<-- "src/course/respuestas/cap08/problemas/problema_8_63.m"
        ```

</div>

<div class="problema" id="p8-64" markdown>

[![Figura 8.109 del libro](img/cap08/fig-8-109.png){ align=right width="160" loading="lazy" }](img/cap08/fig-8-109.png)

**8.64** — ecuación = $\frac{d^2v_o}{dt^2} + 3\frac{dv_o}{dt} + v_o = v_s$

LCK en x y en la entrada no inversora (vo = vy por el seguidor); se elimina vx.

??? note "Desarrollo del problema 8.64"

    --8<-- "src/course/respuestas/cap08/desarrollo/problema_8_64.md"

??? example "Código del problema 8.64"

    === "Python"

        ```python title="problema_8_64.py"
        --8<-- "src/course/respuestas/cap08/problemas/problema_8_64.py"
        ```

    === "Octave"

        ```matlab title="problema_8_64.m"
        --8<-- "src/course/respuestas/cap08/problemas/problema_8_64.m"
        ```

</div>

<div class="problema" id="p8-65" markdown>

[![Figura 8.110 del libro](img/cap08/fig-8-110.png){ align=right width="160" loading="lazy" }](img/cap08/fig-8-110.png)

**8.65** — ecuación = $\frac{d^2v_o}{dt^2} - \frac{v_o}{R^2C^2} = 0$; ecuación numérica = $\frac{d^2v_o}{dt^2} - 100v_o = 0$; raíces = 10, −10 1/s; caso = inestable (raíces reales de signo opuesto); vo(0+) = 0 V; dvo/dt(0+) = 20 V/s; vo(t) = $e^{10t} - e^{-10t}$ V

Cada integrador da dvsalida/dt = −ventrada/(RC); la salida 1 vale −v1 y vo = −v2. *Nota: Dos inversiones en el lazo dan realimentación positiva: la respuesta crece sin límite (en un amplificador real, hasta saturarse).*

??? note "Desarrollo del problema 8.65"

    --8<-- "src/course/respuestas/cap08/desarrollo/problema_8_65.md"

??? example "Código del problema 8.65"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap08/problemas/problema_8_65.cir"
        ```

    === "Python"

        ```python title="problema_8_65.py"
        --8<-- "src/course/respuestas/cap08/problemas/problema_8_65.py"
        ```

    === "Octave"

        ```matlab title="problema_8_65.m"
        --8<-- "src/course/respuestas/cap08/problemas/problema_8_65.m"
        ```

</div>

<div class="problema" id="p8-66" markdown>

[![Figura 8.111 del libro](img/cap08/fig-8-111.png){ align=right width="160" loading="lazy" }](img/cap08/fig-8-111.png)

**8.66** — ecuación = $\frac{d^2v_o}{dt^2} + 3.333\times 10^{6}\frac{dv_o}{dt} + 1.389\times 10^{12}v_o = 1.389\times 10^{12}v_s$; α = $1.667\times 10^{6}$ Np/s; ω0 = $1.179\times 10^{6}$ rad/s; caso = sobreamortiguado

LCK en x y en la entrada no inversora, con vo igual a esa entrada; se elimina vx.

??? note "Desarrollo del problema 8.66"

    --8<-- "src/course/respuestas/cap08/desarrollo/problema_8_66.md"

??? example "Código del problema 8.66"

    === "Python"

        ```python title="problema_8_66.py"
        --8<-- "src/course/respuestas/cap08/problemas/problema_8_66.py"
        ```

    === "Octave"

        ```matlab title="problema_8_66.m"
        --8<-- "src/course/respuestas/cap08/problemas/problema_8_66.m"
        ```

</div>

<div class="problema" id="p8-67" markdown>

[![Figura 8.112 del libro](img/cap08/fig-8-112.png){ align=right width="160" loading="lazy" }](img/cap08/fig-8-112.png)

**8.67** — ecuación = $\frac{d^2v_o}{dt^2} + 2\frac{dv_o}{dt} + v_o = -\frac{dv_{en}}{dt}$; α = 1 Np/s; ω0 = 1 rad/s; caso = críticamente amortiguado; vo(0+) = 0 V; dvo/dt(0+) = −1 V/s; vo(∞) = 0 V; vo(t) = $-te^{-t}$ V

vo = −R2C2·dva/dt; LCK en a: va'' + 2va' + va = ven (RC = 1 s); para el escalón, vo = −dva/dt. *Nota: Se toman los capacitores descargados en t = 0. Con R1C1 = R1C2 = R2C2 = 1 s la respuesta es críticamente amortiguada.*

??? note "Desarrollo del problema 8.67"

    --8<-- "src/course/respuestas/cap08/desarrollo/problema_8_67.md"

??? example "Código del problema 8.67"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap08/problemas/problema_8_67.cir"
        ```

    === "Python"

        ```python title="problema_8_67.py"
        --8<-- "src/course/respuestas/cap08/problemas/problema_8_67.py"
        ```

    === "Octave"

        ```matlab title="problema_8_67.m"
        --8<-- "src/course/respuestas/cap08/problemas/problema_8_67.m"
        ```

</div>

## Sección 8.9

<div class="problema" id="p8-68" markdown>

[![Figura 8.113 del libro](img/cap08/fig-8-113.png){ align=right width="160" loading="lazy" }](img/cap08/fig-8-113.png)

**8.68** — α = 1 Np/s; ω0 = 1 rad/s; caso = críticamente amortiguado; v(0+) = 0 V; dv/dt(0+) = 0 V/s; v(∞) = 1 V; v(t) = $1 - (1 + t)e^{-t}$ V; v(6 s) = 0.9826 V

RLC serie desde cero; comprobado con ngspice (problema-8-68.cir).

??? note "Desarrollo del problema 8.68"

    --8<-- "src/course/respuestas/cap08/desarrollo/problema_8_68.md"

??? example "Código del problema 8.68"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap08/problemas/problema_8_68.cir"
        ```

    === "Python"

        ```python title="problema_8_68.py"
        --8<-- "src/course/respuestas/cap08/problemas/problema_8_68.py"
        ```

    === "Octave"

        ```matlab title="problema_8_68.m"
        --8<-- "src/course/respuestas/cap08/problemas/problema_8_68.m"
        ```

</div>

<div class="problema" id="p8-69" markdown>

[![Figura 8.114 del libro](img/cap08/fig-8-114.png){ align=right width="160" loading="lazy" }](img/cap08/fig-8-114.png)

**8.69** — α = 0.2 Np/s; ω0 = 0.2 rad/s; caso = críticamente amortiguado; i(0+) = 2 A; di/dt(0+) = 3 A/s; i(∞) = 0 A; i(t) = $(2 + 3.4t)e^{-0.2t}$ A; i(20 s) = 1.282 A

RLC paralelo sin fuente, di/dt(0) = v(0)/L; comprobado con ngspice (problema-8-69.cir).

??? note "Desarrollo del problema 8.69"

    --8<-- "src/course/respuestas/cap08/desarrollo/problema_8_69.md"

??? example "Código del problema 8.69"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap08/problemas/problema_8_69.cir"
        ```

    === "Python"

        ```python title="problema_8_69.py"
        --8<-- "src/course/respuestas/cap08/problemas/problema_8_69.py"
        ```

    === "Octave"

        ```matlab title="problema_8_69.m"
        --8<-- "src/course/respuestas/cap08/problemas/problema_8_69.m"
        ```

</div>

<div class="problema" id="p8-70" markdown>

[![Figura 8.115 del libro](img/cap08/fig-8-115.png){ align=right width="160" loading="lazy" }](img/cap08/fig-8-115.png)

**8.70** — α = 1.917 Np/s; ω0 = 1.936 rad/s; ωd = 0.2764 rad/s; caso = subamortiguado; v(0+) = 0 V; dv/dt(0+) = 0 V/s; v(∞) = 8 V; v(t) = $8 - e^{-1.917t}(8\cos(0.2764t) + 55.48\sin(0.2764t))$ V

LTK en la rama RL y LCK en a: s² + 3.833s + 3.75 = 0; comprobado con ngspice (problema-8-70.cir).

??? note "Desarrollo del problema 8.70"

    --8<-- "src/course/respuestas/cap08/desarrollo/problema_8_70.md"

??? example "Código del problema 8.70"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap08/problemas/problema_8_70.cir"
        ```

    === "Python"

        ```python title="problema_8_70.py"
        --8<-- "src/course/respuestas/cap08/problemas/problema_8_70.py"
        ```

    === "Octave"

        ```matlab title="problema_8_70.m"
        --8<-- "src/course/respuestas/cap08/problemas/problema_8_70.m"
        ```

</div>

<div class="problema" id="p8-71" markdown>

[![Figura 8.116 del libro](img/cap08/fig-8-116.png){ align=right width="160" loading="lazy" }](img/cap08/fig-8-116.png)

**8.71** — α = 5.356 Np/s; ω0 = 1.581 rad/s; caso = sobreamortiguado; v(0+) = 60 V; dv/dt(0+) = −102.7 V/s; v(∞) = 30 V; v(t) = $30 + 20.67e^{-0.2387t} + 9.335e^{-10.47t}$ V

Estados vC e iL con vb eliminado por la LCK; v salta en 0+ porque las fuentes entran bruscamente; comprobado con ngspice (problema-8-71.cir).

??? note "Desarrollo del problema 8.71"

    --8<-- "src/course/respuestas/cap08/desarrollo/problema_8_71.md"

??? example "Código del problema 8.71"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap08/problemas/problema_8_71.cir"
        ```

    === "Python"

        ```python title="problema_8_71.py"
        --8<-- "src/course/respuestas/cap08/problemas/problema_8_71.py"
        ```

    === "Octave"

        ```matlab title="problema_8_71.m"
        --8<-- "src/course/respuestas/cap08/problemas/problema_8_71.m"
        ```

</div>

<div class="problema" id="p8-72" markdown>

[![Figura 8.117 del libro](img/cap08/fig-8-117.png){ align=right width="160" loading="lazy" }](img/cap08/fig-8-117.png)

**8.72** — α = 5002 Np/s; ω0 = 387.3 rad/s; caso = sobreamortiguado; i(0+) = 5 mA; di/dt(0+) = −25 mA/s; i(∞) = 0 mA; i(t) = $5.005e^{-15.02t} - 0.00502e^{-9990t}$ mA; i(0.2 s) = 0.2484 mA

Antes, el capacitor se carga a 10 V; después, alimenta 2 kΩ y la rama RL; comprobado con ngspice (problema-8-72.cir).

??? note "Desarrollo del problema 8.72"

    --8<-- "src/course/respuestas/cap08/desarrollo/problema_8_72.md"

??? example "Código del problema 8.72"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap08/problemas/problema_8_72.cir"
        ```

    === "Python"

        ```python title="problema_8_72.py"
        --8<-- "src/course/respuestas/cap08/problemas/problema_8_72.py"
        ```

    === "Octave"

        ```matlab title="problema_8_72.m"
        --8<-- "src/course/respuestas/cap08/problemas/problema_8_72.m"
        ```

</div>

<div class="problema" id="p8-73" markdown>

[![Figura 8.78 del libro](img/cap08/fig-8-78.png){ align=right width="160" loading="lazy" }](img/cap08/fig-8-78.png)

**8.73** — vo(t) = $e^{-0.25t}(24\cos(1.984t) + 3.024\sin(1.984t))$ V; vo en t = 1, 2, 3, 4 s = −5.354, −11.21, 10.26, 0.3741 V

La misma respuesta del 8.25; ngspice la reproduce (problema-8-73.cir).

??? note "Desarrollo del problema 8.73"

    --8<-- "src/course/respuestas/cap08/desarrollo/problema_8_73.md"

??? example "Código del problema 8.73"

    === "Python"

        ```python title="problema_8_73.py"
        --8<-- "src/course/respuestas/cap08/problemas/problema_8_73.py"
        ```

    === "Octave"

        ```matlab title="problema_8_73.m"
        --8<-- "src/course/respuestas/cap08/problemas/problema_8_73.m"
        ```

</div>

## Sección 8.10

<div class="problema" id="p8-74" markdown>

[![Figura 8.118 del libro](img/cap08/fig-8-118.png){ align=right width="160" loading="lazy" }](img/cap08/fig-8-118.png)

**8.74** — dual = 9 A del nodo 0 al 1, 0.5 Ω entre 1 y 0, 0.1667 Ω entre 1 y 2, 0.25 Ω entre 2 y 0, 1 Ω entre 2 y 3, −3 V con + en 3 y − en 0; v1 = i1 = 1.558 V o A; v2 = i2 = 0.5769 V o A; v3 = i3 = −3 V o A

Nodos del dual = mallas del original; 8v1 − 6v2 = 9 y −6v1 + 11v2 − v3 = 0 con v3 = −3. *Nota: El enunciado no formula una pregunta: se comprueba que el circuito redibujado es el dual del original y se resuelve. La fuente de 3 A va contra el sentido horario de su malla, de ahí la fuente dual de 3 V con + en la referencia.*

??? note "Desarrollo del problema 8.74"

    --8<-- "src/course/respuestas/cap08/desarrollo/problema_8_74.md"

??? example "Código del problema 8.74"

    === "Python"

        ```python title="problema_8_74.py"
        --8<-- "src/course/respuestas/cap08/problemas/problema_8_74.py"
        ```

    === "Octave"

        ```matlab title="problema_8_74.m"
        --8<-- "src/course/respuestas/cap08/problemas/problema_8_74.m"
        ```

</div>

<div class="problema" id="p8-75" markdown>

[![Figura 8.119 del libro](img/cap08/fig-8-119.png){ align=right width="160" loading="lazy" }](img/cap08/fig-8-119.png)

**8.75** — dual = 12 A del nodo 0 al 1, 0.1 Ω entre 1 y 3, 0.5 H entre 1 y 2, 0.25 Ω entre 2 y 0, 2 F entre 2 y 3, 24 A del nodo 3 al 0

Un nodo por malla (1 arriba a la izquierda, 2 abajo a la izquierda, 3 a la derecha) y uno de referencia por el exterior; cada elemento se reemplaza por su dual. *Nota: Las ecuaciones de nodos del dual coinciden con las de mallas del original (sentido horario).*

??? note "Desarrollo del problema 8.75"

    --8<-- "src/course/respuestas/cap08/desarrollo/problema_8_75.md"

??? example "Código del problema 8.75"

    === "Python"

        ```python title="problema_8_75.py"
        --8<-- "src/course/respuestas/cap08/problemas/problema_8_75.py"
        ```

    === "Octave"

        ```matlab title="problema_8_75.m"
        --8<-- "src/course/respuestas/cap08/problemas/problema_8_75.m"
        ```

</div>

<div class="problema" id="p8-76" markdown>

[![Figura 8.120 del libro](img/cap08/fig-8-120.png){ align=right width="160" loading="lazy" }](img/cap08/fig-8-120.png)

**8.76** — dual = 0.1 Ω entre 1 y 0, 0.05 Ω entre 1 y 2, 0.03333 Ω entre 2 y 0, 60 A del nodo 3 al 1, 120 A del nodo 2 al 4, 4 F entre 3 y 0, 1 H entre 3 y 4, −2 V con + en 4 y − en 0

Un nodo por malla (1 y 2 arriba, 3 y 4 abajo, de izquierda a derecha) y la referencia por el exterior; cada elemento se reemplaza por su dual. *Nota: La fuente de 2 A va contra el sentido horario de la malla 4: la fuente dual de 2 V tiene el + en la referencia.*

??? note "Desarrollo del problema 8.76"

    --8<-- "src/course/respuestas/cap08/desarrollo/problema_8_76.md"

??? example "Código del problema 8.76"

    === "Python"

        ```python title="problema_8_76.py"
        --8<-- "src/course/respuestas/cap08/problemas/problema_8_76.py"
        ```

    === "Octave"

        ```matlab title="problema_8_76.m"
        --8<-- "src/course/respuestas/cap08/problemas/problema_8_76.m"
        ```

</div>

<div class="problema" id="p8-77" markdown>

[![Figura 8.121 del libro](img/cap08/fig-8-121.png){ align=right width="160" loading="lazy" }](img/cap08/fig-8-121.png)

**8.77** — dual = 1 H entre 1 y 0, 0.25 F entre 1 y 2, 1 Ω entre 2 y 3, 0.5 Ω entre 3 y 4, 0.3333 Ω entre 3 y 0, 12 A del nodo 3 al 0, 5 V con + en 4 y − en 0

Mallas: 1 entre 1 F y 0.25 H, 2 entre 0.25 H y 1 Ω, 3 la central (1, 2 y 3 Ω, 12 V) y 4 entre 5 A y 2 Ω; la referencia es el exterior. *Nota: Los cruces rectos de la vertical del inductor con los cables del recuadro son uniones, así que 1 F, 0.25 H y 1 Ω quedan en paralelo entre el nodo de la izquierda y la referencia.*

??? note "Desarrollo del problema 8.77"

    --8<-- "src/course/respuestas/cap08/desarrollo/problema_8_77.md"

??? example "Código del problema 8.77"

    === "Python"

        ```python title="problema_8_77.py"
        --8<-- "src/course/respuestas/cap08/problemas/problema_8_77.py"
        ```

    === "Octave"

        ```matlab title="problema_8_77.m"
        --8<-- "src/course/respuestas/cap08/problemas/problema_8_77.m"
        ```

</div>

## Sección 8.11

<div class="problema" id="p8-78" markdown>

[![Figura 8.122 del libro](img/cap08/fig-8-122.png){ align=right width="160" loading="lazy" }](img/cap08/fig-8-122.png)

**8.78** — α = 5 Np/s; ω0 = 22.36 rad/s; ωd = 21.79 rad/s; caso = subamortiguado; v(0+) = 12 V; dv/dt(0+) = −120 V/s; v(∞) = 0 V; v(t) = $e^{-5t}(12\cos(21.79t) - 2.753\sin(21.79t))$ V; t primer pico = 0.1235 s; v en el pico = −6.473 V

RLC paralelo subamortiguado; el primer pico es el primer cero de dv/dt después de t = 0. *Nota: La tensión parte de su máximo (12 V) y el primer pico después de la maniobra es el negativo.*

??? note "Desarrollo del problema 8.78"

    --8<-- "src/course/respuestas/cap08/desarrollo/problema_8_78.md"

??? example "Código del problema 8.78"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap08/problemas/problema_8_78.cir"
        ```

    === "Python"

        ```python title="problema_8_78.py"
        --8<-- "src/course/respuestas/cap08/problemas/problema_8_78.py"
        ```

    === "Octave"

        ```matlab title="problema_8_78.m"
        --8<-- "src/course/respuestas/cap08/problemas/problema_8_78.m"
        ```

</div>

<div class="problema" id="p8-79" markdown>

[![Esquema del problema 8.79](img/cap08/esquema-problema-8-79.png){ align=right width="160" loading="lazy" }](img/cap08/esquema-problema-8-79.png)

**8.79** — C = 434 µF

α = ω0 en el RLC paralelo: C = L/(4R²). *Nota: La frecuencia de 60 Hz no interviene en la condición de amortiguamiento crítico.*

??? note "Desarrollo del problema 8.79"

    --8<-- "src/course/respuestas/cap08/desarrollo/problema_8_79.md"

??? example "Código del problema 8.79"

    === "Python"

        ```python title="problema_8_79.py"
        --8<-- "src/course/respuestas/cap08/problemas/problema_8_79.py"
        ```

    === "Octave"

        ```matlab title="problema_8_79.m"
        --8<-- "src/course/respuestas/cap08/problemas/problema_8_79.m"
        ```

</div>

## Mayor extensión

<div class="problema" id="p8-80" markdown>

[![Esquema del problema 8.80](img/cap08/esquema-problema-8-80.png){ align=right width="160" loading="lazy" }](img/cap08/esquema-problema-8-80.png)

**8.80** — L = 4.167 H; C = 12 nF

R/L = −(s1 + s2) y 1/(LC) = s1·s2 con s = −1/τ.

??? note "Desarrollo del problema 8.80"

    --8<-- "src/course/respuestas/cap08/desarrollo/problema_8_80.md"

??? example "Código del problema 8.80"

    === "Python"

        ```python title="problema_8_80.py"
        --8<-- "src/course/respuestas/cap08/problemas/problema_8_80.py"
        ```

    === "Octave"

        ```matlab title="problema_8_80.m"
        --8<-- "src/course/respuestas/cap08/problemas/problema_8_80.m"
        ```

</div>

<div class="problema" id="p8-81" markdown>

[![Esquema del problema 8.81](img/cap08/esquema-problema-8-81.png){ align=right width="160" loading="lazy" }](img/cap08/esquema-problema-8-81.png)

**8.81** — C = 625 µF; L = 2.533 µH

La envolvente e^(−αt) da α; ωd y α dan ω0.

??? note "Desarrollo del problema 8.81"

    --8<-- "src/course/respuestas/cap08/desarrollo/problema_8_81.md"

??? example "Código del problema 8.81"

    === "Python"

        ```python title="problema_8_81.py"
        --8<-- "src/course/respuestas/cap08/problemas/problema_8_81.py"
        ```

    === "Octave"

        ```matlab title="problema_8_81.m"
        --8<-- "src/course/respuestas/cap08/problemas/problema_8_81.m"
        ```

</div>

<div class="problema" id="p8-82" markdown>

[![Figura 8.123 del libro](img/cap08/fig-8-123.png){ align=right width="160" loading="lazy" }](img/cap08/fig-8-123.png)

**8.82** — α = 0.26 Np/s; ω0 = 0.1789 rad/s; caso = sobreamortiguado; v(0+) = 0 V; dv/dt(0+) = 2.4 V/s; v(∞) = 0 V; v(t) = $6.36e^{-0.07132t} - 6.36e^{-0.4487t}$ V

Dos capacitores y dos resistores: s² + 0.52s + 0.032 = 0, sobreamortiguado; v sube y vuelve a 0. *Nota: v0 = 60u(t) V se interpreta como C1 cargado a 60 V cuando la llave se cierra en t = 0 (la flecha gira hacia el contacto); C2 parte descargado.*

??? note "Desarrollo del problema 8.82"

    --8<-- "src/course/respuestas/cap08/desarrollo/problema_8_82.md"

??? example "Código del problema 8.82"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap08/problemas/problema_8_82.cir"
        ```

    === "Python"

        ```python title="problema_8_82.py"
        --8<-- "src/course/respuestas/cap08/problemas/problema_8_82.py"
        ```

    === "Octave"

        ```matlab title="problema_8_82.m"
        --8<-- "src/course/respuestas/cap08/problemas/problema_8_82.m"
        ```

</div>

<div class="problema" id="p8-83" markdown>

[![Figura 8.124 del libro](img/cap08/fig-8-124.png){ align=right width="160" loading="lazy" }](img/cap08/fig-8-124.png)

**8.83** — ecuación = $LC\frac{d^2v}{dt^2} + RC\frac{dv}{dt} + L\frac{di_D}{dt} + Ri_D + v = v_s$; con iD = f(v) = $LC\frac{d^2v}{dt^2} + \left(RC + Lf'(v)\right)\frac{dv}{dt} + Rf(v) + v = v_s$

LTK en el lazo de la fuente y LCK en el nodo v; di/dt = C·d²v/dt² + diD/dt.

??? note "Desarrollo del problema 8.83"

    --8<-- "src/course/respuestas/cap08/desarrollo/problema_8_83.md"

??? example "Código del problema 8.83"

    === "Python"

        ```python title="problema_8_83.py"
        --8<-- "src/course/respuestas/cap08/problemas/problema_8_83.py"
        ```

    === "Octave"

        ```matlab title="problema_8_83.m"
        --8<-- "src/course/respuestas/cap08/problemas/problema_8_83.m"
        ```

</div>
