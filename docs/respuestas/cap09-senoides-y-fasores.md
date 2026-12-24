# Respuestas del capítulo 9: Senoides y fasores

Respuestas de todos los problemas de fin de capítulo, calculadas con las soluciones de
`src/course/respuestas/cap09/soluciones_cap09.py` y verificadas por sus pruebas.
No provienen del apéndice de respuestas del libro.
Las magnitudes van en unidades del SI y los fasores en forma polar (módulo∠ángulo).
La caja «Código del problema» de cada problema trae su planteo en ngspice (si tiene un circuito), Python
y Octave: tres programas sueltos, que se pueden copiar y correr por separado, y que las pruebas comparan
con estas respuestas.
Los problemas desarrollados tienen además la caja «Desarrollo del problema», con el planteo, las
ecuaciones, la solución y su verificación.

## Sección 9.2

<div class="problema" id="p9-1" markdown>

**9.1** — a) Vm = 50 V; b) T = 0.2094 s; c) f = 4.775 Hz; d) v(10 ms) = 44.48 V

T = 2π/ω, f = 1/T; en t = 10 ms el argumento es 0.3 rad + 10° = 27.19°.

??? note "Desarrollo del problema 9.1"

    --8<-- "src/course/respuestas/cap09/desarrollo/problema_9_1.md"

??? example "Código del problema 9.1"

    === "Python"

        ```python title="problema_9_1.py"
        --8<-- "src/course/respuestas/cap09/problemas/problema_9_1.py"
        ```

    === "Octave"

        ```matlab title="problema_9_1.m"
        --8<-- "src/course/respuestas/cap09/problemas/problema_9_1.m"
        ```

</div>

<div class="problema" id="p9-2" markdown>

**9.2** — a) Im = 8 A; b) ω = 1571 rad/s; c) f = 250 Hz; d) is(2 ms) = −7.25 A

f = ω/2π; en t = 2 ms el argumento es π rad − 25° = 155°.

??? note "Desarrollo del problema 9.2"

    --8<-- "src/course/respuestas/cap09/desarrollo/problema_9_2.md"

??? example "Código del problema 9.2"

    === "Python"

        ```python title="problema_9_2.py"
        --8<-- "src/course/respuestas/cap09/problemas/problema_9_2.py"
        ```

    === "Octave"

        ```matlab title="problema_9_2.m"
        --8<-- "src/course/respuestas/cap09/problemas/problema_9_2.m"
        ```

</div>

<div class="problema" id="p9-3" markdown>

**9.3** — a) f(t) = $4\cos(\omega t - 120^\circ)$; b) f(t) = $2\cos(6t + 90^\circ)$; c) f(t) = $10\cos(\omega t + 110^\circ)$

sen x = cos(x − 90°); un signo menos suma o resta 180° a la fase.

??? note "Desarrollo del problema 9.3"

    --8<-- "src/course/respuestas/cap09/desarrollo/problema_9_3.md"

??? example "Código del problema 9.3"

    === "Python"

        ```python title="problema_9_3.py"
        --8<-- "src/course/respuestas/cap09/problemas/problema_9_3.py"
        ```

    === "Octave"

        ```matlab title="problema_9_3.m"
        --8<-- "src/course/respuestas/cap09/problemas/problema_9_3.m"
        ```

</div>

<div class="problema" id="p9-4" markdown>

**9.4** — a) v = $8\sin(7t + 105^\circ)$ V; b) i = $10\cos(3t + 5^\circ)$ A

cos x = sen(x + 90°); −sen x = cos(x + 90°).

??? note "Desarrollo del problema 9.4"

    --8<-- "src/course/respuestas/cap09/desarrollo/problema_9_4.md"

??? example "Código del problema 9.4"

    === "Python"

        ```python title="problema_9_4.py"
        --8<-- "src/course/respuestas/cap09/problemas/problema_9_4.py"
        ```

    === "Octave"

        ```matlab title="problema_9_4.m"
        --8<-- "src/course/respuestas/cap09/problemas/problema_9_4.m"
        ```

</div>

<div class="problema" id="p9-5" markdown>

**9.5** — v1 = $20\cos(\omega t - 30^\circ)$ V; relación = v1 se atrasa de v2; desfase = 20°

Se expresa v1 en coseno (60° − 90° = −30°) y se restan las fases.

??? note "Desarrollo del problema 9.5"

    --8<-- "src/course/respuestas/cap09/desarrollo/problema_9_5.md"

??? example "Código del problema 9.5"

    === "Python"

        ```python title="problema_9_5.py"
        --8<-- "src/course/respuestas/cap09/problemas/problema_9_5.py"
        ```

    === "Octave"

        ```matlab title="problema_9_5.m"
        --8<-- "src/course/respuestas/cap09/problemas/problema_9_5.m"
        ```

</div>

<div class="problema" id="p9-6" markdown>

**9.6** — a) relación = i se adelanta a v; a) desfase = 20°; b) relación = v2 se adelanta a v1; b) desfase = 170°; c) x(t) = $13.93\cos(2t - 21.04^\circ)$; c) relación = y se adelanta a x; c) desfase = 9.238°

Todas en coseno con amplitud positiva; el desfase es la diferencia de fases en (−180°, 180°]. *Nota: En b) −20 cos 377t = 20 cos(377t + 180°); se informa el desfase menor que 180°, así que v2 adelanta 170° (lo mismo que atrasarse 190°).*

??? note "Desarrollo del problema 9.6"

    --8<-- "src/course/respuestas/cap09/desarrollo/problema_9_6.md"

??? example "Código del problema 9.6"

    === "Python"

        ```python title="problema_9_6.py"
        --8<-- "src/course/respuestas/cap09/problemas/problema_9_6.py"
        ```

    === "Octave"

        ```matlab title="problema_9_6.m"
        --8<-- "src/course/respuestas/cap09/problemas/problema_9_6.m"
        ```

</div>

## Sección 9.3

<div class="problema" id="p9-7" markdown>

**9.7** — f(φ) = $e^{j\phi}$

f(0) = 1 y df/dφ = j·f, la ecuación de e^(jφ); se confirma numéricamente con la serie de Taylor.

??? note "Desarrollo del problema 9.7"

    --8<-- "src/course/respuestas/cap09/desarrollo/problema_9_7.md"

??? example "Código del problema 9.7"

    === "Python"

        ```python title="problema_9_7.py"
        --8<-- "src/course/respuestas/cap09/problemas/problema_9_7.py"
        ```

    === "Octave"

        ```matlab title="problema_9_7.m"
        --8<-- "src/course/respuestas/cap09/problemas/problema_9_7.m"
        ```

</div>

<div class="problema" id="p9-8" markdown>

**9.8** — a) z = −0.4243 + j4.97; b) z = 0.415 − j0.6283; c) z = 109.3 − j31.07

Polar a rectangular con cos y sen; producto y cociente en polar, suma en rectangular.

??? note "Desarrollo del problema 9.8"

    --8<-- "src/course/respuestas/cap09/desarrollo/problema_9_8.md"

??? example "Código del problema 9.8"

    === "Python"

        ```python title="problema_9_8.py"
        --8<-- "src/course/respuestas/cap09/problemas/problema_9_8.py"
        ```

    === "Octave"

        ```matlab title="problema_9_8.m"
        --8<-- "src/course/respuestas/cap09/problemas/problema_9_8.m"
        ```

</div>

<div class="problema" id="p9-9" markdown>

**9.9** — a) z = 50.84∠−15.56°; b) z = 60.02∠−110.96°

Sumas en rectangular; productos y cocientes multiplicando módulos y sumando ángulos.

??? note "Desarrollo del problema 9.9"

    --8<-- "src/course/respuestas/cap09/desarrollo/problema_9_9.md"

??? example "Código del problema 9.9"

    === "Python"

        ```python title="problema_9_9.py"
        --8<-- "src/course/respuestas/cap09/problemas/problema_9_9.py"
        ```

    === "Octave"

        ```matlab title="problema_9_9.m"
        --8<-- "src/course/respuestas/cap09/problemas/problema_9_9.m"
        ```

</div>

<div class="problema" id="p9-10" markdown>

**9.10** — a) z = 22.6∠−61.86°; b) z = 12.5∠36.87°

Suma en forma rectangular; producto y cociente en forma polar.

??? note "Desarrollo del problema 9.10"

    --8<-- "src/course/respuestas/cap09/desarrollo/problema_9_10.md"

??? example "Código del problema 9.10"

    === "Python"

        ```python title="problema_9_10.py"
        --8<-- "src/course/respuestas/cap09/problemas/problema_9_10.py"
        ```

    === "Octave"

        ```matlab title="problema_9_10.m"
        --8<-- "src/course/respuestas/cap09/problemas/problema_9_10.m"
        ```

</div>

<div class="problema" id="p9-11" markdown>

**9.11** — a) V = 21∠−15.00° V; b) I = 8∠160.00° mA; c) V = 120∠−140.00° V; d) I = 60∠−170.00° mA

Cada señal en la forma Am cos(ωt + φ) con Am > 0; el fasor es Am∠φ.

??? note "Desarrollo del problema 9.11"

    --8<-- "src/course/respuestas/cap09/desarrollo/problema_9_11.md"

??? example "Código del problema 9.11"

    === "Python"

        ```python title="problema_9_11.py"
        --8<-- "src/course/respuestas/cap09/problemas/problema_9_11.py"
        ```

    === "Octave"

        ```matlab title="problema_9_11.m"
        --8<-- "src/course/respuestas/cap09/problemas/problema_9_11.m"
        ```

</div>

<div class="problema" id="p9-12" markdown>

**9.12** — a) z = 118.3∠−39.45°; b) z = 10.45∠−104.02°; c) z = 1.849∠−39.45°

Suma y resta en rectangular; el conjugado cambia el signo del ángulo.

??? note "Desarrollo del problema 9.12"

    --8<-- "src/course/respuestas/cap09/desarrollo/problema_9_12.md"

??? example "Código del problema 9.12"

    === "Python"

        ```python title="problema_9_12.py"
        --8<-- "src/course/respuestas/cap09/problemas/problema_9_12.py"
        ```

    === "Octave"

        ```matlab title="problema_9_12.m"
        --8<-- "src/course/respuestas/cap09/problemas/problema_9_12.m"
        ```

</div>

<div class="problema" id="p9-13" markdown>

**9.13** — a) z = 1.284∠173.20°; b) z = −2.083; c) z = 37.7∠21.80°

Álgebra de complejos; el determinante 2×2 es ad − bc. *Nota: En b) −6∠50° es 6∠−130°: el signo menos suma 180° al ángulo.*

??? note "Desarrollo del problema 9.13"

    --8<-- "src/course/respuestas/cap09/desarrollo/problema_9_13.md"

??? example "Código del problema 9.13"

    === "Python"

        ```python title="problema_9_13.py"
        --8<-- "src/course/respuestas/cap09/problemas/problema_9_13.py"
        ```

    === "Octave"

        ```matlab title="problema_9_13.m"
        --8<-- "src/course/respuestas/cap09/problemas/problema_9_13.m"
        ```

</div>

<div class="problema" id="p9-14" markdown>

**9.14** — a) z = 0.7788∠169.71°; b) z = 11.71∠−99.44°; c) z = 338.4∠8.22°

Álgebra de complejos en rectangular y polar. *Nota: En c) se toma la raíz principal (la de ángulo en (−90°, 90°]); la otra raíz cambia el signo.*

??? note "Desarrollo del problema 9.14"

    --8<-- "src/course/respuestas/cap09/desarrollo/problema_9_14.md"

??? example "Código del problema 9.14"

    === "Python"

        ```python title="problema_9_14.py"
        --8<-- "src/course/respuestas/cap09/problemas/problema_9_14.py"
        ```

    === "Octave"

        ```matlab title="problema_9_14.m"
        --8<-- "src/course/respuestas/cap09/problemas/problema_9_14.m"
        ```

</div>

<div class="problema" id="p9-15" markdown>

**9.15** — a) z = 12.53∠−118.61°; b) z = 121.1∠2.09°; c) z = −1

Determinante 2×2 como ad − bc; el 3×3 por cofactores de la primera fila.

??? note "Desarrollo del problema 9.15"

    --8<-- "src/course/respuestas/cap09/desarrollo/problema_9_15.md"

??? example "Código del problema 9.15"

    === "Python"

        ```python title="problema_9_15.py"
        --8<-- "src/course/respuestas/cap09/problemas/problema_9_15.py"
        ```

    === "Octave"

        ```matlab title="problema_9_15.m"
        --8<-- "src/course/respuestas/cap09/problemas/problema_9_15.m"
        ```

</div>

<div class="problema" id="p9-16" markdown>

**9.16** — a) fasor = 10∠−105.00°; b) fasor = 5∠−100.00°; c) fasor = 5∠−36.87°

Coseno con amplitud positiva; en c) 4 cos 2t ↔ 4 y 3 sen 2t ↔ −j3, y se suman.

??? note "Desarrollo del problema 9.16"

    --8<-- "src/course/respuestas/cap09/desarrollo/problema_9_16.md"

??? example "Código del problema 9.16"

    === "Python"

        ```python title="problema_9_16.py"
        --8<-- "src/course/respuestas/cap09/problemas/problema_9_16.py"
        ```

    === "Octave"

        ```matlab title="problema_9_16.m"
        --8<-- "src/course/respuestas/cap09/problemas/problema_9_16.m"
        ```

</div>

<div class="problema" id="p9-17" markdown>

**9.17** — V = 15.62∠−9.81° V; v(t) = $15.62\cos(50t - 9.806^\circ)$ V

Suma de fasores 10∠−60° + 12∠30° (están en cuadratura).

??? note "Desarrollo del problema 9.17"

    --8<-- "src/course/respuestas/cap09/desarrollo/problema_9_17.md"

??? example "Código del problema 9.17"

    === "Python"

        ```python title="problema_9_17.py"
        --8<-- "src/course/respuestas/cap09/problemas/problema_9_17.py"
        ```

    === "Octave"

        ```matlab title="problema_9_17.m"
        --8<-- "src/course/respuestas/cap09/problemas/problema_9_17.m"
        ```

</div>

<div class="problema" id="p9-18" markdown>

**9.18** — a) v1(t) = $60\cos(t + 15^\circ)$ V; b) v2(t) = $10\cos(40t + 53.13^\circ)$ V; c) i1(t) = $2.8\cos(377t - 60^\circ)$ A; d) i2(t) = $1.3\cos(1000t - 112.6^\circ)$ A

Cada fasor en forma polar Am∠φ da Am cos(ωt + φ).

??? note "Desarrollo del problema 9.18"

    --8<-- "src/course/respuestas/cap09/desarrollo/problema_9_18.md"

??? example "Código del problema 9.18"

    === "Python"

        ```python title="problema_9_18.py"
        --8<-- "src/course/respuestas/cap09/problemas/problema_9_18.py"
        ```

    === "Octave"

        ```matlab title="problema_9_18.m"
        --8<-- "src/course/respuestas/cap09/problemas/problema_9_18.m"
        ```

</div>

<div class="problema" id="p9-19" markdown>

**9.19** — a) f(t) = $3.319\cos(20t + 114.5^\circ)$; b) f(t) = $64.78\cos(50t - 70.89^\circ)$; c) f(t) = $9.441\cos(400t - 44.7^\circ)$

Cada término a fasor (sen x = cos(x − 90°)), suma de complejos y vuelta al tiempo.

??? note "Desarrollo del problema 9.19"

    --8<-- "src/course/respuestas/cap09/desarrollo/problema_9_19.md"

??? example "Código del problema 9.19"

    === "Python"

        ```python title="problema_9_19.py"
        --8<-- "src/course/respuestas/cap09/problemas/problema_9_19.py"
        ```

    === "Octave"

        ```matlab title="problema_9_19.m"
        --8<-- "src/course/respuestas/cap09/problemas/problema_9_19.m"
        ```

</div>

<div class="problema" id="p9-20" markdown>

**9.20** — Z = 2.5∠90.00° Ω

Z = V/I = 10∠110°/4∠20°: una reactancia inductiva pura, j2.5 Ω.

??? note "Desarrollo del problema 9.20"

    --8<-- "src/course/respuestas/cap09/desarrollo/problema_9_20.md"

??? example "Código del problema 9.20"

    === "Python"

        ```python title="problema_9_20.py"
        --8<-- "src/course/respuestas/cap09/problemas/problema_9_20.py"
        ```

    === "Octave"

        ```matlab title="problema_9_20.m"
        --8<-- "src/course/respuestas/cap09/problemas/problema_9_20.m"
        ```

</div>

<div class="problema" id="p9-21" markdown>

**9.21** — a) f(t) = $8.324\cos(2t + 34.86^\circ)$; b) g(t) = $5.565\cos(t - 62.48^\circ)$; c) h(t) = $1.25 + 1.275\cos(40t - 168.7^\circ)$

Suma de fasores; integrar es dividir el fasor por jω. *Nota: En c) la integral parte de 0, así que se suma la constante que anula h(0): h(t) = 1.25 − 1.25 cos 40t + 0.25 sen 40t.*

??? note "Desarrollo del problema 9.21"

    --8<-- "src/course/respuestas/cap09/desarrollo/problema_9_21.md"

??? example "Código del problema 9.21"

    === "Python"

        ```python title="problema_9_21.py"
        --8<-- "src/course/respuestas/cap09/problemas/problema_9_21.py"
        ```

    === "Octave"

        ```matlab title="problema_9_21.m"
        --8<-- "src/course/respuestas/cap09/problemas/problema_9_21.m"
        ```

</div>

<div class="problema" id="p9-22" markdown>

**9.22** — fasor = 454.4∠33.89° V; resultado = $454.4\cos(5t + 33.89^\circ)$ V

Derivar es multiplicar por jω y la integral es dividir por jω: V(10 + j20 + j0.4).

??? note "Desarrollo del problema 9.22"

    --8<-- "src/course/respuestas/cap09/desarrollo/problema_9_22.md"

??? example "Código del problema 9.22"

    === "Python"

        ```python title="problema_9_22.py"
        --8<-- "src/course/respuestas/cap09/problemas/problema_9_22.py"
        ```

    === "Octave"

        ```matlab title="problema_9_22.m"
        --8<-- "src/course/respuestas/cap09/problemas/problema_9_22.m"
        ```

</div>

<div class="problema" id="p9-23" markdown>

**9.23** — a) v = $43.59\cos(\omega t - 6.587^\circ)$ V; b) i = $18.03\cos(\omega t + 78.69^\circ)$ A

Suma de fasores; sen(ωt + 45°) tiene fasor 1∠−45°.

??? note "Desarrollo del problema 9.23"

    --8<-- "src/course/respuestas/cap09/desarrollo/problema_9_23.md"

??? example "Código del problema 9.23"

    === "Python"

        ```python title="problema_9_23.py"
        --8<-- "src/course/respuestas/cap09/problemas/problema_9_23.py"
        ```

    === "Octave"

        ```matlab title="problema_9_23.m"
        --8<-- "src/course/respuestas/cap09/problemas/problema_9_23.m"
        ```

</div>

<div class="problema" id="p9-24" markdown>

**9.24** — a) v(t) = $7.071\cos(t + 45^\circ)$ V; b) v(t) = $3.43\cos(4t - 111^\circ)$ V

Con fasores la ecuación queda V(jω + 5 + 4/jω) = fuente; se despeja V. *Nota: Se busca la respuesta de estado estable (sin la parte transitoria ni constantes de integración).*

??? note "Desarrollo del problema 9.24"

    --8<-- "src/course/respuestas/cap09/desarrollo/problema_9_24.md"

??? example "Código del problema 9.24"

    === "Python"

        ```python title="problema_9_24.py"
        --8<-- "src/course/respuestas/cap09/problemas/problema_9_24.py"
        ```

    === "Octave"

        ```matlab title="problema_9_24.m"
        --8<-- "src/course/respuestas/cap09/problemas/problema_9_24.m"
        ```

</div>

<div class="problema" id="p9-25" markdown>

**9.25** — a) i(t) = $0.8\cos(2t - 98.13^\circ)$ A; b) i(t) = $0.7454\cos(5t - 4.565^\circ)$ A

I = fuente/(coeficientes con d/dt → jω y ∫ → 1/jω). *Nota: Respuesta de estado estable.*

??? note "Desarrollo del problema 9.25"

    --8<-- "src/course/respuestas/cap09/desarrollo/problema_9_25.md"

??? example "Código del problema 9.25"

    === "Python"

        ```python title="problema_9_25.py"
        --8<-- "src/course/respuestas/cap09/problemas/problema_9_25.py"
        ```

    === "Octave"

        ```matlab title="problema_9_25.m"
        --8<-- "src/course/respuestas/cap09/problemas/problema_9_25.m"
        ```

</div>

<div class="problema" id="p9-26" markdown>

**9.26** — I = 0.4∠−36.87° A; i(t) = $0.4\cos(2t - 36.87^\circ)$ A

I(j2 + 2 + 1/j2) = 1, es decir I = 1/(2 + j1.5).

??? note "Desarrollo del problema 9.26"

    --8<-- "src/course/respuestas/cap09/desarrollo/problema_9_26.md"

??? example "Código del problema 9.26"

    === "Python"

        ```python title="problema_9_26.py"
        --8<-- "src/course/respuestas/cap09/problemas/problema_9_26.py"
        ```

    === "Octave"

        ```matlab title="problema_9_26.m"
        --8<-- "src/course/respuestas/cap09/problemas/problema_9_26.m"
        ```

</div>

<div class="problema" id="p9-27" markdown>

**9.27** — V = 0.2894∠−92.44° V; v(t) = $0.2894\cos(377t - 92.44^\circ)$ V

V(j377 + 50 + 100/j377) = 110∠−10°.

??? note "Desarrollo del problema 9.27"

    --8<-- "src/course/respuestas/cap09/desarrollo/problema_9_27.md"

??? example "Código del problema 9.27"

    === "Python"

        ```python title="problema_9_27.py"
        --8<-- "src/course/respuestas/cap09/problemas/problema_9_27.py"
        ```

    === "Octave"

        ```matlab title="problema_9_27.m"
        --8<-- "src/course/respuestas/cap09/problemas/problema_9_27.m"
        ```

</div>

## Sección 9.4

<div class="problema" id="p9-28" markdown>

**9.28** — i(t) = $13.75\cos(377t)$ A

Ley de Ohm: en un resistor la corriente está en fase con la tensión.

??? note "Desarrollo del problema 9.28"

    --8<-- "src/course/respuestas/cap09/desarrollo/problema_9_28.md"

??? example "Código del problema 9.28"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap09/problemas/problema_9_28.cir"
        ```

    === "Python"

        ```python title="problema_9_28.py"
        --8<-- "src/course/respuestas/cap09/problemas/problema_9_28.py"
        ```

    === "Octave"

        ```matlab title="problema_9_28.m"
        --8<-- "src/course/respuestas/cap09/problemas/problema_9_28.m"
        ```

</div>

<div class="problema" id="p9-29" markdown>

**9.29** — V = 2∠−155.00° V; v(t) = $2\cos(10^{6}t - 155^\circ)$ V

V = I/(jωC) con I = 4∠−65° A y ωC = 2 S: la tensión se atrasa 90° de la corriente.

??? note "Desarrollo del problema 9.29"

    --8<-- "src/course/respuestas/cap09/desarrollo/problema_9_29.md"

??? example "Código del problema 9.29"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap09/problemas/problema_9_29.cir"
        ```

    === "Python"

        ```python title="problema_9_29.py"
        --8<-- "src/course/respuestas/cap09/problemas/problema_9_29.py"
        ```

    === "Octave"

        ```matlab title="problema_9_29.m"
        --8<-- "src/course/respuestas/cap09/problemas/problema_9_29.m"
        ```

</div>

<div class="problema" id="p9-30" markdown>

[![Esquema del problema 9.30](img/cap09/esquema-problema-9-30.png){ align=right width="160" loading="lazy" }](img/cap09/esquema-problema-9-30.png)

**9.30** — IR = 2.5∠20.00° mA; iR(t) = $2.5\cos(60t + 20^\circ)$ mA; IC = 0.3∠110.00° A; iC(t) = $0.3\cos(60t + 110^\circ)$ A

Cada rama ve toda la tensión: IR = V/R e IC = jωC·V.

??? note "Desarrollo del problema 9.30"

    --8<-- "src/course/respuestas/cap09/desarrollo/problema_9_30.md"

??? example "Código del problema 9.30"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap09/problemas/problema_9_30.cir"
        ```

    === "Python"

        ```python title="problema_9_30.py"
        --8<-- "src/course/respuestas/cap09/problemas/problema_9_30.py"
        ```

    === "Octave"

        ```matlab title="problema_9_30.m"
        --8<-- "src/course/respuestas/cap09/problemas/problema_9_30.m"
        ```

</div>

<div class="problema" id="p9-31" markdown>

[![Esquema del problema 9.31](img/cap09/esquema-problema-9-31.png){ align=right width="160" loading="lazy" }](img/cap09/esquema-problema-9-31.png)

**9.31** — Z = 127.7∠−51.21° Ω; I = 0.07832∠51.21° A; i(t) = $0.07832\cos(2t + 51.21^\circ)$ A

Z = R + jωL + 1/(jωC) = 80 + j0.48 − j100 Ω; I = V/Z.

??? note "Desarrollo del problema 9.31"

    --8<-- "src/course/respuestas/cap09/desarrollo/problema_9_31.md"

??? example "Código del problema 9.31"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap09/problemas/problema_9_31.cir"
        ```

    === "Python"

        ```python title="problema_9_31.py"
        --8<-- "src/course/respuestas/cap09/problemas/problema_9_31.py"
        ```

    === "Octave"

        ```matlab title="problema_9_31.m"
        --8<-- "src/course/respuestas/cap09/problemas/problema_9_31.m"
        ```

</div>

<div class="problema" id="p9-32" markdown>

[![Figura 9.40 del libro](img/cap09/fig-9-40.png){ align=right width="160" loading="lazy" }](img/cap09/fig-9-40.png)

**9.32** — IL = 15.62∠−38.66° A

Ley de Ohm fasorial: IL = V/Z.

??? note "Desarrollo del problema 9.32"

    --8<-- "src/course/respuestas/cap09/desarrollo/problema_9_32.md"

??? example "Código del problema 9.32"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap09/problemas/problema_9_32.cir"
        ```

    === "Python"

        ```python title="problema_9_32.py"
        --8<-- "src/course/respuestas/cap09/problemas/problema_9_32.py"
        ```

    === "Octave"

        ```matlab title="problema_9_32.m"
        --8<-- "src/course/respuestas/cap09/problemas/problema_9_32.m"
        ```

</div>

<div class="problema" id="p9-33" markdown>

[![Esquema del problema 9.33](img/cap09/esquema-problema-9-33.png){ align=right width="160" loading="lazy" }](img/cap09/esquema-problema-9-33.png)

**9.33** — VL = 69.82 V

VR y VL están en cuadratura, así que sus módulos cumplen V² = VR² + VL². *Nota: Los 110 V y 85 V son módulos (lecturas de voltímetro), así que no se restan: 110 − 85 = 25 V sería un error.*

??? note "Desarrollo del problema 9.33"

    --8<-- "src/course/respuestas/cap09/desarrollo/problema_9_33.md"

??? example "Código del problema 9.33"

    === "Python"

        ```python title="problema_9_33.py"
        --8<-- "src/course/respuestas/cap09/problemas/problema_9_33.py"
        ```

    === "Octave"

        ```matlab title="problema_9_33.m"
        --8<-- "src/course/respuestas/cap09/problemas/problema_9_33.m"
        ```

</div>

<div class="problema" id="p9-34" markdown>

[![Figura 9.41 del libro](img/cap09/fig-9-41.png){ align=right width="160" loading="lazy" }](img/cap09/fig-9-41.png)

**9.34** — ω = 100 rad/s

vo es la tensión de la rama LC serie: es nula cuando jωL + 1/(jωC) = 0, ω = 1/√(LC).

??? note "Desarrollo del problema 9.34"

    --8<-- "src/course/respuestas/cap09/desarrollo/problema_9_34.md"

??? example "Código del problema 9.34"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap09/problemas/problema_9_34.cir"
        ```

    === "Python"

        ```python title="problema_9_34.py"
        --8<-- "src/course/respuestas/cap09/problemas/problema_9_34.py"
        ```

    === "Octave"

        ```matlab title="problema_9_34.m"
        --8<-- "src/course/respuestas/cap09/problemas/problema_9_34.m"
        ```

</div>

## Sección 9.5

<div class="problema" id="p9-35" markdown>

[![Figura 9.42 del libro](img/cap09/fig-9-42.png){ align=right width="160" loading="lazy" }](img/cap09/fig-9-42.png)

**9.35** — I = 4.789∠−16.70° A; i(t) = $4.789\cos(200t - 16.7^\circ)$ A

Z = 10 − j1 + j4 Ω; I = Vs/Z.

??? note "Desarrollo del problema 9.35"

    --8<-- "src/course/respuestas/cap09/desarrollo/problema_9_35.md"

??? example "Código del problema 9.35"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap09/problemas/problema_9_35.cir"
        ```

    === "Python"

        ```python title="problema_9_35.py"
        --8<-- "src/course/respuestas/cap09/problemas/problema_9_35.py"
        ```

    === "Octave"

        ```matlab title="problema_9_35.m"
        --8<-- "src/course/respuestas/cap09/problemas/problema_9_35.m"
        ```

</div>

<div class="problema" id="p9-36" markdown>

[![Figura 9.43 del libro](img/cap09/fig-9-43.png){ align=right width="160" loading="lazy" }](img/cap09/fig-9-43.png)

**9.36** — I = 26.6∠−3.90° mA; i(t) = $26.6\cos(200t - 3.896^\circ)$ mA

Reducción serie-paralelo: Z = 2k + 1k ∥ (j20 + (−j500 ∥ 1k)) Ω; I = Vs/Z.

??? note "Desarrollo del problema 9.36"

    --8<-- "src/course/respuestas/cap09/desarrollo/problema_9_36.md"

??? example "Código del problema 9.36"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap09/problemas/problema_9_36.cir"
        ```

    === "Python"

        ```python title="problema_9_36.py"
        --8<-- "src/course/respuestas/cap09/problemas/problema_9_36.py"
        ```

    === "Octave"

        ```matlab title="problema_9_36.m"
        --8<-- "src/course/respuestas/cap09/problemas/problema_9_36.m"
        ```

</div>

<div class="problema" id="p9-37" markdown>

[![Figura 9.44 del libro](img/cap09/fig-9-44.png){ align=right width="160" loading="lazy" }](img/cap09/fig-9-44.png)

**9.37** — Y = 0.2512∠−5.71° S

Las admitancias en paralelo se suman: 0.25 − j0.125 + j0.1 S.

??? note "Desarrollo del problema 9.37"

    --8<-- "src/course/respuestas/cap09/desarrollo/problema_9_37.md"

??? example "Código del problema 9.37"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap09/problemas/problema_9_37.cir"
        ```

    === "Python"

        ```python title="problema_9_37.py"
        --8<-- "src/course/respuestas/cap09/problemas/problema_9_37.py"
        ```

    === "Octave"

        ```matlab title="problema_9_37.m"
        --8<-- "src/course/respuestas/cap09/problemas/problema_9_37.m"
        ```

</div>

<div class="problema" id="p9-38" markdown>

[![Figura 9.45 del libro](img/cap09/fig-9-45.png){ align=right width="160" loading="lazy" }](img/cap09/fig-9-45.png)

**9.38** — a) i(t) = $4.472\cos(3t - 18.43^\circ)$ A; a) v(t) = $17.89\cos(3t - 18.43^\circ)$ V; b) i(t) = $10\cos(4t + 36.87^\circ)$ A; b) v(t) = $41.6\cos(4t + 33.69^\circ)$ V

a) V = Is·(4 ∥ −j2) e i = V/4; b) cada rama ve toda la fuente: i = 50/(4 − j3), v por divisor.

??? note "Desarrollo del problema 9.38"

    --8<-- "src/course/respuestas/cap09/desarrollo/problema_9_38.md"

??? example "Código del problema 9.38"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap09/problemas/problema_9_38.cir"
        ```

    === "Python"

        ```python title="problema_9_38.py"
        --8<-- "src/course/respuestas/cap09/problemas/problema_9_38.py"
        ```

    === "Octave"

        ```matlab title="problema_9_38.m"
        --8<-- "src/course/respuestas/cap09/problemas/problema_9_38.m"
        ```

</div>

<div class="problema" id="p9-39" markdown>

[![Figura 9.46 del libro](img/cap09/fig-9-46.png){ align=right width="160" loading="lazy" }](img/cap09/fig-9-46.png)

**9.39** — Zeq = 28.95∠71.60° Ω; I = 0.4145∠−71.60° A

Zeq = 4 + j20 + 16 ∥ j11 Ω; I = V/Zeq.

??? note "Desarrollo del problema 9.39"

    --8<-- "src/course/respuestas/cap09/desarrollo/problema_9_39.md"

??? example "Código del problema 9.39"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap09/problemas/problema_9_39.cir"
        ```

    === "Python"

        ```python title="problema_9_39.py"
        --8<-- "src/course/respuestas/cap09/problemas/problema_9_39.py"
        ```

    === "Octave"

        ```matlab title="problema_9_39.m"
        --8<-- "src/course/respuestas/cap09/problemas/problema_9_39.m"
        ```

</div>

<div class="problema" id="p9-40" markdown>

[![Figura 9.47 del libro](img/cap09/fig-9-47.png){ align=right width="160" loading="lazy" }](img/cap09/fig-9-47.png)

**9.40** — a) io(t) = $1.872\cos(t - 22.05^\circ)$ A; b) io(t) = $0.89\cos(5t - 69.15^\circ)$ A; c) io(t) = $0.4417\cos(10t - 83.66^\circ)$ A

Z(ω) = jω + 2 ∥ 1/(j0.05ω) para cada ω; io = 4/Z.

??? note "Desarrollo del problema 9.40"

    --8<-- "src/course/respuestas/cap09/desarrollo/problema_9_40.md"

??? example "Código del problema 9.40"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap09/problemas/problema_9_40.cir"
        ```

    === "Python"

        ```python title="problema_9_40.py"
        --8<-- "src/course/respuestas/cap09/problemas/problema_9_40.py"
        ```

    === "Octave"

        ```matlab title="problema_9_40.m"
        --8<-- "src/course/respuestas/cap09/problemas/problema_9_40.m"
        ```

</div>

<div class="problema" id="p9-41" markdown>

[![Figura 9.48 del libro](img/cap09/fig-9-48.png){ align=right width="160" loading="lazy" }](img/cap09/fig-9-48.png)

**9.41** — V = 6.325∠−18.43° V; v(t) = $6.325\cos(t - 18.43^\circ)$ V

Divisor de tensión entre 1 Ω y (1 + j) ∥ (−j) Ω.

??? note "Desarrollo del problema 9.41"

    --8<-- "src/course/respuestas/cap09/desarrollo/problema_9_41.md"

??? example "Código del problema 9.41"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap09/problemas/problema_9_41.cir"
        ```

    === "Python"

        ```python title="problema_9_41.py"
        --8<-- "src/course/respuestas/cap09/problemas/problema_9_41.py"
        ```

    === "Octave"

        ```matlab title="problema_9_41.m"
        --8<-- "src/course/respuestas/cap09/problemas/problema_9_41.m"
        ```

</div>

<div class="problema" id="p9-42" markdown>

[![Figura 9.49 del libro](img/cap09/fig-9-49.png){ align=right width="160" loading="lazy" }](img/cap09/fig-9-49.png)

**9.42** — Vo = 17.14 V; vo(t) = $17.14\cos(200t)$ V

Divisor de tensión con 50 ∥ −j100 Ω y j20 Ω; la fuente es 60∠−90° V.

??? note "Desarrollo del problema 9.42"

    --8<-- "src/course/respuestas/cap09/desarrollo/problema_9_42.md"

??? example "Código del problema 9.42"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap09/problemas/problema_9_42.cir"
        ```

    === "Python"

        ```python title="problema_9_42.py"
        --8<-- "src/course/respuestas/cap09/problemas/problema_9_42.py"
        ```

    === "Octave"

        ```matlab title="problema_9_42.m"
        --8<-- "src/course/respuestas/cap09/problemas/problema_9_42.m"
        ```

</div>

<div class="problema" id="p9-43" markdown>

[![Figura 9.50 del libro](img/cap09/fig-9-50.png){ align=right width="160" loading="lazy" }](img/cap09/fig-9-50.png)

**9.43** — Io = 0.4997∠−28.85° A

Io = V/[50 + j80 ∥ (100 − j40)].

??? note "Desarrollo del problema 9.43"

    --8<-- "src/course/respuestas/cap09/desarrollo/problema_9_43.md"

??? example "Código del problema 9.43"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap09/problemas/problema_9_43.cir"
        ```

    === "Python"

        ```python title="problema_9_43.py"
        --8<-- "src/course/respuestas/cap09/problemas/problema_9_43.py"
        ```

    === "Octave"

        ```matlab title="problema_9_43.m"
        --8<-- "src/course/respuestas/cap09/problemas/problema_9_43.m"
        ```

</div>

<div class="problema" id="p9-44" markdown>

[![Figura 9.51 del libro](img/cap09/fig-9-51.png){ align=right width="160" loading="lazy" }](img/cap09/fig-9-51.png)

**9.44** — I = 0.9601∠−7.95° A; i(t) = $0.9601\cos(200t - 7.955^\circ)$ A

Z = 5 + 4 ∥ j2 ∥ (3 − j1) Ω; i = Vs/Z.

??? note "Desarrollo del problema 9.44"

    --8<-- "src/course/respuestas/cap09/desarrollo/problema_9_44.md"

??? example "Código del problema 9.44"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap09/problemas/problema_9_44.cir"
        ```

    === "Python"

        ```python title="problema_9_44.py"
        --8<-- "src/course/respuestas/cap09/problemas/problema_9_44.py"
        ```

    === "Octave"

        ```matlab title="problema_9_44.m"
        --8<-- "src/course/respuestas/cap09/problemas/problema_9_44.m"
        ```

</div>

<div class="problema" id="p9-45" markdown>

[![Figura 9.52 del libro](img/cap09/fig-9-52.png){ align=right width="160" loading="lazy" }](img/cap09/fig-9-52.png)

**9.45** — Io = −5 A

Dos divisores de corriente; el 2 Ω en serie con la fuente de corriente no influye.

??? note "Desarrollo del problema 9.45"

    --8<-- "src/course/respuestas/cap09/desarrollo/problema_9_45.md"

??? example "Código del problema 9.45"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap09/problemas/problema_9_45.cir"
        ```

    === "Python"

        ```python title="problema_9_45.py"
        --8<-- "src/course/respuestas/cap09/problemas/problema_9_45.py"
        ```

    === "Octave"

        ```matlab title="problema_9_45.m"
        --8<-- "src/course/respuestas/cap09/problemas/problema_9_45.m"
        ```

</div>

<div class="problema" id="p9-46" markdown>

[![Figura 9.53 del libro](img/cap09/fig-9-53.png){ align=right width="160" loading="lazy" }](img/cap09/fig-9-53.png)

**9.46** — Io = 2.325∠94.46° A; io(t) = $2.325\cos(10t + 94.46^\circ)$ A

Divisor de corriente entre 4 ∥ j2 Ω y 3 − j1 Ω.

??? note "Desarrollo del problema 9.46"

    --8<-- "src/course/respuestas/cap09/desarrollo/problema_9_46.md"

??? example "Código del problema 9.46"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap09/problemas/problema_9_46.cir"
        ```

    === "Python"

        ```python title="problema_9_46.py"
        --8<-- "src/course/respuestas/cap09/problemas/problema_9_46.py"
        ```

    === "Octave"

        ```matlab title="problema_9_46.m"
        --8<-- "src/course/respuestas/cap09/problemas/problema_9_46.m"
        ```

</div>

<div class="problema" id="p9-47" markdown>

[![Figura 9.54 del libro](img/cap09/fig-9-54.png){ align=right width="160" loading="lazy" }](img/cap09/fig-9-54.png)

**9.47** — Is = 0.4608∠52.63° A; is(t) = $0.4608\cos(2000t + 52.63^\circ)$ A

Z = 2 + (−j10) ∥ (20 + j4) Ω; Is = V/Z.

??? note "Desarrollo del problema 9.47"

    --8<-- "src/course/respuestas/cap09/desarrollo/problema_9_47.md"

??? example "Código del problema 9.47"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap09/problemas/problema_9_47.cir"
        ```

    === "Python"

        ```python title="problema_9_47.py"
        --8<-- "src/course/respuestas/cap09/problemas/problema_9_47.py"
        ```

    === "Octave"

        ```matlab title="problema_9_47.m"
        --8<-- "src/course/respuestas/cap09/problemas/problema_9_47.m"
        ```

</div>

<div class="problema" id="p9-48" markdown>

[![Figura 9.55 del libro](img/cap09/fig-9-55.png){ align=right width="160" loading="lazy" }](img/cap09/fig-9-55.png)

**9.48** — Ix = 0.4339∠−80.60° A; ix(t) = $0.4339\cos(100t - 80.6^\circ)$ A

Divisor de tensión hasta b (j20 ∥ (30 − j20) Ω) y luego Ix = Vb/(30 − j20).

??? note "Desarrollo del problema 9.48"

    --8<-- "src/course/respuestas/cap09/desarrollo/problema_9_48.md"

??? example "Código del problema 9.48"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap09/problemas/problema_9_48.cir"
        ```

    === "Python"

        ```python title="problema_9_48.py"
        --8<-- "src/course/respuestas/cap09/problemas/problema_9_48.py"
        ```

    === "Octave"

        ```matlab title="problema_9_48.m"
        --8<-- "src/course/respuestas/cap09/problemas/problema_9_48.m"
        ```

</div>

<div class="problema" id="p9-49" markdown>

[![Figura 9.56 del libro](img/cap09/fig-9-56.png){ align=right width="160" loading="lazy" }](img/cap09/fig-9-56.png)

**9.49** — Vs = 1.414∠−135.00° V; vs(t) = $1.414\cos(200t - 135^\circ)$ V

Se recorre hacia atrás: Vb = Ix(1 − j), I = Ix + Vb/j2, Vs = Vb + 2I.

??? note "Desarrollo del problema 9.49"

    --8<-- "src/course/respuestas/cap09/desarrollo/problema_9_49.md"

??? example "Código del problema 9.49"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap09/problemas/problema_9_49.cir"
        ```

    === "Python"

        ```python title="problema_9_49.py"
        --8<-- "src/course/respuestas/cap09/problemas/problema_9_49.py"
        ```

    === "Octave"

        ```matlab title="problema_9_49.m"
        --8<-- "src/course/respuestas/cap09/problemas/problema_9_49.m"
        ```

</div>

<div class="problema" id="p9-50" markdown>

[![Figura 9.57 del libro](img/cap09/fig-9-57.png){ align=right width="160" loading="lazy" }](img/cap09/fig-9-57.png)

**9.50** — Vx = 50∠−50.00° V; vx(t) = $50\cos(100t - 50^\circ)$ V

Divisor de corriente entre −j10 Ω y j10 + 20 Ω; vx = 20·I. *Nota: La «ñ» impresa debajo de vx en la figura es el signo menos de su polaridad (+ arriba).*

??? note "Desarrollo del problema 9.50"

    --8<-- "src/course/respuestas/cap09/desarrollo/problema_9_50.md"

??? example "Código del problema 9.50"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap09/problemas/problema_9_50.cir"
        ```

    === "Python"

        ```python title="problema_9_50.py"
        --8<-- "src/course/respuestas/cap09/problemas/problema_9_50.py"
        ```

    === "Octave"

        ```matlab title="problema_9_50.m"
        --8<-- "src/course/respuestas/cap09/problemas/problema_9_50.m"
        ```

</div>

<div class="problema" id="p9-51" markdown>

[![Figura 9.58 del libro](img/cap09/fig-9-58.png){ align=right width="160" loading="lazy" }](img/cap09/fig-9-58.png)

**9.51** — Is = 25∠−53.13° A; is(t) = $25\cos(2t - 53.13^\circ)$ A

La rama de salida lleva 5 A; Va = 5(2 + j1 − j5) V; Is = Va/1 + 5.

??? note "Desarrollo del problema 9.51"

    --8<-- "src/course/respuestas/cap09/desarrollo/problema_9_51.md"

??? example "Código del problema 9.51"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap09/problemas/problema_9_51.cir"
        ```

    === "Python"

        ```python title="problema_9_51.py"
        --8<-- "src/course/respuestas/cap09/problemas/problema_9_51.py"
        ```

    === "Octave"

        ```matlab title="problema_9_51.m"
        --8<-- "src/course/respuestas/cap09/problemas/problema_9_51.m"
        ```

</div>

<div class="problema" id="p9-52" markdown>

[![Figura 9.59 del libro](img/cap09/fig-9-59.png){ align=right width="160" loading="lazy" }](img/cap09/fig-9-59.png)

**9.52** — Is = 2.884∠−26.31° A

Corriente de la rama b desde Vo, Va = Vo − j5·Ib y LCK en a.

??? note "Desarrollo del problema 9.52"

    --8<-- "src/course/respuestas/cap09/desarrollo/problema_9_52.md"

??? example "Código del problema 9.52"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap09/problemas/problema_9_52.cir"
        ```

    === "Python"

        ```python title="problema_9_52.py"
        --8<-- "src/course/respuestas/cap09/problemas/problema_9_52.py"
        ```

    === "Octave"

        ```matlab title="problema_9_52.m"
        --8<-- "src/course/respuestas/cap09/problemas/problema_9_52.m"
        ```

</div>

<div class="problema" id="p9-53" markdown>

[![Figura 9.60 del libro](img/cap09/fig-9-60.png){ align=right width="160" loading="lazy" }](img/cap09/fig-9-60.png)

**9.53** — Io = 8.874∠−21.67° A

Análisis nodal con la fuente y su 2 Ω pasados a equivalente de Norton.

??? note "Desarrollo del problema 9.53"

    --8<-- "src/course/respuestas/cap09/desarrollo/problema_9_53.md"

??? example "Código del problema 9.53"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap09/problemas/problema_9_53.cir"
        ```

    === "Python"

        ```python title="problema_9_53.py"
        --8<-- "src/course/respuestas/cap09/problemas/problema_9_53.py"
        ```

    === "Octave"

        ```matlab title="problema_9_53.m"
        --8<-- "src/course/respuestas/cap09/problemas/problema_9_53.m"
        ```

</div>

<div class="problema" id="p9-54" markdown>

[![Figura 9.61 del libro](img/cap09/fig-9-61.png){ align=right width="160" loading="lazy" }](img/cap09/fig-9-61.png)

**9.54** — Vs = 8.485∠135.00° V

Desde la carga hacia la fuente: Vc = Io(1 − j1), LCK en c, y en b la corriente de la fuente vuelve por (2 − j2) ∥ j4.

??? note "Desarrollo del problema 9.54"

    --8<-- "src/course/respuestas/cap09/desarrollo/problema_9_54.md"

??? example "Código del problema 9.54"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap09/problemas/problema_9_54.cir"
        ```

    === "Python"

        ```python title="problema_9_54.py"
        --8<-- "src/course/respuestas/cap09/problemas/problema_9_54.py"
        ```

    === "Octave"

        ```matlab title="problema_9_54.m"
        --8<-- "src/course/respuestas/cap09/problemas/problema_9_54.m"
        ```

</div>

<div class="problema" id="p9-55" markdown>

[![Figura 9.62 del libro](img/cap09/fig-9-62.png){ align=right width="160" loading="lazy" }](img/cap09/fig-9-62.png)

**9.55** — Z = 16.64∠−80.31° Ω

IZ = Vo/j8; LCK en b da Vb; Z = (Vb − Vo)/IZ.

??? note "Desarrollo del problema 9.55"

    --8<-- "src/course/respuestas/cap09/desarrollo/problema_9_55.md"

??? example "Código del problema 9.55"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap09/problemas/problema_9_55.cir"
        ```

    === "Python"

        ```python title="problema_9_55.py"
        --8<-- "src/course/respuestas/cap09/problemas/problema_9_55.py"
        ```

    === "Octave"

        ```matlab title="problema_9_55.m"
        --8<-- "src/course/respuestas/cap09/problemas/problema_9_55.m"
        ```

</div>

## Sección 9.7

<div class="problema" id="p9-56" markdown>

[![Figura 9.63 del libro](img/cap09/fig-9-63.png){ align=right width="160" loading="lazy" }](img/cap09/fig-9-63.png)

**9.56** — Zen = 41.95∠−58.87° Ω

Z = 12 − j53.05 + (j22.62 ∥ 40) Ω.

??? note "Desarrollo del problema 9.56"

    --8<-- "src/course/respuestas/cap09/desarrollo/problema_9_56.md"

??? example "Código del problema 9.56"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap09/problemas/problema_9_56.cir"
        ```

    === "Python"

        ```python title="problema_9_56.py"
        --8<-- "src/course/respuestas/cap09/problemas/problema_9_56.py"
        ```

    === "Octave"

        ```matlab title="problema_9_56.m"
        --8<-- "src/course/respuestas/cap09/problemas/problema_9_56.m"
        ```

</div>

<div class="problema" id="p9-57" markdown>

[![Figura 9.64 del libro](img/cap09/fig-9-64.png){ align=right width="160" loading="lazy" }](img/cap09/fig-9-64.png)

**9.57** — Yen = 0.3492∠−24.78° S

Zen = 1 + j2 ∥ (2 − j1) Ω; Yen = 1/Zen.

??? note "Desarrollo del problema 9.57"

    --8<-- "src/course/respuestas/cap09/desarrollo/problema_9_57.md"

??? example "Código del problema 9.57"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap09/problemas/problema_9_57.cir"
        ```

    === "Python"

        ```python title="problema_9_57.py"
        --8<-- "src/course/respuestas/cap09/problemas/problema_9_57.py"
        ```

    === "Octave"

        ```matlab title="problema_9_57.m"
        --8<-- "src/course/respuestas/cap09/problemas/problema_9_57.m"
        ```

</div>

<div class="problema" id="p9-58" markdown>

[![Figura 9.65 del libro](img/cap09/fig-9-65.png){ align=right width="160" loading="lazy" }](img/cap09/fig-9-65.png)

**9.58** — Zeq = 337∠3.72° Ω

Paralelo de 400 − j50 Ω y 1000 + j1000 Ω.

??? note "Desarrollo del problema 9.58"

    --8<-- "src/course/respuestas/cap09/desarrollo/problema_9_58.md"

??? example "Código del problema 9.58"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap09/problemas/problema_9_58.cir"
        ```

    === "Python"

        ```python title="problema_9_58.py"
        --8<-- "src/course/respuestas/cap09/problemas/problema_9_58.py"
        ```

    === "Octave"

        ```matlab title="problema_9_58.m"
        --8<-- "src/course/respuestas/cap09/problemas/problema_9_58.m"
        ```

</div>

<div class="problema" id="p9-59" markdown>

[![Figura 9.66 del libro](img/cap09/fig-9-66.png){ align=right width="160" loading="lazy" }](img/cap09/fig-9-66.png)

**9.59** — Zen = 3.691∠42.81° Ω

Paralelo de j5 Ω y 5 − j0.4 Ω.

??? note "Desarrollo del problema 9.59"

    --8<-- "src/course/respuestas/cap09/desarrollo/problema_9_59.md"

??? example "Código del problema 9.59"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap09/problemas/problema_9_59.cir"
        ```

    === "Python"

        ```python title="problema_9_59.py"
        --8<-- "src/course/respuestas/cap09/problemas/problema_9_59.py"
        ```

    === "Octave"

        ```matlab title="problema_9_59.m"
        --8<-- "src/course/respuestas/cap09/problemas/problema_9_59.m"
        ```

</div>

<div class="problema" id="p9-60" markdown>

[![Figura 9.67 del libro](img/cap09/fig-9-67.png){ align=right width="160" loading="lazy" }](img/cap09/fig-9-67.png)

**9.60** — Zen = 52.04∠10.94° Ω

Reducción serie-paralelo. *Nota: La impedancia del capacitor aparece impresa como «ñj50 Ω»; la «ñ» es un signo menos mal convertido, así que vale −j50 Ω.*

??? note "Desarrollo del problema 9.60"

    --8<-- "src/course/respuestas/cap09/desarrollo/problema_9_60.md"

??? example "Código del problema 9.60"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap09/problemas/problema_9_60.cir"
        ```

    === "Python"

        ```python title="problema_9_60.py"
        --8<-- "src/course/respuestas/cap09/problemas/problema_9_60.py"
        ```

    === "Octave"

        ```matlab title="problema_9_60.m"
        --8<-- "src/course/respuestas/cap09/problemas/problema_9_60.m"
        ```

</div>

<div class="problema" id="p9-61" markdown>

[![Figura 9.68 del libro](img/cap09/fig-9-68.png){ align=right width="160" loading="lazy" }](img/cap09/fig-9-68.png)

**9.61** — Zeq = 1.118∠26.57° Ω

Suma de las cuatro admitancias. *Nota: El terminal superior llega al marco exterior, que es un solo nodo: rodea la figura y toca el extremo externo de cada impedancia; el terminal inferior llega, por la diagonal, al nodo central. Las cuatro impedancias quedan en paralelo entre los terminales.*

??? note "Desarrollo del problema 9.61"

    --8<-- "src/course/respuestas/cap09/desarrollo/problema_9_61.md"

??? example "Código del problema 9.61"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap09/problemas/problema_9_61.cir"
        ```

    === "Python"

        ```python title="problema_9_61.py"
        --8<-- "src/course/respuestas/cap09/problemas/problema_9_61.py"
        ```

    === "Octave"

        ```matlab title="problema_9_61.m"
        --8<-- "src/course/respuestas/cap09/problemas/problema_9_61.m"
        ```

</div>

<div class="problema" id="p9-62" markdown>

[![Figura 9.69 del libro](img/cap09/fig-9-69.png){ align=right width="160" loading="lazy" }](img/cap09/fig-9-69.png)

**9.62** — Zen = 170∠−28.07° Ω

Con una corriente de prueba I: v = 50I y V = I(50 + j20 − j100) + 2v, así que Zen = 150 − j80 Ω.

??? note "Desarrollo del problema 9.62"

    --8<-- "src/course/respuestas/cap09/desarrollo/problema_9_62.md"

??? example "Código del problema 9.62"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap09/problemas/problema_9_62.cir"
        ```

    === "Python"

        ```python title="problema_9_62.py"
        --8<-- "src/course/respuestas/cap09/problemas/problema_9_62.py"
        ```

    === "Octave"

        ```matlab title="problema_9_62.m"
        --8<-- "src/course/respuestas/cap09/problemas/problema_9_62.m"
        ```

</div>

<div class="problema" id="p9-63" markdown>

[![Figura 9.70 del libro](img/cap09/fig-9-70.png){ align=right width="160" loading="lazy" }](img/cap09/fig-9-70.png)

**9.63** — ZT = 35.37∠−11.30° Ω

Análisis nodal con 1 A inyectado en el terminal: ZT es la tensión resultante. *Nota: El 10 Ω inferior y el −j16 Ω inferior forman una rama serie de n a g.*

??? note "Desarrollo del problema 9.63"

    --8<-- "src/course/respuestas/cap09/desarrollo/problema_9_63.md"

??? example "Código del problema 9.63"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap09/problemas/problema_9_63.cir"
        ```

    === "Python"

        ```python title="problema_9_63.py"
        --8<-- "src/course/respuestas/cap09/problemas/problema_9_63.py"
        ```

    === "Octave"

        ```matlab title="problema_9_63.m"
        --8<-- "src/course/respuestas/cap09/problemas/problema_9_63.m"
        ```

</div>

<div class="problema" id="p9-64" markdown>

[![Figura 9.71 del libro](img/cap09/fig-9-71.png){ align=right width="160" loading="lazy" }](img/cap09/fig-9-71.png)

**9.64** — ZT = 19.65∠−14.74° Ω; I = 1.527∠104.74° A

ZT = 4 + (−j10) ∥ (6 + j8) Ω; I = V/ZT.

??? note "Desarrollo del problema 9.64"

    --8<-- "src/course/respuestas/cap09/desarrollo/problema_9_64.md"

??? example "Código del problema 9.64"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap09/problemas/problema_9_64.cir"
        ```

    === "Python"

        ```python title="problema_9_64.py"
        --8<-- "src/course/respuestas/cap09/problemas/problema_9_64.py"
        ```

    === "Octave"

        ```matlab title="problema_9_64.m"
        --8<-- "src/course/respuestas/cap09/problemas/problema_9_64.m"
        ```

</div>

<div class="problema" id="p9-65" markdown>

[![Figura 9.72 del libro](img/cap09/fig-9-72.png){ align=right width="160" loading="lazy" }](img/cap09/fig-9-72.png)

**9.65** — ZT = 6.917∠9.10° Ω; I = 17.35∠0.90° A

ZT = 2 + (4 − j6) ∥ (3 + j4) Ω; I = V/ZT.

??? note "Desarrollo del problema 9.65"

    --8<-- "src/course/respuestas/cap09/desarrollo/problema_9_65.md"

??? example "Código del problema 9.65"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap09/problemas/problema_9_65.cir"
        ```

    === "Python"

        ```python title="problema_9_65.py"
        --8<-- "src/course/respuestas/cap09/problemas/problema_9_65.py"
        ```

    === "Octave"

        ```matlab title="problema_9_65.m"
        --8<-- "src/course/respuestas/cap09/problemas/problema_9_65.m"
        ```

</div>

<div class="problema" id="p9-66" markdown>

[![Figura 9.73 del libro](img/cap09/fig-9-73.png){ align=right width="160" loading="lazy" }](img/cap09/fig-9-73.png)

**9.66** — ZT = 14.12∠−4.76° Ω; Vab = 52.94∠−90.00° V

Dos divisores de tensión; Vab = Va − Vb.

??? note "Desarrollo del problema 9.66"

    --8<-- "src/course/respuestas/cap09/desarrollo/problema_9_66.md"

??? example "Código del problema 9.66"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap09/problemas/problema_9_66.cir"
        ```

    === "Python"

        ```python title="problema_9_66.py"
        --8<-- "src/course/respuestas/cap09/problemas/problema_9_66.py"
        ```

    === "Octave"

        ```matlab title="problema_9_66.m"
        --8<-- "src/course/respuestas/cap09/problemas/problema_9_66.m"
        ```

</div>

<div class="problema" id="p9-67" markdown>

[![Figura 9.74 del libro](img/cap09/fig-9-74.png){ align=right width="160" loading="lazy" }](img/cap09/fig-9-74.png)

**9.67** — a) Yen = 0.01482∠−20.22° S; b) Yen = 0.0197∠74.56° S

a) 60 + j20 ∥ (60 − j80) Ω; b) −j50 + 30 ∥ 60 ∥ (40 + j10) Ω; Y = 1/Z. *Nota: En b) el 60 Ω diagonal va del nodo del 30 Ω a la esquina inferior derecha, que es el nodo de referencia: queda en paralelo con el 30 Ω.*

??? note "Desarrollo del problema 9.67"

    --8<-- "src/course/respuestas/cap09/desarrollo/problema_9_67.md"

??? example "Código del problema 9.67"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap09/problemas/problema_9_67.cir"
        ```

    === "Python"

        ```python title="problema_9_67.py"
        --8<-- "src/course/respuestas/cap09/problemas/problema_9_67.py"
        ```

    === "Octave"

        ```matlab title="problema_9_67.m"
        --8<-- "src/course/respuestas/cap09/problemas/problema_9_67.m"
        ```

</div>

<div class="problema" id="p9-68" markdown>

[![Figura 9.75 del libro](img/cap09/fig-9-75.png){ align=right width="160" loading="lazy" }](img/cap09/fig-9-75.png)

**9.68** — Yeq = 0.5207∠24.87° S

Suma de las admitancias de las ramas.

??? note "Desarrollo del problema 9.68"

    --8<-- "src/course/respuestas/cap09/desarrollo/problema_9_68.md"

??? example "Código del problema 9.68"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap09/problemas/problema_9_68.cir"
        ```

    === "Python"

        ```python title="problema_9_68.py"
        --8<-- "src/course/respuestas/cap09/problemas/problema_9_68.py"
        ```

    === "Octave"

        ```matlab title="problema_9_68.m"
        --8<-- "src/course/respuestas/cap09/problemas/problema_9_68.m"
        ```

</div>

<div class="problema" id="p9-69" markdown>

[![Figura 9.76 del libro](img/cap09/fig-9-76.png){ align=right width="160" loading="lazy" }](img/cap09/fig-9-76.png)

**9.69** — Yeq = 1.789∠21.81° S

Con admitancias, en paralelo se suman y en serie se combinan como resistencias en paralelo.

??? note "Desarrollo del problema 9.69"

    --8<-- "src/course/respuestas/cap09/desarrollo/problema_9_69.md"

??? example "Código del problema 9.69"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap09/problemas/problema_9_69.cir"
        ```

    === "Python"

        ```python title="problema_9_69.py"
        --8<-- "src/course/respuestas/cap09/problemas/problema_9_69.py"
        ```

    === "Octave"

        ```matlab title="problema_9_69.m"
        --8<-- "src/course/respuestas/cap09/problemas/problema_9_69.m"
        ```

</div>

<div class="problema" id="p9-70" markdown>

[![Figura 9.77 del libro](img/cap09/fig-9-77.png){ align=right width="160" loading="lazy" }](img/cap09/fig-9-77.png)

**9.70** — Zeq = 15.53∠−36.33° Ω

Análisis nodal con 1 A inyectado entre terminales.

??? note "Desarrollo del problema 9.70"

    --8<-- "src/course/respuestas/cap09/desarrollo/problema_9_70.md"

??? example "Código del problema 9.70"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap09/problemas/problema_9_70.cir"
        ```

    === "Python"

        ```python title="problema_9_70.py"
        --8<-- "src/course/respuestas/cap09/problemas/problema_9_70.py"
        ```

    === "Octave"

        ```matlab title="problema_9_70.m"
        --8<-- "src/course/respuestas/cap09/problemas/problema_9_70.m"
        ```

</div>

<div class="problema" id="p9-71" markdown>

[![Figura 9.78 del libro](img/cap09/fig-9-78.png){ align=right width="160" loading="lazy" }](img/cap09/fig-9-78.png)

**9.71** — Zeq = 2.473∠−64.65° Ω

Análisis nodal con 1 A inyectado entre terminales. *Nota: En el cruce del lado derecho (el cable del 2 Ω con la vertical que une j4 y −j2) se lee una unión: es el nodo del terminal superior.*

??? note "Desarrollo del problema 9.71"

    --8<-- "src/course/respuestas/cap09/desarrollo/problema_9_71.md"

??? example "Código del problema 9.71"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap09/problemas/problema_9_71.cir"
        ```

    === "Python"

        ```python title="problema_9_71.py"
        --8<-- "src/course/respuestas/cap09/problemas/problema_9_71.py"
        ```

    === "Octave"

        ```matlab title="problema_9_71.m"
        --8<-- "src/course/respuestas/cap09/problemas/problema_9_71.m"
        ```

</div>

<div class="problema" id="p9-72" markdown>

[![Figura 9.79 del libro](img/cap09/fig-9-79.png){ align=right width="160" loading="lazy" }](img/cap09/fig-9-79.png)

**9.72** — Zab = 7.591∠4.49° Ω

Análisis nodal con 1 A inyectado entre a y b. *Nota: Los −j9 Ω de t–u y u–q están en serie (u no toca nada más); los tres j6 Ω forman un triángulo a–t–p que también se resuelve con estrella-delta.*

??? note "Desarrollo del problema 9.72"

    --8<-- "src/course/respuestas/cap09/desarrollo/problema_9_72.md"

??? example "Código del problema 9.72"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap09/problemas/problema_9_72.cir"
        ```

    === "Python"

        ```python title="problema_9_72.py"
        --8<-- "src/course/respuestas/cap09/problemas/problema_9_72.py"
        ```

    === "Octave"

        ```matlab title="problema_9_72.m"
        --8<-- "src/course/respuestas/cap09/problemas/problema_9_72.m"
        ```

</div>

<div class="problema" id="p9-73" markdown>

[![Figura 9.80 del libro](img/cap09/fig-9-80.png){ align=right width="160" loading="lazy" }](img/cap09/fig-9-80.png)

**9.73** — Zeq = 1.508∠75.43° Ω

Análisis nodal con 1 A inyectado entre a y b.

??? note "Desarrollo del problema 9.73"

    --8<-- "src/course/respuestas/cap09/desarrollo/problema_9_73.md"

??? example "Código del problema 9.73"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap09/problemas/problema_9_73.cir"
        ```

    === "Python"

        ```python title="problema_9_73.py"
        --8<-- "src/course/respuestas/cap09/problemas/problema_9_73.py"
        ```

    === "Octave"

        ```matlab title="problema_9_73.m"
        --8<-- "src/course/respuestas/cap09/problemas/problema_9_73.m"
        ```

</div>

## Sección 9.8

<div class="problema" id="p9-74" markdown>

[![Esquema del problema 9.74](img/cap09/esquema-problema-9-74.png){ align=right width="160" loading="lazy" }](img/cap09/esquema-problema-9-74.png)

**9.74** — ω = 1000 rad/s; R = 10 Ω; L = 10 mH; Vo/Vi = 0.3333∠90.00°

Dos etapas R serie y L en derivación (salida en la segunda L) con R = ωL: Vo/Vi = −X²/(R² − X² + j3RX) = j/3. *Nota: Hay otras respuestas válidas: una sola etapa RL sólo se acerca a 90° cuando ωL es mucho menor que R, y cualquier par R = ωL sirve a la frecuencia elegida.*

??? note "Desarrollo del problema 9.74"

    --8<-- "src/course/respuestas/cap09/desarrollo/problema_9_74.md"

??? example "Código del problema 9.74"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap09/problemas/problema_9_74.cir"
        ```

    === "Python"

        ```python title="problema_9_74.py"
        --8<-- "src/course/respuestas/cap09/problemas/problema_9_74.py"
        ```

    === "Octave"

        ```matlab title="problema_9_74.m"
        --8<-- "src/course/respuestas/cap09/problemas/problema_9_74.m"
        ```

</div>

<div class="problema" id="p9-75" markdown>

[![Esquema del problema 9.75](img/cap09/esquema-problema-9-75.png){ align=right width="160" loading="lazy" }](img/cap09/esquema-problema-9-75.png)

**9.75** — ω = 1000 rad/s; R = 1 kΩ; C = 1 µF; Vo/Vi = 0.3333∠90.00°; vo(t) con vi = sen ωt = $\tfrac{1}{3}\cos(1000t)$

cos ωt = sen(ωt + 90°): hace falta adelantar 90°. Dos etapas C serie y R en derivación con 1/(ωC) = R dan Vo/Vi = j/3. *Nota: Hay otras respuestas válidas (por ejemplo, el desfasador RL del 9.74); la salida es un tercio de la entrada, así que se puede agregar un amplificador de ganancia 3.*

??? note "Desarrollo del problema 9.75"

    --8<-- "src/course/respuestas/cap09/desarrollo/problema_9_75.md"

??? example "Código del problema 9.75"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap09/problemas/problema_9_75.cir"
        ```

    === "Python"

        ```python title="problema_9_75.py"
        --8<-- "src/course/respuestas/cap09/problemas/problema_9_75.py"
        ```

    === "Octave"

        ```matlab title="problema_9_75.m"
        --8<-- "src/course/respuestas/cap09/problemas/problema_9_75.m"
        ```

</div>

<div class="problema" id="p9-76" markdown>

**9.76** — a) relación = v1 se adelanta a v2; a) desfase = 70°; b) relación = v1 y v2 en oposición; b) desfase = 180°; c) relación = v1 se atrasa de v2; c) desfase = 90°

Todo en coseno con amplitud positiva y se restan las fases. *Nota: En b) la diferencia es exactamente 180°: las dos están en oposición y es equivalente decir que v1 adelanta o atrasa 180°.*

??? note "Desarrollo del problema 9.76"

    --8<-- "src/course/respuestas/cap09/desarrollo/problema_9_76.md"

??? example "Código del problema 9.76"

    === "Python"

        ```python title="problema_9_76.py"
        --8<-- "src/course/respuestas/cap09/problemas/problema_9_76.py"
        ```

    === "Octave"

        ```matlab title="problema_9_76.m"
        --8<-- "src/course/respuestas/cap09/problemas/problema_9_76.m"
        ```

</div>

<div class="problema" id="p9-77" markdown>

[![Figura 9.81 del libro](img/cap09/fig-9-81.png){ align=right width="160" loading="lazy" }](img/cap09/fig-9-81.png)

**9.77** — a) desfase = −51.49°; b) f = 1.592 MHz

Vo/Vi = 1/(1 + jωRC): la salida se atrasa arctan(ωRC); 45° cuando ωRC = 1.

??? note "Desarrollo del problema 9.77"

    --8<-- "src/course/respuestas/cap09/desarrollo/problema_9_77.md"

??? example "Código del problema 9.77"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap09/problemas/problema_9_77.cir"
        ```

    === "Python"

        ```python title="problema_9_77.py"
        --8<-- "src/course/respuestas/cap09/problemas/problema_9_77.py"
        ```

    === "Octave"

        ```matlab title="problema_9_77.m"
        --8<-- "src/course/respuestas/cap09/problemas/problema_9_77.m"
        ```

</div>

<div class="problema" id="p9-78" markdown>

[![Esquema del problema 9.78](img/cap09/esquema-problema-9-78.png){ align=right width="160" loading="lazy" }](img/cap09/esquema-problema-9-78.png)

**9.78** — R = 13.33 Ω; X = 6 Ω

Yeq = 1/R + 1/(8 + j(6 − X)) = 0.2 S, real: X = 6 Ω y 1/R = 0.2 − 0.125 S.

??? note "Desarrollo del problema 9.78"

    --8<-- "src/course/respuestas/cap09/desarrollo/problema_9_78.md"

??? example "Código del problema 9.78"

    === "Python"

        ```python title="problema_9_78.py"
        --8<-- "src/course/respuestas/cap09/problemas/problema_9_78.py"
        ```

    === "Octave"

        ```matlab title="problema_9_78.m"
        --8<-- "src/course/respuestas/cap09/problemas/problema_9_78.m"
        ```

</div>

<div class="problema" id="p9-79" markdown>

[![Figura 9.82 del libro](img/cap09/fig-9-82.png){ align=right width="160" loading="lazy" }](img/cap09/fig-9-82.png)

**9.79** — Vo/Vi = 0.1536∠140.19°; a) desfase = 140.2°; b) tipo = adelanto; c) |Vo| = 18.44 V

Se recorre la escalera desde la salida (Vo = 1) hacia la entrada.

??? note "Desarrollo del problema 9.79"

    --8<-- "src/course/respuestas/cap09/desarrollo/problema_9_79.md"

??? example "Código del problema 9.79"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap09/problemas/problema_9_79.cir"
        ```

    === "Python"

        ```python title="problema_9_79.py"
        --8<-- "src/course/respuestas/cap09/problemas/problema_9_79.py"
        ```

    === "Octave"

        ```matlab title="problema_9_79.m"
        --8<-- "src/course/respuestas/cap09/problemas/problema_9_79.m"
        ```

</div>

<div class="problema" id="p9-80" markdown>

[![Figura 9.83 del libro](img/cap09/fig-9-83.png){ align=right width="160" loading="lazy" }](img/cap09/fig-9-83.png)

**9.80** — a) Vo = 53.89∠63.31° V; b) Vo = 100∠33.55° V; c) R = 25.4 Ω

Divisor de tensión Vo = Vi·jωL/(R + 50 + jωL); el adelanto es 90° − arctan(ωL/(R + 50)), 45° cuando R + 50 = ωL.

??? note "Desarrollo del problema 9.80"

    --8<-- "src/course/respuestas/cap09/desarrollo/problema_9_80.md"

??? example "Código del problema 9.80"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap09/problemas/problema_9_80.cir"
        ```

    === "Python"

        ```python title="problema_9_80.py"
        --8<-- "src/course/respuestas/cap09/problemas/problema_9_80.py"
        ```

    === "Octave"

        ```matlab title="problema_9_80.m"
        --8<-- "src/course/respuestas/cap09/problemas/problema_9_80.m"
        ```

</div>

<div class="problema" id="p9-81" markdown>

[![Figura 9.37 del libro](img/cap09/fig-9-37.png){ align=right width="160" loading="lazy" }](img/cap09/fig-9-37.png)

**9.81** — Rx = 1.8 kΩ; Cx = 0.1 µF

Equilibrio Zx = Z3·Z2/Z1 = 3(600 + 1/jωC2): una resistencia de 1.8 kΩ en serie con C2/3. *Nota: El resultado no depende de la frecuencia.*

??? note "Desarrollo del problema 9.81"

    --8<-- "src/course/respuestas/cap09/desarrollo/problema_9_81.md"

??? example "Código del problema 9.81"

    === "Python"

        ```python title="problema_9_81.py"
        --8<-- "src/course/respuestas/cap09/problemas/problema_9_81.py"
        ```

    === "Octave"

        ```matlab title="problema_9_81.m"
        --8<-- "src/course/respuestas/cap09/problemas/problema_9_81.m"
        ```

</div>

<div class="problema" id="p9-82" markdown>

[![Figura 9.38 del libro](img/cap09/fig-9-38.png){ align=right width="160" loading="lazy" }](img/cap09/fig-9-38.png)

**9.82** — Cx = 2 µF

Equilibrio R1/(jωCx) = R2/(jωCs): Cx = (R1/R2)·Cs.

??? note "Desarrollo del problema 9.82"

    --8<-- "src/course/respuestas/cap09/desarrollo/problema_9_82.md"

??? example "Código del problema 9.82"

    === "Python"

        ```python title="problema_9_82.py"
        --8<-- "src/course/respuestas/cap09/problemas/problema_9_82.py"
        ```

    === "Octave"

        ```matlab title="problema_9_82.m"
        --8<-- "src/course/respuestas/cap09/problemas/problema_9_82.m"
        ```

</div>

<div class="problema" id="p9-83" markdown>

[![Figura 9.38 del libro](img/cap09/fig-9-38.png){ align=right width="160" loading="lazy" }](img/cap09/fig-9-38.png)

**9.83** — Lx = 104.2 mH

Equilibrio R1·jωLx = R2·jωLs: Lx = (R2/R1)·Ls.

??? note "Desarrollo del problema 9.83"

    --8<-- "src/course/respuestas/cap09/desarrollo/problema_9_83.md"

??? example "Código del problema 9.83"

    === "Python"

        ```python title="problema_9_83.py"
        --8<-- "src/course/respuestas/cap09/problemas/problema_9_83.py"
        ```

    === "Octave"

        ```matlab title="problema_9_83.m"
        --8<-- "src/course/respuestas/cap09/problemas/problema_9_83.m"
        ```

</div>

<div class="problema" id="p9-84" markdown>

[![Figura 9.84 del libro](img/cap09/fig-9-84.png){ align=right width="160" loading="lazy" }](img/cap09/fig-9-84.png)

**9.84** — Lx = 2.88 H; Rx = 160 Ω

Equilibrio Rx + jωLx = R2·R3·(1/R1 + jωCs): se igualan partes real e imaginaria, Rx = R2R3/R1 y Lx = R2R3Cs.

??? note "Desarrollo del problema 9.84"

    --8<-- "src/course/respuestas/cap09/desarrollo/problema_9_84.md"

??? example "Código del problema 9.84"

    === "Python"

        ```python title="problema_9_84.py"
        --8<-- "src/course/respuestas/cap09/problemas/problema_9_84.py"
        ```

    === "Octave"

        ```matlab title="problema_9_84.m"
        --8<-- "src/course/respuestas/cap09/problemas/problema_9_84.m"
        ```

</div>

<div class="problema" id="p9-85" markdown>

[![Figura 9.85 del libro](img/cap09/fig-9-85.png){ align=right width="160" loading="lazy" }](img/cap09/fig-9-85.png)

**9.85** — f = $\dfrac{1}{2\pi\sqrt{R_2R_4C_2C_4}}$; condición de partes reales = $\dfrac{R_1}{R_3} = \dfrac{R_2}{R_4} + \dfrac{C_4}{C_2}$; ejemplo f = 159.2 Hz

Equilibrio (R2 + 1/jωC2)(1/R4 + jωC4) = R1/R3; la parte imaginaria se anula con ω²R2R4C2C4 = 1. *Nota: El ejemplo usa R1 = 2 kΩ y R2 = R3 = R4 = 1 kΩ, C2 = C4 = 1 µF, que cumplen la condición de las partes reales.*

??? note "Desarrollo del problema 9.85"

    --8<-- "src/course/respuestas/cap09/desarrollo/problema_9_85.md"

??? example "Código del problema 9.85"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap09/problemas/problema_9_85.cir"
        ```

    === "Python"

        ```python title="problema_9_85.py"
        --8<-- "src/course/respuestas/cap09/problemas/problema_9_85.py"
        ```

    === "Octave"

        ```matlab title="problema_9_85.m"
        --8<-- "src/course/respuestas/cap09/problemas/problema_9_85.m"
        ```

</div>

## Mayor extensión

<div class="problema" id="p9-86" markdown>

[![Figura 9.86 del libro](img/cap09/fig-9-86.png){ align=right width="160" loading="lazy" }](img/cap09/fig-9-86.png)

**9.86** — Z = 227.9∠−18.31° Ω

Suma de admitancias e inversa.

??? note "Desarrollo del problema 9.86"

    --8<-- "src/course/respuestas/cap09/desarrollo/problema_9_86.md"

??? example "Código del problema 9.86"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap09/problemas/problema_9_86.cir"
        ```

    === "Python"

        ```python title="problema_9_86.py"
        --8<-- "src/course/respuestas/cap09/problemas/problema_9_86.py"
        ```

    === "Octave"

        ```matlab title="problema_9_86.m"
        --8<-- "src/course/respuestas/cap09/problemas/problema_9_86.m"
        ```

</div>

<div class="problema" id="p9-87" markdown>

[![Figura 9.87 del libro](img/cap09/fig-9-87.png){ align=right width="160" loading="lazy" }](img/cap09/fig-9-87.png)

**9.87** — Z = 38.21∠−8.97° Ω

Paralelo de 50 − j39.79 Ω, 80 + j125.7 Ω y 100 Ω.

??? note "Desarrollo del problema 9.87"

    --8<-- "src/course/respuestas/cap09/desarrollo/problema_9_87.md"

??? example "Código del problema 9.87"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap09/problemas/problema_9_87.cir"
        ```

    === "Python"

        ```python title="problema_9_87.py"
        --8<-- "src/course/respuestas/cap09/problemas/problema_9_87.py"
        ```

    === "Octave"

        ```matlab title="problema_9_87.m"
        --8<-- "src/course/respuestas/cap09/problemas/problema_9_87.m"
        ```

</div>

<div class="problema" id="p9-88" markdown>

[![Figura 9.88 del libro](img/cap09/fig-9-88.png){ align=right width="160" loading="lazy" }](img/cap09/fig-9-88.png)

**9.88** — a) Z = 120.4∠−4.76° Ω; b) Z = 136.5∠−28.44° Ω

A mitad de frecuencia las reactancias inductivas se reducen a la mitad y las capacitivas se duplican.

??? note "Desarrollo del problema 9.88"

    --8<-- "src/course/respuestas/cap09/desarrollo/problema_9_88.md"

??? example "Código del problema 9.88"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap09/problemas/problema_9_88.cir"
        ```

    === "Python"

        ```python title="problema_9_88.py"
        --8<-- "src/course/respuestas/cap09/problemas/problema_9_88.py"
        ```

    === "Octave"

        ```matlab title="problema_9_88.m"
        --8<-- "src/course/respuestas/cap09/problemas/problema_9_88.m"
        ```

</div>

<div class="problema" id="p9-89" markdown>

[![Figura 9.89 del libro](img/cap09/fig-9-89.png){ align=right width="160" loading="lazy" }](img/cap09/fig-9-89.png)

**9.89** — L = 2.203 mH

La susceptancia −1/(ωL) del inductor debe cancelar la de la carga: ωL = 1/B.

??? note "Desarrollo del problema 9.89"

    --8<-- "src/course/respuestas/cap09/desarrollo/problema_9_89.md"

??? example "Código del problema 9.89"

    === "Python"

        ```python title="problema_9_89.py"
        --8<-- "src/course/respuestas/cap09/problemas/problema_9_89.py"
        ```

    === "Octave"

        ```matlab title="problema_9_89.m"
        --8<-- "src/course/respuestas/cap09/problemas/problema_9_89.m"
        ```

</div>

<div class="problema" id="p9-90" markdown>

[![Figura 9.90 del libro](img/cap09/fig-9-90.png){ align=right width="160" loading="lazy" }](img/cap09/fig-9-90.png)

**9.90** — R = 102.8 Ω; L = 378.9 mH

I = 50/80 A; el módulo de 80 + R + jX es 145/I y el de R + jX es 110/I; restando los cuadrados resulta R.

??? note "Desarrollo del problema 9.90"

    --8<-- "src/course/respuestas/cap09/desarrollo/problema_9_90.md"

??? example "Código del problema 9.90"

    === "Python"

        ```python title="problema_9_90.py"
        --8<-- "src/course/respuestas/cap09/problemas/problema_9_90.py"
        ```

    === "Octave"

        ```matlab title="problema_9_90.m"
        --8<-- "src/course/respuestas/cap09/problemas/problema_9_90.m"
        ```

</div>

<div class="problema" id="p9-91" markdown>

[![Figura 9.91 del libro](img/cap09/fig-9-91.png){ align=right width="160" loading="lazy" }](img/cap09/fig-9-91.png)

**9.91** — C = 234.9 pF

La reactancia del capacitor, −1/(ωC), cancela la parte imaginaria del paralelo.

??? note "Desarrollo del problema 9.91"

    --8<-- "src/course/respuestas/cap09/desarrollo/problema_9_91.md"

??? example "Código del problema 9.91"

    === "Python"

        ```python title="problema_9_91.py"
        --8<-- "src/course/respuestas/cap09/problemas/problema_9_91.py"
        ```

    === "Octave"

        ```matlab title="problema_9_91.m"
        --8<-- "src/course/respuestas/cap09/problemas/problema_9_91.m"
        ```

</div>

<div class="problema" id="p9-92" markdown>

**9.92** — a) Zo = 471.4∠13.50° Ω; b) γ = 0.2121∠61.50°

Raíz de un complejo: raíz del módulo y mitad del ángulo. *Nota: Se toma la raíz principal; la otra difiere en 180° (signo opuesto).*

??? note "Desarrollo del problema 9.92"

    --8<-- "src/course/respuestas/cap09/desarrollo/problema_9_92.md"

??? example "Código del problema 9.92"

    === "Python"

        ```python title="problema_9_92.py"
        --8<-- "src/course/respuestas/cap09/problemas/problema_9_92.py"
        ```

    === "Octave"

        ```matlab title="problema_9_92.m"
        --8<-- "src/course/respuestas/cap09/problemas/problema_9_92.m"
        ```

</div>

<div class="problema" id="p9-93" markdown>

[![Figura 9.92 del libro](img/cap09/fig-9-92.png){ align=right width="160" loading="lazy" }](img/cap09/fig-9-92.png)

**9.93** — IL = 3.592∠−38.66° A

Todo en serie: IL = Vs/(Zs + 2Zl + ZL).

??? note "Desarrollo del problema 9.93"

    --8<-- "src/course/respuestas/cap09/desarrollo/problema_9_93.md"

??? example "Código del problema 9.93"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap09/problemas/problema_9_93.cir"
        ```

    === "Python"

        ```python title="problema_9_93.py"
        --8<-- "src/course/respuestas/cap09/problemas/problema_9_93.py"
        ```

    === "Octave"

        ```matlab title="problema_9_93.m"
        --8<-- "src/course/respuestas/cap09/problemas/problema_9_93.m"
        ```

</div>
