# Respuestas del capítulo 7: Circuitos de primer orden

Respuestas de todos los problemas de fin de capítulo, calculadas con las soluciones de
`src/course/respuestas/cap07/soluciones_cap07.py` y verificadas por sus pruebas.
No provienen del apéndice de respuestas del libro.
Las magnitudes van en unidades del SI.
La caja «Código del problema» de cada problema trae su planteo en ngspice (si tiene un circuito), Python
y Octave: tres programas sueltos, que se pueden copiar y correr por separado, y que las pruebas comparan
con estas respuestas.
Los problemas desarrollados tienen además la caja «Desarrollo del problema», con el planteo, las
ecuaciones, la solución y su verificación.

## Sección 7.2

<div class="problema" id="p7-1" markdown>

[![Figura 7.81 del libro](img/cap07/fig-7-81.png){ align=right width="160" loading="lazy" }](img/cap07/fig-7-81.png)

**7.1** — a) R = 7 kΩ; a) C = 0.7143 µF; b) τ = 5 ms; c) t mitad = 3.466 ms

Cociente v/i para R; la constante de tiempo es la inversa del coeficiente del exponente.

??? note "Desarrollo del problema 7.1"

    --8<-- "src/course/respuestas/cap07/desarrollo/problema_7_1.md"

??? example "Código del problema 7.1"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap07/problemas/problema_7_1.cir"
        ```

    === "Python"

        ```python title="problema_7_1.py"
        --8<-- "src/course/respuestas/cap07/problemas/problema_7_1.py"
        ```

    === "Octave"

        ```matlab title="problema_7_1.m"
        --8<-- "src/course/respuestas/cap07/problemas/problema_7_1.m"
        ```

</div>

<div class="problema" id="p7-2" markdown>

[![Figura 7.82 del libro](img/cap07/fig-7-82.png){ align=right width="160" loading="lazy" }](img/cap07/fig-7-82.png)

**7.2** — RTh = 60 Ω; τ = 30 ms

Resistencia de Thevenin vista por el capacitor con la fuente de tensión en cortocircuito.

??? note "Desarrollo del problema 7.2"

    --8<-- "src/course/respuestas/cap07/desarrollo/problema_7_2.md"

??? example "Código del problema 7.2"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap07/problemas/problema_7_2.cir"
        ```

    === "Python"

        ```python title="problema_7_2.py"
        --8<-- "src/course/respuestas/cap07/problemas/problema_7_2.py"
        ```

    === "Octave"

        ```matlab title="problema_7_2.m"
        --8<-- "src/course/respuestas/cap07/problemas/problema_7_2.m"
        ```

</div>

<div class="problema" id="p7-3" markdown>

[![Figura 7.83 del libro](img/cap07/fig-7-83.png){ align=right width="160" loading="lazy" }](img/cap07/fig-7-83.png)

**7.3** — RTh = 32.22 kΩ; τ = 3.222 µs

τ = RTh·C con la resistencia equivalente vista desde el capacitor.

??? note "Desarrollo del problema 7.3"

    --8<-- "src/course/respuestas/cap07/desarrollo/problema_7_3.md"

??? example "Código del problema 7.3"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap07/problemas/problema_7_3.cir"
        ```

    === "Python"

        ```python title="problema_7_3.py"
        --8<-- "src/course/respuestas/cap07/problemas/problema_7_3.py"
        ```

    === "Octave"

        ```matlab title="problema_7_3.m"
        --8<-- "src/course/respuestas/cap07/problemas/problema_7_3.m"
        ```

</div>

<div class="problema" id="p7-4" markdown>

[![Figura 7.84 del libro](img/cap07/fig-7-84.png){ align=right width="160" loading="lazy" }](img/cap07/fig-7-84.png)

**7.4** — τ = 0.02 s; v(0+) = 40 V; v(∞) = 0 V; v(t) = $40e^{-50t}$ V

v(0) = 40 V (capacitor abierto en cd); descarga en 2 kΩ con τ = RC.

??? note "Desarrollo del problema 7.4"

    --8<-- "src/course/respuestas/cap07/desarrollo/problema_7_4.md"

??? example "Código del problema 7.4"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap07/problemas/problema_7_4.cir"
        ```

    === "Python"

        ```python title="problema_7_4.py"
        --8<-- "src/course/respuestas/cap07/problemas/problema_7_4.py"
        ```

    === "Octave"

        ```matlab title="problema_7_4.m"
        --8<-- "src/course/respuestas/cap07/problemas/problema_7_4.m"
        ```

</div>

<div class="problema" id="p7-5" markdown>

[![Figura 7.85 del libro](img/cap07/fig-7-85.png){ align=right width="160" loading="lazy" }](img/cap07/fig-7-85.png)

**7.5** — vC(0) = 16 V; τ = 3 s; i(0+) = 1.778 A; i(∞) = 0 A; i(t) = $1.778e^{-t/3}$ A

vC(0) por divisor de tensión; al abrirse la llave el capacitor se descarga en 5 + 4 Ω; i = vC/9.

??? note "Desarrollo del problema 7.5"

    --8<-- "src/course/respuestas/cap07/desarrollo/problema_7_5.md"

??? example "Código del problema 7.5"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap07/problemas/problema_7_5.cir"
        ```

    === "Python"

        ```python title="problema_7_5.py"
        --8<-- "src/course/respuestas/cap07/problemas/problema_7_5.py"
        ```

    === "Octave"

        ```matlab title="problema_7_5.m"
        --8<-- "src/course/respuestas/cap07/problemas/problema_7_5.m"
        ```

</div>

<div class="problema" id="p7-6" markdown>

[![Figura 7.86 del libro](img/cap07/fig-7-86.png){ align=right width="160" loading="lazy" }](img/cap07/fig-7-86.png)

**7.6** — τ = 0.08 s; v(0+) = 4 V; v(∞) = 0 V; v(t) = $4e^{-12.5t}$ V

v(0) por divisor de tensión; después, descarga en 2 kΩ con τ = RC.

??? note "Desarrollo del problema 7.6"

    --8<-- "src/course/respuestas/cap07/desarrollo/problema_7_6.md"

??? example "Código del problema 7.6"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap07/problemas/problema_7_6.cir"
        ```

    === "Python"

        ```python title="problema_7_6.py"
        --8<-- "src/course/respuestas/cap07/problemas/problema_7_6.py"
        ```

    === "Octave"

        ```matlab title="problema_7_6.m"
        --8<-- "src/course/respuestas/cap07/problemas/problema_7_6.m"
        ```

</div>

<div class="problema" id="p7-7" markdown>

[![Figura 7.87 del libro](img/cap07/fig-7-87.png){ align=right width="160" loading="lazy" }](img/cap07/fig-7-87.png)

**7.7** — τ = 24 s; vo(0+) = 8 V; vo(∞) = 7.2 V; vo(t) = $7.2 + 0.8e^{-t/24}$ V

Divisor de tensión antes y después; τ = (20 kΩ∥30 kΩ)·C. *Nota: El polo común de la llave está en el cable que une el 20 kΩ con el capacitor, así que la fuente sigue conectada: no es una descarga pura sino el paso de un divisor (8 V) a otro (7.2 V).*

??? note "Desarrollo del problema 7.7"

    --8<-- "src/course/respuestas/cap07/desarrollo/problema_7_7.md"

??? example "Código del problema 7.7"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap07/problemas/problema_7_7.cir"
        ```

    === "Python"

        ```python title="problema_7_7.py"
        --8<-- "src/course/respuestas/cap07/problemas/problema_7_7.py"
        ```

    === "Octave"

        ```matlab title="problema_7_7.m"
        --8<-- "src/course/respuestas/cap07/problemas/problema_7_7.m"
        ```

</div>

<div class="problema" id="p7-8" markdown>

[![Figura 7.88 del libro](img/cap07/fig-7-88.png){ align=right width="160" loading="lazy" }](img/cap07/fig-7-88.png)

**7.8** — a) R = 50 Ω; a) C = 5 mF; b) τ = 0.25 s; c) w(0) = 0.25 J; d) t 50 % = 86.64 ms

R = v/i, C = τ/R; la energía es proporcional a v², que decae con constante τ/2.

??? note "Desarrollo del problema 7.8"

    --8<-- "src/course/respuestas/cap07/desarrollo/problema_7_8.md"

??? example "Código del problema 7.8"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap07/problemas/problema_7_8.cir"
        ```

    === "Python"

        ```python title="problema_7_8.py"
        --8<-- "src/course/respuestas/cap07/problemas/problema_7_8.py"
        ```

    === "Octave"

        ```matlab title="problema_7_8.m"
        --8<-- "src/course/respuestas/cap07/problemas/problema_7_8.m"
        ```

</div>

<div class="problema" id="p7-9" markdown>

[![Figura 7.89 del libro](img/cap07/fig-7-89.png){ align=right width="160" loading="lazy" }](img/cap07/fig-7-89.png)

**7.9** — τ = 12 s; vo(0+) = 4 V; vo(∞) = 0 V; vo(t) = $4e^{-t/12}$ V

vo(0) por divisor de tensión; descarga en 4 kΩ.

??? note "Desarrollo del problema 7.9"

    --8<-- "src/course/respuestas/cap07/desarrollo/problema_7_9.md"

??? example "Código del problema 7.9"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap07/problemas/problema_7_9.cir"
        ```

    === "Python"

        ```python title="problema_7_9.py"
        --8<-- "src/course/respuestas/cap07/problemas/problema_7_9.py"
        ```

    === "Octave"

        ```matlab title="problema_7_9.m"
        --8<-- "src/course/respuestas/cap07/problemas/problema_7_9.m"
        ```

</div>

<div class="problema" id="p7-10" markdown>

[![Figura 7.90 del libro](img/cap07/fig-7-90.png){ align=right width="160" loading="lazy" }](img/cap07/fig-7-90.png)

**7.10** — τ = 0.06 s; vo(0+) = 9 V; vo(∞) = 0 V; vo(t) = $9e^{-16.67t}$ V; t a un tercio = 65.92 ms

vo(0) por divisor de tensión; descarga en 3 kΩ; e^(−t/τ) = 1/3 da t = τ·ln 3.

??? note "Desarrollo del problema 7.10"

    --8<-- "src/course/respuestas/cap07/desarrollo/problema_7_10.md"

??? example "Código del problema 7.10"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap07/problemas/problema_7_10.cir"
        ```

    === "Python"

        ```python title="problema_7_10.py"
        --8<-- "src/course/respuestas/cap07/problemas/problema_7_10.py"
        ```

    === "Octave"

        ```matlab title="problema_7_10.m"
        --8<-- "src/course/respuestas/cap07/problemas/problema_7_10.m"
        ```

</div>

## Sección 7.3

<div class="problema" id="p7-11" markdown>

[![Figura 7.91 del libro](img/cap07/fig-7-91.png){ align=right width="160" loading="lazy" }](img/cap07/fig-7-91.png)

**7.11** — τ = 0.3333 s; io(0+) = 1.412 A; io(∞) = 0 A; io(t) = $1.412e^{-3t}$ A

io(0) con el inductor en cortocircuito; después el inductor ve 4 + 8 Ω, τ = L/R.

??? note "Desarrollo del problema 7.11"

    --8<-- "src/course/respuestas/cap07/desarrollo/problema_7_11.md"

??? example "Código del problema 7.11"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap07/problemas/problema_7_11.cir"
        ```

    === "Python"

        ```python title="problema_7_11.py"
        --8<-- "src/course/respuestas/cap07/problemas/problema_7_11.py"
        ```

    === "Octave"

        ```matlab title="problema_7_11.m"
        --8<-- "src/course/respuestas/cap07/problemas/problema_7_11.m"
        ```

</div>

<div class="problema" id="p7-12" markdown>

[![Figura 7.92 del libro](img/cap07/fig-7-92.png){ align=right width="160" loading="lazy" }](img/cap07/fig-7-92.png)

**7.12** — τ = 0.5 s; i(0+) = 4 A; i(∞) = 0 A; i(t) = $4e^{-2t}$ A

El inductor en cortocircuito toma toda la corriente de 12 V/3 Ω; después se descarga en 4 Ω.

??? note "Desarrollo del problema 7.12"

    --8<-- "src/course/respuestas/cap07/desarrollo/problema_7_12.md"

??? example "Código del problema 7.12"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap07/problemas/problema_7_12.cir"
        ```

    === "Python"

        ```python title="problema_7_12.py"
        --8<-- "src/course/respuestas/cap07/problemas/problema_7_12.py"
        ```

    === "Octave"

        ```matlab title="problema_7_12.m"
        --8<-- "src/course/respuestas/cap07/problemas/problema_7_12.m"
        ```

</div>

<div class="problema" id="p7-13" markdown>

[![Figura 7.93 del libro](img/cap07/fig-7-93.png){ align=right width="160" loading="lazy" }](img/cap07/fig-7-93.png)

**7.13** — a) R = 5 kΩ; a) L = 5 H; a) τ = 1 ms; b) w = 25.28 µJ

R = v/i, L = Rτ; la potencia v·i = 80e^(−2000t) mW se integra de 0 a 0.5 ms.

??? note "Desarrollo del problema 7.13"

    --8<-- "src/course/respuestas/cap07/desarrollo/problema_7_13.md"

??? example "Código del problema 7.13"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap07/problemas/problema_7_13.cir"
        ```

    === "Python"

        ```python title="problema_7_13.py"
        --8<-- "src/course/respuestas/cap07/problemas/problema_7_13.py"
        ```

    === "Octave"

        ```matlab title="problema_7_13.m"
        --8<-- "src/course/respuestas/cap07/problemas/problema_7_13.m"
        ```

</div>

<div class="problema" id="p7-14" markdown>

[![Figura 7.94 del libro](img/cap07/fig-7-94.png){ align=right width="160" loading="lazy" }](img/cap07/fig-7-94.png)

**7.14** — RTh = 24 kΩ; τ = 0.2083 µs

τ = L/RTh con la resistencia vista desde el inductor.

??? note "Desarrollo del problema 7.14"

    --8<-- "src/course/respuestas/cap07/desarrollo/problema_7_14.md"

??? example "Código del problema 7.14"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap07/problemas/problema_7_14.cir"
        ```

    === "Python"

        ```python title="problema_7_14.py"
        --8<-- "src/course/respuestas/cap07/problemas/problema_7_14.py"
        ```

    === "Octave"

        ```matlab title="problema_7_14.m"
        --8<-- "src/course/respuestas/cap07/problemas/problema_7_14.m"
        ```

</div>

<div class="problema" id="p7-15" markdown>

[![Figura 7.95 del libro](img/cap07/fig-7-95.png){ align=right width="160" loading="lazy" }](img/cap07/fig-7-95.png)

**7.15** — a) τ = 0.25 s; b) τ = 0.5 ms

τ = L/RTh; en a) los resistores de arriba están en paralelo y forman un lazo con 12 Ω.

??? note "Desarrollo del problema 7.15"

    --8<-- "src/course/respuestas/cap07/desarrollo/problema_7_15.md"

??? example "Código del problema 7.15"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap07/problemas/problema_7_15.cir"
        ```

    === "Python"

        ```python title="problema_7_15.py"
        --8<-- "src/course/respuestas/cap07/problemas/problema_7_15.py"
        ```

    === "Octave"

        ```matlab title="problema_7_15.m"
        --8<-- "src/course/respuestas/cap07/problemas/problema_7_15.m"
        ```

</div>

<div class="problema" id="p7-16" markdown>

[![Figura 7.96 del libro](img/cap07/fig-7-96.png){ align=right width="160" loading="lazy" }](img/cap07/fig-7-96.png)

**7.16** — a) τ = $\dfrac{L}{R_2 + R_1R_3/(R_1+R_3)}$; b) τ = $\dfrac{L_1L_2/(L_1+L_2)}{R_3 + R_1R_2/(R_1+R_2)}$

τ = Leq/RTh; en b) L1 y L2 están en paralelo, igual que R1 y R2, y R3 queda en serie con ellos.

??? note "Desarrollo del problema 7.16"

    --8<-- "src/course/respuestas/cap07/desarrollo/problema_7_16.md"

??? example "Código del problema 7.16"

    === "Python"

        ```python title="problema_7_16.py"
        --8<-- "src/course/respuestas/cap07/problemas/problema_7_16.py"
        ```

    === "Octave"

        ```matlab title="problema_7_16.m"
        --8<-- "src/course/respuestas/cap07/problemas/problema_7_16.m"
        ```

</div>

<div class="problema" id="p7-17" markdown>

[![Figura 7.97 del libro](img/cap07/fig-7-97.png){ align=right width="160" loading="lazy" }](img/cap07/fig-7-97.png)

**7.17** — τ = 0.0625 s; vo(0+) = −2 V; vo(∞) = 0 V; vo(t) = $-2e^{-16t}$ V; i(t) = $2e^{-16t}$ A

Con la fuente en cortocircuito el inductor ve 1 + 3 Ω; vo es la caída en el 1 Ω, vo = −i·1 Ω.

??? note "Desarrollo del problema 7.17"

    --8<-- "src/course/respuestas/cap07/desarrollo/problema_7_17.md"

??? example "Código del problema 7.17"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap07/problemas/problema_7_17.cir"
        ```

    === "Python"

        ```python title="problema_7_17.py"
        --8<-- "src/course/respuestas/cap07/problemas/problema_7_17.py"
        ```

    === "Octave"

        ```matlab title="problema_7_17.m"
        --8<-- "src/course/respuestas/cap07/problemas/problema_7_17.m"
        ```

</div>

<div class="problema" id="p7-18" markdown>

[![Figura 7.98 del libro](img/cap07/fig-7-98.png){ align=right width="160" loading="lazy" }](img/cap07/fig-7-98.png)

**7.18** — τ = 0.3333 s; vo(0+) = 1.2 V; vo(∞) = 0 V; vo(t) = $1.2e^{-3t}$ V; i(t) = $e^{-3t}$ A

Con v = 0 el inductor ve 2 Ω∥3 Ω; la corriente del inductor se reparte entre 2 Ω y 3 Ω.

??? note "Desarrollo del problema 7.18"

    --8<-- "src/course/respuestas/cap07/desarrollo/problema_7_18.md"

??? example "Código del problema 7.18"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap07/problemas/problema_7_18.cir"
        ```

    === "Python"

        ```python title="problema_7_18.py"
        --8<-- "src/course/respuestas/cap07/problemas/problema_7_18.py"
        ```

    === "Octave"

        ```matlab title="problema_7_18.m"
        --8<-- "src/course/respuestas/cap07/problemas/problema_7_18.m"
        ```

</div>

<div class="problema" id="p7-19" markdown>

[![Figura 7.99 del libro](img/cap07/fig-7-99.png){ align=right width="160" loading="lazy" }](img/cap07/fig-7-99.png)

**7.19** — τ = 0.2 s; i(0+) = 2 A; i(∞) = 0 A; i(t) = $2e^{-5t}$ A

LCK en b: i = 0.5i + vb/40, vb = 20i; la resistencia equivalente vista por L es 10 + 20 Ω.

??? note "Desarrollo del problema 7.19"

    --8<-- "src/course/respuestas/cap07/desarrollo/problema_7_19.md"

??? example "Código del problema 7.19"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap07/problemas/problema_7_19.cir"
        ```

    === "Python"

        ```python title="problema_7_19.py"
        --8<-- "src/course/respuestas/cap07/problemas/problema_7_19.py"
        ```

    === "Octave"

        ```matlab title="problema_7_19.m"
        --8<-- "src/course/respuestas/cap07/problemas/problema_7_19.m"
        ```

</div>

<div class="problema" id="p7-20" markdown>

[![Figura 7.100 del libro](img/cap07/fig-7-100.png){ align=right width="160" loading="lazy" }](img/cap07/fig-7-100.png)

**7.20** — a) L = 0.08 H; a) R = 4 Ω; b) τ = 20 ms; c) w(0) = 36 J; d) fracción en 10 ms = 0.6321

R = v/i, L = Rτ; la energía del inductor decae con e^(−2t/τ).

??? note "Desarrollo del problema 7.20"

    --8<-- "src/course/respuestas/cap07/desarrollo/problema_7_20.md"

??? example "Código del problema 7.20"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap07/problemas/problema_7_20.cir"
        ```

    === "Python"

        ```python title="problema_7_20.py"
        --8<-- "src/course/respuestas/cap07/problemas/problema_7_20.py"
        ```

    === "Octave"

        ```matlab title="problema_7_20.m"
        --8<-- "src/course/respuestas/cap07/problemas/problema_7_20.m"
        ```

</div>

<div class="problema" id="p7-21" markdown>

[![Figura 7.101 del libro](img/cap07/fig-7-101.png){ align=right width="160" loading="lazy" }](img/cap07/fig-7-101.png)

**7.21** — R = 13.33 Ω

Energía Li²/2 = 1 J da i = 1 A; Thevenin en a y el inductor en cortocircuito en cd.

??? note "Desarrollo del problema 7.21"

    --8<-- "src/course/respuestas/cap07/desarrollo/problema_7_21.md"

??? example "Código del problema 7.21"

    === "Python"

        ```python title="problema_7_21.py"
        --8<-- "src/course/respuestas/cap07/problemas/problema_7_21.py"
        ```

    === "Octave"

        ```matlab title="problema_7_21.m"
        --8<-- "src/course/respuestas/cap07/problemas/problema_7_21.m"
        ```

</div>

<div class="problema" id="p7-22" markdown>

[![Figura 7.102 del libro](img/cap07/fig-7-102.png){ align=right width="160" loading="lazy" }](img/cap07/fig-7-102.png)

**7.22** — τ = 0.4 s; i(0+) = 10 A; i(∞) = 0 A; i(t) = $10e^{-2.5t}$ A; v(t) = $-40e^{-2.5t}$ V

τ = L/(1 + 5∥20) Ω; la corriente vuelve por 5∥20 Ω, así que v = −4i.

??? note "Desarrollo del problema 7.22"

    --8<-- "src/course/respuestas/cap07/desarrollo/problema_7_22.md"

??? example "Código del problema 7.22"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap07/problemas/problema_7_22.cir"
        ```

    === "Python"

        ```python title="problema_7_22.py"
        --8<-- "src/course/respuestas/cap07/problemas/problema_7_22.py"
        ```

    === "Octave"

        ```matlab title="problema_7_22.m"
        --8<-- "src/course/respuestas/cap07/problemas/problema_7_22.m"
        ```

</div>

<div class="problema" id="p7-23" markdown>

[![Figura 7.103 del libro](img/cap07/fig-7-103.png){ align=right width="160" loading="lazy" }](img/cap07/fig-7-103.png)

**7.23** — τ = 0.25 s; vo(0+) = 2 V; vo(∞) = 0 V; vo(t) = $2e^{-4t}$ V; vx(t) = $0.5e^{-4t}$ V

El inductor ve 2 Ω∥(3 + 1) Ω; vx se obtiene del divisor 1/(3 + 1) aplicado a vo.

??? note "Desarrollo del problema 7.23"

    --8<-- "src/course/respuestas/cap07/desarrollo/problema_7_23.md"

??? example "Código del problema 7.23"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap07/problemas/problema_7_23.cir"
        ```

    === "Python"

        ```python title="problema_7_23.py"
        --8<-- "src/course/respuestas/cap07/problemas/problema_7_23.py"
        ```

    === "Octave"

        ```matlab title="problema_7_23.m"
        --8<-- "src/course/respuestas/cap07/problemas/problema_7_23.m"
        ```

</div>

## Sección 7.4

<div class="problema" id="p7-24" markdown>

**7.24** — a) v(t) = $-5u(t)$; b) i(t) = $-10u(t-1) + 20u(t-3) - 10u(t-5)$; c) x(t) = $r(t-1) - r(t-2) - r(t-3) + r(t-4)$; d) y(t) = $2u(-t) - 5u(t) + 5u(t-1)$

Cada cambio de valor es un escalón y cada cambio de pendiente una rampa, desplazados al instante en que ocurren. *Nota: d) también se escribe 2 − 7u(t) + 5u(t − 1).*

??? note "Desarrollo del problema 7.24"

    --8<-- "src/course/respuestas/cap07/desarrollo/problema_7_24.md"

??? example "Código del problema 7.24"

    === "Python"

        ```python title="problema_7_24.py"
        --8<-- "src/course/respuestas/cap07/problemas/problema_7_24.py"
        ```

    === "Octave"

        ```matlab title="problema_7_24.m"
        --8<-- "src/course/respuestas/cap07/problemas/problema_7_24.m"
        ```

</div>

<div class="problema" id="p7-25" markdown>

**7.25** — a) i(t) = 0 para t < −2, 1 para −2 < t < 2, 2 para t > 2 (dos saltos de 1); b) v(t) = rampa $t$ para 0 < t < 3, 3 para 3 < t < 5, 7 para 5 < t < 8, −1 para t > 8

Se suman los términos tramo por tramo, en los instantes donde cambia alguno.

??? note "Desarrollo del problema 7.25"

    --8<-- "src/course/respuestas/cap07/desarrollo/problema_7_25.md"

??? example "Código del problema 7.25"

    === "Python"

        ```python title="problema_7_25.py"
        --8<-- "src/course/respuestas/cap07/problemas/problema_7_25.py"
        ```

    === "Octave"

        ```matlab title="problema_7_25.m"
        --8<-- "src/course/respuestas/cap07/problemas/problema_7_25.m"
        ```

</div>

<div class="problema" id="p7-26" markdown>

[![Figura 7.104 del libro](img/cap07/fig-7-104.png){ align=right width="160" loading="lazy" }](img/cap07/fig-7-104.png)

**7.26** — a) v1(t) = $u(t+1) - 2u(t) + u(t-1)$; b) v2(t) = $2u(t-2) - r(t-2) + r(t-4)$; c) v3(t) = $2u(t-2) + 2u(t-4) - 4u(t-6)$; d) v4(t) = $-u(t-1) - r(t-1) + r(t-2) + 2u(t-2)$

Saltos con escalones y cambios de pendiente con rampas desplazadas. *Nota: b) es (4 − t)[u(t − 2) − u(t − 4)] y d) es −t[u(t − 1) − u(t − 2)].*

??? note "Desarrollo del problema 7.26"

    --8<-- "src/course/respuestas/cap07/desarrollo/problema_7_26.md"

??? example "Código del problema 7.26"

    === "Python"

        ```python title="problema_7_26.py"
        --8<-- "src/course/respuestas/cap07/problemas/problema_7_26.py"
        ```

    === "Octave"

        ```matlab title="problema_7_26.m"
        --8<-- "src/course/respuestas/cap07/problemas/problema_7_26.m"
        ```

</div>

<div class="problema" id="p7-27" markdown>

[![Figura 7.105 del libro](img/cap07/fig-7-105.png){ align=right width="160" loading="lazy" }](img/cap07/fig-7-105.png)

**7.27** — v(t) = $5u(t+1) + 10u(t) - 25u(t-1) + 15u(t-2)$ V

Cada salto de la escalera es un escalón con la altura del salto.

??? note "Desarrollo del problema 7.27"

    --8<-- "src/course/respuestas/cap07/desarrollo/problema_7_27.md"

??? example "Código del problema 7.27"

    === "Python"

        ```python title="problema_7_27.py"
        --8<-- "src/course/respuestas/cap07/problemas/problema_7_27.py"
        ```

    === "Octave"

        ```matlab title="problema_7_27.m"
        --8<-- "src/course/respuestas/cap07/problemas/problema_7_27.m"
        ```

</div>

<div class="problema" id="p7-28" markdown>

**7.28** — i(t) = 0 para t < 0, $t$ para 0 < t < 1, 1 para 1 < t < 2, $2-t$ para 2 < t < 3, −1 para 3 < t < 4, 0 para t > 4

Suma de los términos en cada intervalo entre instantes de cambio.

??? note "Desarrollo del problema 7.28"

    --8<-- "src/course/respuestas/cap07/desarrollo/problema_7_28.md"

??? example "Código del problema 7.28"

    === "Python"

        ```python title="problema_7_28.py"
        --8<-- "src/course/respuestas/cap07/problemas/problema_7_28.py"
        ```

    === "Octave"

        ```matlab title="problema_7_28.m"
        --8<-- "src/course/respuestas/cap07/problemas/problema_7_28.m"
        ```

</div>

<div class="problema" id="p7-29" markdown>

**7.29** — a) x(t) = 0 para t < 1; en t = 1 salta a $10e^{-1}$ = 3.679 y decae como $10e^{-t}$; b) y(t) = 0 para t < 0; en t = 0 salta a $10e$ = 27.18 y decae como $10e^{-(t-1)}$; c) z(t) = $\cos(4)\,\delta(t-1) = -0.6536\,\delta(t-1)$: un impulso negativo en t = 1

El escalón fija dónde empieza la exponencial; la propiedad f(t)δ(t − a) = f(a)δ(t − a) en c).

??? note "Desarrollo del problema 7.29"

    --8<-- "src/course/respuestas/cap07/desarrollo/problema_7_29.md"

??? example "Código del problema 7.29"

    === "Python"

        ```python title="problema_7_29.py"
        --8<-- "src/course/respuestas/cap07/problemas/problema_7_29.py"
        ```

    === "Octave"

        ```matlab title="problema_7_29.m"
        --8<-- "src/course/respuestas/cap07/problemas/problema_7_29.m"
        ```

</div>

<div class="problema" id="p7-30" markdown>

**7.30** — a) = 4; b) = −1

Propiedad de selección: la integral vale el resto del integrando en el instante del impulso.

??? note "Desarrollo del problema 7.30"

    --8<-- "src/course/respuestas/cap07/desarrollo/problema_7_30.md"

??? example "Código del problema 7.30"

    === "Python"

        ```python title="problema_7_30.py"
        --8<-- "src/course/respuestas/cap07/problemas/problema_7_30.py"
        ```

    === "Octave"

        ```matlab title="problema_7_30.m"
        --8<-- "src/course/respuestas/cap07/problemas/problema_7_30.m"
        ```

</div>

<div class="problema" id="p7-31" markdown>

**7.31** — a) = $1.125\times 10^{-7}$; b) = 7

Propiedad de selección del impulso en t = 2 y en t = 0.

??? note "Desarrollo del problema 7.31"

    --8<-- "src/course/respuestas/cap07/desarrollo/problema_7_31.md"

??? example "Código del problema 7.31"

    === "Python"

        ```python title="problema_7_31.py"
        --8<-- "src/course/respuestas/cap07/problemas/problema_7_31.py"
        ```

    === "Octave"

        ```matlab title="problema_7_31.m"
        --8<-- "src/course/respuestas/cap07/problemas/problema_7_31.m"
        ```

</div>

<div class="problema" id="p7-32" markdown>

**7.32** — a) = $t-1$ para t > 0 (y −1 para t < 0), es decir $r(t)-1$; b) = 4.5; c) = 16

a) el escalón vale 1 a partir de 0; b) área del triángulo bajo la rampa de 1 a 4; c) selección en t = 2, dentro del intervalo de integración.

??? note "Desarrollo del problema 7.32"

    --8<-- "src/course/respuestas/cap07/desarrollo/problema_7_32.md"

??? example "Código del problema 7.32"

    === "Python"

        ```python title="problema_7_32.py"
        --8<-- "src/course/respuestas/cap07/problemas/problema_7_32.py"
        ```

    === "Octave"

        ```matlab title="problema_7_32.m"
        --8<-- "src/course/respuestas/cap07/problemas/problema_7_32.m"
        ```

</div>

<div class="problema" id="p7-33" markdown>

**7.33** — i(t) = $2u(t-2)$ A

i = (1/L)∫v dt; la integral de un impulso es un escalón: 20 mV·s/10 mH = 2 A.

??? note "Desarrollo del problema 7.33"

    --8<-- "src/course/respuestas/cap07/desarrollo/problema_7_33.md"

??? example "Código del problema 7.33"

    === "Python"

        ```python title="problema_7_33.py"
        --8<-- "src/course/respuestas/cap07/problemas/problema_7_33.py"
        ```

    === "Octave"

        ```matlab title="problema_7_33.m"
        --8<-- "src/course/respuestas/cap07/problemas/problema_7_33.m"
        ```

</div>

<div class="problema" id="p7-34" markdown>

**7.34** — a) = $\delta(t-1)$; b) = $u(t-6)$; c) = $4\cos(4t)\,u(t-3) -0.5366\,\delta(t-3)$

a) u(t − 1)u(t + 1) = u(t − 1); b) r(t − 6)u(t − 2) = r(t − 6); c) regla del producto y f(t)δ(t − 3) = f(3)δ(t − 3), con sen 12 = −0.5366.

??? note "Desarrollo del problema 7.34"

    --8<-- "src/course/respuestas/cap07/desarrollo/problema_7_34.md"

??? example "Código del problema 7.34"

    === "Python"

        ```python title="problema_7_34.py"
        --8<-- "src/course/respuestas/cap07/problemas/problema_7_34.py"
        ```

    === "Octave"

        ```matlab title="problema_7_34.m"
        --8<-- "src/course/respuestas/cap07/problemas/problema_7_34.m"
        ```

</div>

<div class="problema" id="p7-35" markdown>

**7.35** — a) v(t) = $-e^{-2t}$ V; b) i(t) = $2e^{1.5t}$

Ecuación homogénea: x = x(0)e^(st), con s = −2 en a) y s = 3/2 en b). *Nota: b) crece sin límite: el coeficiente positivo corresponde a una resistencia equivalente negativa.*

??? note "Desarrollo del problema 7.35"

    --8<-- "src/course/respuestas/cap07/desarrollo/problema_7_35.md"

??? example "Código del problema 7.35"

    === "Python"

        ```python title="problema_7_35.py"
        --8<-- "src/course/respuestas/cap07/problemas/problema_7_35.py"
        ```

    === "Octave"

        ```matlab title="problema_7_35.m"
        --8<-- "src/course/respuestas/cap07/problemas/problema_7_35.m"
        ```

</div>

<div class="problema" id="p7-36" markdown>

**7.36** — a) v(t) = $1 - e^{-t}$; b) v(t) = $-3 - 3e^{t/2}$

Solución particular constante más la homogénea, con la constante fijada por v(0).

??? note "Desarrollo del problema 7.36"

    --8<-- "src/course/respuestas/cap07/desarrollo/problema_7_36.md"

??? example "Código del problema 7.36"

    === "Python"

        ```python title="problema_7_36.py"
        --8<-- "src/course/respuestas/cap07/problemas/problema_7_36.py"
        ```

    === "Octave"

        ```matlab title="problema_7_36.m"
        --8<-- "src/course/respuestas/cap07/problemas/problema_7_36.m"
        ```

</div>

<div class="problema" id="p7-37" markdown>

**7.37** — a) τ = 4 s; b) v(∞) = 10 V; c) v(t) = $10 - 8e^{-t/4}$ V

Forma τ dv/dt + v = v(∞): τ = 4 s y v(∞) = 10 V; v(t) = v(∞) + [v(0) − v(∞)]e^(−t/τ).

??? note "Desarrollo del problema 7.37"

    --8<-- "src/course/respuestas/cap07/desarrollo/problema_7_37.md"

??? example "Código del problema 7.37"

    === "Python"

        ```python title="problema_7_37.py"
        --8<-- "src/course/respuestas/cap07/problemas/problema_7_37.py"
        ```

    === "Octave"

        ```matlab title="problema_7_37.m"
        --8<-- "src/course/respuestas/cap07/problemas/problema_7_37.m"
        ```

</div>

<div class="problema" id="p7-38" markdown>

**7.38** — τ = 0.3333 s; i(0+) = 0 A; i(∞) = 0.6667 A; i(t) = $0.6667 - 0.6667e^{-3t}$ A

τ = 1/3 s e i(∞) = 2/3 A; respuesta de escalón desde cero.

??? note "Desarrollo del problema 7.38"

    --8<-- "src/course/respuestas/cap07/desarrollo/problema_7_38.md"

??? example "Código del problema 7.38"

    === "Python"

        ```python title="problema_7_38.py"
        --8<-- "src/course/respuestas/cap07/problemas/problema_7_38.py"
        ```

    === "Octave"

        ```matlab title="problema_7_38.m"
        --8<-- "src/course/respuestas/cap07/problemas/problema_7_38.m"
        ```

</div>

## Sección 7.5

<div class="problema" id="p7-39" markdown>

[![Figura 7.106 del libro](img/cap07/fig-7-106.png){ align=right width="160" loading="lazy" }](img/cap07/fig-7-106.png)

**7.39** — a) v, t < 0 = 4 V; a) τ = 8 s; a) v(t), t > 0 = $20 - 16e^{-t/8}$ V; b) v, t < 0 = 4 V; b) τ = 6 s; b) v(t), t > 0 = $12 - 8e^{-t/6}$ V

Valores de cd antes y después de la maniobra (capacitor abierto) y τ = RTh·C. *Nota: En a) la llave se abre en t = 0 y en b) se cierra, según el sentido de las flechas. En b), antes, la fuente de 2 A fija 8 V sobre 4 Ω y v = 12 − 8 = 4 V; después la llave pone en cortocircuito 4 Ω y 2 A.*

??? note "Desarrollo del problema 7.39"

    --8<-- "src/course/respuestas/cap07/desarrollo/problema_7_39.md"

??? example "Código del problema 7.39"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap07/problemas/problema_7_39.cir"
        ```

    === "Python"

        ```python title="problema_7_39.py"
        --8<-- "src/course/respuestas/cap07/problemas/problema_7_39.py"
        ```

    === "Octave"

        ```matlab title="problema_7_39.m"
        --8<-- "src/course/respuestas/cap07/problemas/problema_7_39.m"
        ```

</div>

<div class="problema" id="p7-40" markdown>

[![Figura 7.107 del libro](img/cap07/fig-7-107.png){ align=right width="160" loading="lazy" }](img/cap07/fig-7-107.png)

**7.40** — a) v, t < 0 = 12 V; a) τ = 6 s; a) v(t), t > 0 = $4 + 8e^{-t/6}$ V; b) v, t < 0 = 12 V; b) v(t), t > 0 = $12$ V

Capacitor abierto en cd antes y después; τ = RTh·C. *Nota: a) Se toma que la llave pasa del contacto de 12 V al de 4 V, según la flecha. b) El cruce del cable del 2 Ω con el del 4 Ω se lee como unión (sin puente); en cd no circula corriente por 4 Ω, así que v = 6 A·2 Ω = 12 V con la llave abierta o cerrada y no hay transitorio.*

??? note "Desarrollo del problema 7.40"

    --8<-- "src/course/respuestas/cap07/desarrollo/problema_7_40.md"

??? example "Código del problema 7.40"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap07/problemas/problema_7_40.cir"
        ```

    === "Python"

        ```python title="problema_7_40.py"
        --8<-- "src/course/respuestas/cap07/problemas/problema_7_40.py"
        ```

    === "Octave"

        ```matlab title="problema_7_40.m"
        --8<-- "src/course/respuestas/cap07/problemas/problema_7_40.m"
        ```

</div>

<div class="problema" id="p7-41" markdown>

[![Figura 7.108 del libro](img/cap07/fig-7-108.png){ align=right width="160" loading="lazy" }](img/cap07/fig-7-108.png)

**7.41** — τ = 5 s; v(0+) = 0 V; v(∞) = 10 V; v(t) = $10 - 10e^{-t/5}$ V

v(0) = 0 (el capacitor se descargó en 30 Ω); Thevenin de 10 V y 5 Ω después.

??? note "Desarrollo del problema 7.41"

    --8<-- "src/course/respuestas/cap07/desarrollo/problema_7_41.md"

??? example "Código del problema 7.41"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap07/problemas/problema_7_41.cir"
        ```

    === "Python"

        ```python title="problema_7_41.py"
        --8<-- "src/course/respuestas/cap07/problemas/problema_7_41.py"
        ```

    === "Octave"

        ```matlab title="problema_7_41.m"
        --8<-- "src/course/respuestas/cap07/problemas/problema_7_41.m"
        ```

</div>

<div class="problema" id="p7-42" markdown>

[![Figura 7.109 del libro](img/cap07/fig-7-109.png){ align=right width="160" loading="lazy" }](img/cap07/fig-7-109.png)

**7.42** — a) τ = 4 s; a) vo(t) = $8 - 8e^{-t/4}$ V; b) τ = 12 s; b) vo(t) = $8e^{-t/12}$ V

a) carga desde 0 hacia el Thevenin de 8 V y 4/3 Ω; b) descarga de 8 V en 4 Ω.

??? note "Desarrollo del problema 7.42"

    --8<-- "src/course/respuestas/cap07/desarrollo/problema_7_42.md"

??? example "Código del problema 7.42"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap07/problemas/problema_7_42.cir"
        ```

    === "Python"

        ```python title="problema_7_42.py"
        --8<-- "src/course/respuestas/cap07/problemas/problema_7_42.py"
        ```

    === "Octave"

        ```matlab title="problema_7_42.m"
        --8<-- "src/course/respuestas/cap07/problemas/problema_7_42.m"
        ```

</div>

<div class="problema" id="p7-43" markdown>

[![Figura 7.110 del libro](img/cap07/fig-7-110.png){ align=right width="160" loading="lazy" }](img/cap07/fig-7-110.png)

**7.43** — i, t < 0 = 0.8 A; τ = 480 s; i(0+) = 0.8 A; i(∞) = 0 A; i(t) = $0.8e^{-t/480}$ A

Antes: LCK en a con el capacitor abierto, (80 − v)/40 + 0.5v/80 = v/80, v = 64 V. Después: la resistencia equivalente vista por C es v/(i − 0.5i) = 160 Ω.

??? note "Desarrollo del problema 7.43"

    --8<-- "src/course/respuestas/cap07/desarrollo/problema_7_43.md"

??? example "Código del problema 7.43"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap07/problemas/problema_7_43.cir"
        ```

    === "Python"

        ```python title="problema_7_43.py"
        --8<-- "src/course/respuestas/cap07/problemas/problema_7_43.py"
        ```

    === "Octave"

        ```matlab title="problema_7_43.m"
        --8<-- "src/course/respuestas/cap07/problemas/problema_7_43.m"
        ```

</div>

<div class="problema" id="p7-44" markdown>

[![Figura 7.111 del libro](img/cap07/fig-7-111.png){ align=right width="160" loading="lazy" }](img/cap07/fig-7-111.png)

**7.44** — τ = 4 s; i(0+) = −3 A; i(∞) = 0 A; i(t) = $-3e^{-t/4}$ A; v(t) = $4 + 6e^{-t/4}$ V

v del capacitor de 10 V a 4 V con τ = (6∥3)·2 s; i = C dv/dt.

??? note "Desarrollo del problema 7.44"

    --8<-- "src/course/respuestas/cap07/desarrollo/problema_7_44.md"

??? example "Código del problema 7.44"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap07/problemas/problema_7_44.cir"
        ```

    === "Python"

        ```python title="problema_7_44.py"
        --8<-- "src/course/respuestas/cap07/problemas/problema_7_44.py"
        ```

    === "Octave"

        ```matlab title="problema_7_44.m"
        --8<-- "src/course/respuestas/cap07/problemas/problema_7_44.m"
        ```

</div>

<div class="problema" id="p7-45" markdown>

[![Figura 7.112 del libro](img/cap07/fig-7-112.png){ align=right width="160" loading="lazy" }](img/cap07/fig-7-112.png)

**7.45** — τ = 0.03012 s; vo(0+) = 1 V; vo(∞) = 0.01198 V; vo(t) = $0.01198 + 0.988e^{-33.2t}$ V

Thevenin visto por el capacitor: 6·40/(20 040) V y 10 kΩ + 20 kΩ∥40 Ω. *Nota: Se usa el 40 Ω impreso; probablemente es 40 kΩ (errata), con lo que vo = 4 − 3e^(−14.29t) V y τ = 70 ms.*

??? note "Desarrollo del problema 7.45"

    --8<-- "src/course/respuestas/cap07/desarrollo/problema_7_45.md"

??? example "Código del problema 7.45"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap07/problemas/problema_7_45.cir"
        ```

    === "Python"

        ```python title="problema_7_45.py"
        --8<-- "src/course/respuestas/cap07/problemas/problema_7_45.py"
        ```

    === "Octave"

        ```matlab title="problema_7_45.m"
        --8<-- "src/course/respuestas/cap07/problemas/problema_7_45.m"
        ```

</div>

<div class="problema" id="p7-46" markdown>

[![Figura 7.113 del libro](img/cap07/fig-7-113.png){ align=right width="160" loading="lazy" }](img/cap07/fig-7-113.png)

**7.46** — τ = 2 s; v(0+) = 0 V; v(∞) = 30 V; v(t) = $30 - 30e^{-t/2}$ V

Transformación de fuente: 30 V con 6 Ω; τ = 8 Ω·0.25 F; v(0) = 0 porque is = 0 antes.

??? note "Desarrollo del problema 7.46"

    --8<-- "src/course/respuestas/cap07/desarrollo/problema_7_46.md"

??? example "Código del problema 7.46"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap07/problemas/problema_7_46.cir"
        ```

    === "Python"

        ```python title="problema_7_46.py"
        --8<-- "src/course/respuestas/cap07/problemas/problema_7_46.py"
        ```

    === "Octave"

        ```matlab title="problema_7_46.m"
        --8<-- "src/course/respuestas/cap07/problemas/problema_7_46.m"
        ```

</div>

<div class="problema" id="p7-47" markdown>

[![Figura 7.114 del libro](img/cap07/fig-7-114.png){ align=right width="160" loading="lazy" }](img/cap07/fig-7-114.png)

**7.47** — τ = 1 s; v(t), 0 < t < 1 = $24 - 24e^{-t}$ V; v(1) = 15.17 V; v(t), t > 1 = $30 - 14.83e^{-(t-1)}$ V

El capacitor ve 2 + 8 Ω; v(∞) = 24 V con la primera fuente y 6 + 24 V con las dos; se encadenan las dos respuestas de escalón.

??? note "Desarrollo del problema 7.47"

    --8<-- "src/course/respuestas/cap07/desarrollo/problema_7_47.md"

??? example "Código del problema 7.47"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap07/problemas/problema_7_47.cir"
        ```

    === "Python"

        ```python title="problema_7_47.py"
        --8<-- "src/course/respuestas/cap07/problemas/problema_7_47.py"
        ```

    === "Octave"

        ```matlab title="problema_7_47.m"
        --8<-- "src/course/respuestas/cap07/problemas/problema_7_47.m"
        ```

</div>

<div class="problema" id="p7-48" markdown>

[![Figura 7.115 del libro](img/cap07/fig-7-115.png){ align=right width="160" loading="lazy" }](img/cap07/fig-7-115.png)

**7.48** — v, t < 0 = 10 V; i, t < 0 = 0 A; v(t), t > 0 = $10e^{-t/3}$ V; i(t), t > 0 = $-0.3333e^{-t/3}$ A; τ = 3 s

Antes: 1 A en 10 Ω, capacitor abierto. Después la fuente se apaga y C se descarga en 30 Ω; i = C dv/dt.

??? note "Desarrollo del problema 7.48"

    --8<-- "src/course/respuestas/cap07/desarrollo/problema_7_48.md"

??? example "Código del problema 7.48"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap07/problemas/problema_7_48.cir"
        ```

    === "Python"

        ```python title="problema_7_48.py"
        --8<-- "src/course/respuestas/cap07/problemas/problema_7_48.py"
        ```

    === "Octave"

        ```matlab title="problema_7_48.m"
        --8<-- "src/course/respuestas/cap07/problemas/problema_7_48.m"
        ```

</div>

<div class="problema" id="p7-49" markdown>

[![Figura 7.116 del libro](img/cap07/fig-7-116.png){ align=right width="160" loading="lazy" }](img/cap07/fig-7-116.png)

**7.49** — τ = 5 s; v(t), 0 < t < 1 = $8 - 8e^{-t/5}$ V; v(1) = 1.45 V; v(t), t > 1 = $1.45e^{-(t-1)/5}$ V

Pulso = 2u(t) − 2u(t − 1): carga hacia 8 V con τ = 10 Ω·0.5 F y descarga desde v(1).

??? note "Desarrollo del problema 7.49"

    --8<-- "src/course/respuestas/cap07/desarrollo/problema_7_49.md"

??? example "Código del problema 7.49"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap07/problemas/problema_7_49.cir"
        ```

    === "Python"

        ```python title="problema_7_49.py"
        --8<-- "src/course/respuestas/cap07/problemas/problema_7_49.py"
        ```

    === "Octave"

        ```matlab title="problema_7_49.m"
        --8<-- "src/course/respuestas/cap07/problemas/problema_7_49.m"
        ```

</div>

<div class="problema" id="p7-50" markdown>

[![Figura 7.117 del libro](img/cap07/fig-7-117.png){ align=right width="160" loading="lazy" }](img/cap07/fig-7-117.png)

**7.50** — τ = 0.25 s; ix(0+) = 15 mA; ix(∞) = 22.5 mA; ix(t) = $22.5 - 7.5e^{-4t}$ mA

Capacitor descargado al cerrar: cortocircuito en t = 0+ y abierto en régimen; τ = C·[R3∥(R1 + R2)]. *Nota: La llave se cierra en t = 0 según la flecha; antes, la fuente de corriente quedaría abierta, y se supone el capacitor descargado.*

??? note "Desarrollo del problema 7.50"

    --8<-- "src/course/respuestas/cap07/desarrollo/problema_7_50.md"

??? example "Código del problema 7.50"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap07/problemas/problema_7_50.cir"
        ```

    === "Python"

        ```python title="problema_7_50.py"
        --8<-- "src/course/respuestas/cap07/problemas/problema_7_50.py"
        ```

    === "Octave"

        ```matlab title="problema_7_50.m"
        --8<-- "src/course/respuestas/cap07/problemas/problema_7_50.m"
        ```

</div>

## Sección 7.6

<div class="problema" id="p7-51" markdown>

[![Figura 7.48 del libro](img/cap07/fig-7-48.png){ align=right width="160" loading="lazy" }](img/cap07/fig-7-48.png)

**7.51** — i(t) = $\dfrac{V_s}{R} + \left(I_0 - \dfrac{V_s}{R}\right)e^{-t/\tau}$, con $\tau = L/R$

LTK Vs = Ri + L di/dt, separación de variables e integración entre t = 0 (i = I0) y t.

??? note "Desarrollo del problema 7.51"

    --8<-- "src/course/respuestas/cap07/desarrollo/problema_7_51.md"

??? example "Código del problema 7.51"

    === "Python"

        ```python title="problema_7_51.py"
        --8<-- "src/course/respuestas/cap07/problemas/problema_7_51.py"
        ```

    === "Octave"

        ```matlab title="problema_7_51.m"
        --8<-- "src/course/respuestas/cap07/problemas/problema_7_51.m"
        ```

</div>

<div class="problema" id="p7-52" markdown>

[![Figura 7.118 del libro](img/cap07/fig-7-118.png){ align=right width="160" loading="lazy" }](img/cap07/fig-7-118.png)

**7.52** — i, t < 0 = 2 A; i(t), t > 0 = 2 A; τ = 0.625 s

El inductor es un cortocircuito en cd antes y después: la rama de 40 Ω queda en paralelo con un corto y no cambia nada; i(0) = i(∞) = 2 A. *Nota: La constante de tiempo existe, pero el salto i(0) − i(∞) es nulo y no hay transitorio.*

??? note "Desarrollo del problema 7.52"

    --8<-- "src/course/respuestas/cap07/desarrollo/problema_7_52.md"

??? example "Código del problema 7.52"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap07/problemas/problema_7_52.cir"
        ```

    === "Python"

        ```python title="problema_7_52.py"
        --8<-- "src/course/respuestas/cap07/problemas/problema_7_52.py"
        ```

    === "Octave"

        ```matlab title="problema_7_52.m"
        --8<-- "src/course/respuestas/cap07/problemas/problema_7_52.m"
        ```

</div>

<div class="problema" id="p7-53" markdown>

[![Figura 7.119 del libro](img/cap07/fig-7-119.png){ align=right width="160" loading="lazy" }](img/cap07/fig-7-119.png)

**7.53** — a) i, t < 0 = 5 A; a) i(t), t > 0 = $5e^{-t/2}$ A; b) i, t < 0 = 6 A; b) i(t), t > 0 = $6e^{-0.6667t}$ A

Inductor en cortocircuito antes de la maniobra; después, descarga en la resistencia que le queda. *Nota: Según las flechas, la llave de a) se cierra y la de b) se abre. En b), antes, el inductor pone en cortocircuito a 4 Ω y 2 Ω y toma los 6 A.*

??? note "Desarrollo del problema 7.53"

    --8<-- "src/course/respuestas/cap07/desarrollo/problema_7_53.md"

??? example "Código del problema 7.53"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap07/problemas/problema_7_53.cir"
        ```

    === "Python"

        ```python title="problema_7_53.py"
        --8<-- "src/course/respuestas/cap07/problemas/problema_7_53.py"
        ```

    === "Octave"

        ```matlab title="problema_7_53.m"
        --8<-- "src/course/respuestas/cap07/problemas/problema_7_53.m"
        ```

</div>

<div class="problema" id="p7-54" markdown>

[![Figura 7.120 del libro](img/cap07/fig-7-120.png){ align=right width="160" loading="lazy" }](img/cap07/fig-7-120.png)

**7.54** — a) i, t < 0 = 1 A; a) τ = 0.5 s; a) i(t), t > 0 = $0.8571 + 0.1429e^{-2t}$ A; b) i, t < 0 = 2 A; b) τ = 0.4444 s; b) i(t), t > 0 = $3 - e^{-2.25t}$ A

Divisores de corriente (a) y Millman (b) en cd antes y después; τ = L/RTh. *Nota: Las dos llaves se cierran en t = 0, según las flechas. En b) el Thevenin después es 13.5 V con 1.5 Ω.*

??? note "Desarrollo del problema 7.54"

    --8<-- "src/course/respuestas/cap07/desarrollo/problema_7_54.md"

??? example "Código del problema 7.54"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap07/problemas/problema_7_54.cir"
        ```

    === "Python"

        ```python title="problema_7_54.py"
        --8<-- "src/course/respuestas/cap07/problemas/problema_7_54.py"
        ```

    === "Octave"

        ```matlab title="problema_7_54.m"
        --8<-- "src/course/respuestas/cap07/problemas/problema_7_54.m"
        ```

</div>

<div class="problema" id="p7-55" markdown>

[![Figura 7.121 del libro](img/cap07/fig-7-121.png){ align=right width="160" loading="lazy" }](img/cap07/fig-7-121.png)

**7.55** — v, t < 0 = 96 V; τ = 0.25 s; v(0+) = 96 V; v(∞) = 0 V; v(t) = $96e^{-4t}$ V

Antes: io = (4io − 24)/3 da io = 24 A y vP = 96 V; i = 48 A en régimen. Después la rama de 3 Ω queda abierta, io = 0, la fuente dependiente es un cortocircuito y L se descarga en 2 Ω. *Nota: Se toma que la llave pasa del contacto de la rama de 24 V al de la rama de 20 V, según la flecha; esta última queda en paralelo con la fuente dependiente y no influye en v.*

??? note "Desarrollo del problema 7.55"

    --8<-- "src/course/respuestas/cap07/desarrollo/problema_7_55.md"

??? example "Código del problema 7.55"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap07/problemas/problema_7_55.cir"
        ```

    === "Python"

        ```python title="problema_7_55.py"
        --8<-- "src/course/respuestas/cap07/problemas/problema_7_55.py"
        ```

    === "Octave"

        ```matlab title="problema_7_55.m"
        --8<-- "src/course/respuestas/cap07/problemas/problema_7_55.m"
        ```

</div>

<div class="problema" id="p7-56" markdown>

[![Figura 7.122 del libro](img/cap07/fig-7-122.png){ align=right width="160" loading="lazy" }](img/cap07/fig-7-122.png)

**7.56** — i(0) = 2 A; i(∞) = 1.6 A; τ = 0.05 s; v(0+) = −4 V; v(∞) = 0 V; v(t) = $-4e^{-20t}$ V

Antes: nodal en b con L en cortocircuito, vb(1/12 + 1/20 + 1/6 + 1/5) = 2 + 4, vb = 12 V. Después: Thevenin en b de 16 V y 4 Ω; v = L di/dt. *Nota: La llave se abre en t = 0, según la flecha.*

??? note "Desarrollo del problema 7.56"

    --8<-- "src/course/respuestas/cap07/desarrollo/problema_7_56.md"

??? example "Código del problema 7.56"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap07/problemas/problema_7_56.cir"
        ```

    === "Python"

        ```python title="problema_7_56.py"
        --8<-- "src/course/respuestas/cap07/problemas/problema_7_56.py"
        ```

    === "Octave"

        ```matlab title="problema_7_56.m"
        --8<-- "src/course/respuestas/cap07/problemas/problema_7_56.m"
        ```

</div>

<div class="problema" id="p7-57" markdown>

[![Figura 7.123 del libro](img/cap07/fig-7-123.png){ align=right width="160" loading="lazy" }](img/cap07/fig-7-123.png)

**7.57** — i1(t) = $2.4e^{-2t}$ A; i2(t) = $0.6e^{-5t}$ A; τ1 = 0.5 s; τ2 = 0.2 s

Antes, inductores en cortocircuito: 12 V sobre el paralelo de 6, 5 y 20 Ω. La llave cerrada pone las ramas en cortocircuito y cada una decae con su propia constante de tiempo. *Nota: La llave se cierra en t = 0, según la flecha.*

??? note "Desarrollo del problema 7.57"

    --8<-- "src/course/respuestas/cap07/desarrollo/problema_7_57.md"

??? example "Código del problema 7.57"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap07/problemas/problema_7_57.cir"
        ```

    === "Python"

        ```python title="problema_7_57.py"
        --8<-- "src/course/respuestas/cap07/problemas/problema_7_57.py"
        ```

    === "Octave"

        ```matlab title="problema_7_57.m"
        --8<-- "src/course/respuestas/cap07/problemas/problema_7_57.m"
        ```

</div>

<div class="problema" id="p7-58" markdown>

[![Figura 7.97 del libro](img/cap07/fig-7-97.png){ align=right width="160" loading="lazy" }](img/cap07/fig-7-97.png)

**7.58** — τ = 0.0625 s; vo(0+) = 10 V; vo(∞) = 15 V; vo(t) = $15 - 5e^{-16t}$ V; i(t) = $5 + 5e^{-16t}$ A

i(∞) = 20/(1 + 3) A, τ = (1/4)/4 s; vo = v − 1 Ω·i.

??? note "Desarrollo del problema 7.58"

    --8<-- "src/course/respuestas/cap07/desarrollo/problema_7_58.md"

??? example "Código del problema 7.58"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap07/problemas/problema_7_58.cir"
        ```

    === "Python"

        ```python title="problema_7_58.py"
        --8<-- "src/course/respuestas/cap07/problemas/problema_7_58.py"
        ```

    === "Octave"

        ```matlab title="problema_7_58.m"
        --8<-- "src/course/respuestas/cap07/problemas/problema_7_58.m"
        ```

</div>

<div class="problema" id="p7-59" markdown>

[![Figura 7.124 del libro](img/cap07/fig-7-124.png){ align=right width="160" loading="lazy" }](img/cap07/fig-7-124.png)

**7.59** — τ = 0.25 s; vo(0+) = 6 V; vo(∞) = 0 V; vo(t) = $6e^{-4t}$ V

Thevenin en a (6 V, 2 Ω); i del inductor de 0 a 1 A con τ = 1.5/6 s; vo = L di/dt.

??? note "Desarrollo del problema 7.59"

    --8<-- "src/course/respuestas/cap07/desarrollo/problema_7_59.md"

??? example "Código del problema 7.59"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap07/problemas/problema_7_59.cir"
        ```

    === "Python"

        ```python title="problema_7_59.py"
        --8<-- "src/course/respuestas/cap07/problemas/problema_7_59.py"
        ```

    === "Octave"

        ```matlab title="problema_7_59.m"
        --8<-- "src/course/respuestas/cap07/problemas/problema_7_59.m"
        ```

</div>

<div class="problema" id="p7-60" markdown>

[![Figura 7.125 del libro](img/cap07/fig-7-125.png){ align=right width="160" loading="lazy" }](img/cap07/fig-7-125.png)

**7.60** — τ = 2 s; v(0+) = 16 V; v(∞) = 0 V; v(t) = $16e^{-t/2}$ V

τ = L/(5∥20 Ω); la corriente del inductor va de 0 a 4 A y v = L di/dt.

??? note "Desarrollo del problema 7.60"

    --8<-- "src/course/respuestas/cap07/desarrollo/problema_7_60.md"

??? example "Código del problema 7.60"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap07/problemas/problema_7_60.cir"
        ```

    === "Python"

        ```python title="problema_7_60.py"
        --8<-- "src/course/respuestas/cap07/problemas/problema_7_60.py"
        ```

    === "Octave"

        ```matlab title="problema_7_60.m"
        --8<-- "src/course/respuestas/cap07/problemas/problema_7_60.m"
        ```

</div>

<div class="problema" id="p7-61" markdown>

[![Figura 7.126 del libro](img/cap07/fig-7-126.png){ align=right width="160" loading="lazy" }](img/cap07/fig-7-126.png)

**7.61** — i, t < 0 = 5 A; v, t < 0 = 0 V; τ = 0.125 s; i(0+) = 5 A; i(∞) = 10 A; i(t) = $10 - 5e^{-8t}$ A; v(t), t > 0 = $20e^{-8t}$ V

τ = L/R = 0.5/4 s; i de 5 A a 10 A; v = L di/dt.

??? note "Desarrollo del problema 7.61"

    --8<-- "src/course/respuestas/cap07/desarrollo/problema_7_61.md"

??? example "Código del problema 7.61"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap07/problemas/problema_7_61.cir"
        ```

    === "Python"

        ```python title="problema_7_61.py"
        --8<-- "src/course/respuestas/cap07/problemas/problema_7_61.py"
        ```

    === "Octave"

        ```matlab title="problema_7_61.m"
        --8<-- "src/course/respuestas/cap07/problemas/problema_7_61.m"
        ```

</div>

<div class="problema" id="p7-62" markdown>

[![Figura 7.127 del libro](img/cap07/fig-7-127.png){ align=right width="160" loading="lazy" }](img/cap07/fig-7-127.png)

**7.62** — τ = 1 s; i(t), 0 < t < 1 = $0.1667 - 0.1667e^{-t}$ A; i(1) = 0.1054 A; i(t), t > 1 = $0.5 - 0.3946e^{-(t-1)}$ A

Superposición de dos respuestas de escalón con τ = L/(3∥6 Ω) = 1 s: i = (1/6)(1 − e^(−t))u(t) + (1/3)(1 − e^(−(t − 1)))u(t − 1).

??? note "Desarrollo del problema 7.62"

    --8<-- "src/course/respuestas/cap07/desarrollo/problema_7_62.md"

??? example "Código del problema 7.62"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap07/problemas/problema_7_62.cir"
        ```

    === "Python"

        ```python title="problema_7_62.py"
        --8<-- "src/course/respuestas/cap07/problemas/problema_7_62.py"
        ```

    === "Octave"

        ```matlab title="problema_7_62.m"
        --8<-- "src/course/respuestas/cap07/problemas/problema_7_62.m"
        ```

</div>

<div class="problema" id="p7-63" markdown>

[![Figura 7.128 del libro](img/cap07/fig-7-128.png){ align=right width="160" loading="lazy" }](img/cap07/fig-7-128.png)

**7.63** — i, t < 0 = 2 A; v, t < 0 = 0 V; i(t), t > 0 = $2e^{-8t}$ A; v(t), t > 0 = $-8e^{-8t}$ V; τ = 0.125 s

Antes: inductor en cortocircuito, i = 10/5 A. Después la fuente vale 0 y L ve 5∥20 Ω.

??? note "Desarrollo del problema 7.63"

    --8<-- "src/course/respuestas/cap07/desarrollo/problema_7_63.md"

??? example "Código del problema 7.63"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap07/problemas/problema_7_63.cir"
        ```

    === "Python"

        ```python title="problema_7_63.py"
        --8<-- "src/course/respuestas/cap07/problemas/problema_7_63.py"
        ```

    === "Octave"

        ```matlab title="problema_7_63.m"
        --8<-- "src/course/respuestas/cap07/problemas/problema_7_63.m"
        ```

</div>

<div class="problema" id="p7-64" markdown>

[![Figura 7.129 del libro](img/cap07/fig-7-129.png){ align=right width="160" loading="lazy" }](img/cap07/fig-7-129.png)

**7.64** — τ = 2 s; vo(0+) = 1.667 V; vo(∞) = 0 V; vo(t) = $1.667e^{-t/2}$ V

Antes: el inductor en serie con 2 Ω queda en paralelo con 3 Ω, vo = 1.667 V e iL = 0.8333 A. Después: Thevenin de 3.333 V y 2 Ω sobre el inductor; vo = L di/dt. *Nota: La llave se cierra en t = 0, según la flecha.*

??? note "Desarrollo del problema 7.64"

    --8<-- "src/course/respuestas/cap07/desarrollo/problema_7_64.md"

??? example "Código del problema 7.64"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap07/problemas/problema_7_64.cir"
        ```

    === "Python"

        ```python title="problema_7_64.py"
        --8<-- "src/course/respuestas/cap07/problemas/problema_7_64.py"
        ```

    === "Octave"

        ```matlab title="problema_7_64.m"
        --8<-- "src/course/respuestas/cap07/problemas/problema_7_64.m"
        ```

</div>

<div class="problema" id="p7-65" markdown>

[![Figura 7.130 del libro](img/cap07/fig-7-130.png){ align=right width="160" loading="lazy" }](img/cap07/fig-7-130.png)

**7.65** — τ = 0.5 s; i(t), 0 < t < 1 = $2 - 2e^{-2t}$ A; i(1) = 1.729 A; i(t), t > 1 = $1.729e^{-2(t-1)}$ A

Thevenin del lado de la fuente (8 V, 4 Ω): subida hacia 2 A y descarga desde i(1), τ = 0.5 s.

??? note "Desarrollo del problema 7.65"

    --8<-- "src/course/respuestas/cap07/desarrollo/problema_7_65.md"

??? example "Código del problema 7.65"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap07/problemas/problema_7_65.cir"
        ```

    === "Python"

        ```python title="problema_7_65.py"
        --8<-- "src/course/respuestas/cap07/problemas/problema_7_65.py"
        ```

    === "Octave"

        ```matlab title="problema_7_65.m"
        --8<-- "src/course/respuestas/cap07/problemas/problema_7_65.m"
        ```

</div>

## Sección 7.7

<div class="problema" id="p7-66" markdown>

[![Figura 7.131 del libro](img/cap07/fig-7-131.png){ align=right width="160" loading="lazy" }](img/cap07/fig-7-131.png)

**7.66** — τ = 0.025 s; vo(0+) = 0 V; vo(∞) = −2.5 V; vo(t) = $-2.5 + 2.5e^{-40t}$ V

Tierra virtual: la corriente vs/20 kΩ carga el paralelo RC de realimentación; τ = RfC.

??? note "Desarrollo del problema 7.66"

    --8<-- "src/course/respuestas/cap07/desarrollo/problema_7_66.md"

??? example "Código del problema 7.66"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap07/problemas/problema_7_66.cir"
        ```

    === "Python"

        ```python title="problema_7_66.py"
        --8<-- "src/course/respuestas/cap07/problemas/problema_7_66.py"
        ```

    === "Octave"

        ```matlab title="problema_7_66.m"
        --8<-- "src/course/respuestas/cap07/problemas/problema_7_66.m"
        ```

</div>

<div class="problema" id="p7-67" markdown>

[![Figura 7.132 del libro](img/cap07/fig-7-132.png){ align=right width="160" loading="lazy" }](img/cap07/fig-7-132.png)

**7.67** — τ = 0.03 s; vo(0+) = 5 V; vo(∞) = 0 V; vo(t) = $5e^{-33.33t}$ V

vo = v (seguidor). En el nodo común, (vL − v)/R + (vL − v)/R + vL/R = 0, vL = 2v/3; en el capacitor C dv/dt = (vL − v)/R = −v/(3R): τ = 3RC.

??? note "Desarrollo del problema 7.67"

    --8<-- "src/course/respuestas/cap07/desarrollo/problema_7_67.md"

??? example "Código del problema 7.67"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap07/problemas/problema_7_67.cir"
        ```

    === "Python"

        ```python title="problema_7_67.py"
        --8<-- "src/course/respuestas/cap07/problemas/problema_7_67.py"
        ```

    === "Octave"

        ```matlab title="problema_7_67.m"
        --8<-- "src/course/respuestas/cap07/problemas/problema_7_67.m"
        ```

</div>

<div class="problema" id="p7-68" markdown>

[![Figura 7.133 del libro](img/cap07/fig-7-133.png){ align=right width="160" loading="lazy" }](img/cap07/fig-7-133.png)

**7.68** — vo(t), t > 0 = 8 V

Amplificador no inversor: vo = 2·4 V desde que se cierra la llave. *Nota: Con el amplificador operacional ideal, la salida es una fuente de tensión: el capacitor de salida no forma una constante de tiempo y vo salta a 8 V (antes valía 0).*

??? note "Desarrollo del problema 7.68"

    --8<-- "src/course/respuestas/cap07/desarrollo/problema_7_68.md"

??? example "Código del problema 7.68"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap07/problemas/problema_7_68.cir"
        ```

    === "Python"

        ```python title="problema_7_68.py"
        --8<-- "src/course/respuestas/cap07/problemas/problema_7_68.py"
        ```

    === "Octave"

        ```matlab title="problema_7_68.m"
        --8<-- "src/course/respuestas/cap07/problemas/problema_7_68.m"
        ```

</div>

<div class="problema" id="p7-69" markdown>

[![Figura 7.134 del libro](img/cap07/fig-7-134.png){ align=right width="160" loading="lazy" }](img/cap07/fig-7-134.png)

**7.69** — τ = 3000 s; vo(0+) = 0 V; vo(∞) = −48 V; vo(t) = $-48 + 48e^{-t/3000}$ V

Tierra virtual: 0.4 mA entran al paralelo RC de realimentación; vo(∞) = −(120/10)·4 V, τ = RfC. *Nota: Con los 25 mF impresos τ es de 3000 s (50 min); si fueran 25 µF, τ = 3 s. Capacitor descargado antes de cerrar la llave.*

??? note "Desarrollo del problema 7.69"

    --8<-- "src/course/respuestas/cap07/desarrollo/problema_7_69.md"

??? example "Código del problema 7.69"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap07/problemas/problema_7_69.cir"
        ```

    === "Python"

        ```python title="problema_7_69.py"
        --8<-- "src/course/respuestas/cap07/problemas/problema_7_69.py"
        ```

    === "Octave"

        ```matlab title="problema_7_69.m"
        --8<-- "src/course/respuestas/cap07/problemas/problema_7_69.m"
        ```

</div>

<div class="problema" id="p7-70" markdown>

[![Figura 7.135 del libro](img/cap07/fig-7-135.png){ align=right width="160" loading="lazy" }](img/cap07/fig-7-135.png)

**7.70** — vo(t) = $0.02 + 0.2t$ V

La entrada inversora sigue a vs; la corriente vs/20 kΩ, constante, sale del capacitor, que se carga linealmente: vo = vs + vs·t/(RC), RC = 0.1 s. *Nota: vo crece sin límite en el modelo ideal hasta que el amplificador se satura. Capacitor descargado en t = 0.*

??? note "Desarrollo del problema 7.70"

    --8<-- "src/course/respuestas/cap07/desarrollo/problema_7_70.md"

??? example "Código del problema 7.70"

    === "Python"

        ```python title="problema_7_70.py"
        --8<-- "src/course/respuestas/cap07/problemas/problema_7_70.py"
        ```

    === "Octave"

        ```matlab title="problema_7_70.m"
        --8<-- "src/course/respuestas/cap07/problemas/problema_7_70.m"
        ```

</div>

<div class="problema" id="p7-71" markdown>

[![Figura 7.136 del libro](img/cap07/fig-7-136.png){ align=right width="160" loading="lazy" }](img/cap07/fig-7-136.png)

**7.71** — τ = 0.2 s; v(0+) = 0 V; v(∞) = 6 V; v(t) = $6 - 6e^{-5t}$ V

La salida es una fuente ideal de 6 V; carga RC con τ = 20 kΩ·10 µF. *Nota: Se lee el dato «v0 = 0» como la tensión inicial del capacitor.*

??? note "Desarrollo del problema 7.71"

    --8<-- "src/course/respuestas/cap07/desarrollo/problema_7_71.md"

??? example "Código del problema 7.71"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap07/problemas/problema_7_71.cir"
        ```

    === "Python"

        ```python title="problema_7_71.py"
        --8<-- "src/course/respuestas/cap07/problemas/problema_7_71.py"
        ```

    === "Octave"

        ```matlab title="problema_7_71.m"
        --8<-- "src/course/respuestas/cap07/problemas/problema_7_71.m"
        ```

</div>

<div class="problema" id="p7-72" markdown>

[![Figura 7.137 del libro](img/cap07/fig-7-137.png){ align=right width="160" loading="lazy" }](img/cap07/fig-7-137.png)

**7.72** — τ = 0.1 s; io(0+) = 0.5 mA; io(∞) = 0 mA; io(t) = $0.5e^{-10t}$ mA; v(t) = $3 - 5e^{-10t}$ V

La salida del seguidor es 3 V; el capacitor va de −2 V a 3 V con τ = RC = 0.1 s; io = (3 − v)/R.

??? note "Desarrollo del problema 7.72"

    --8<-- "src/course/respuestas/cap07/desarrollo/problema_7_72.md"

??? example "Código del problema 7.72"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap07/problemas/problema_7_72.cir"
        ```

    === "Python"

        ```python title="problema_7_72.py"
        --8<-- "src/course/respuestas/cap07/problemas/problema_7_72.py"
        ```

    === "Octave"

        ```matlab title="problema_7_72.m"
        --8<-- "src/course/respuestas/cap07/problemas/problema_7_72.m"
        ```

</div>

<div class="problema" id="p7-73" markdown>

[![Figura 7.138 del libro](img/cap07/fig-7-138.png){ align=right width="160" loading="lazy" }](img/cap07/fig-7-138.png)

**7.73** — τ = 0.2 s; vo(0+) = −6 V; vo(∞) = 0 V; vo(t) = $-6e^{-5t}$ V; v(t) = $4 - 3e^{-5t}$ V

La entrada inversora es tierra virtual: R1 y C forman un RC serie con τ = R1C; la corriente (4 − v)/R1 pasa por Rf y vo = −Rf·i.

??? note "Desarrollo del problema 7.73"

    --8<-- "src/course/respuestas/cap07/desarrollo/problema_7_73.md"

??? example "Código del problema 7.73"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap07/problemas/problema_7_73.cir"
        ```

    === "Python"

        ```python title="problema_7_73.py"
        --8<-- "src/course/respuestas/cap07/problemas/problema_7_73.py"
        ```

    === "Octave"

        ```matlab title="problema_7_73.m"
        --8<-- "src/course/respuestas/cap07/problemas/problema_7_73.m"
        ```

</div>

<div class="problema" id="p7-74" markdown>

[![Figura 7.139 del libro](img/cap07/fig-7-139.png){ align=right width="160" loading="lazy" }](img/cap07/fig-7-139.png)

**7.74** — vo(t), t > 0 = −0.1 V

Toda la corriente is llega a la tierra virtual y sale por la realimentación: vo = −10 kΩ·is. *Nota: El RC en serie con la fuente de corriente sólo cambia la tensión del nodo de la fuente (τ = 0.1 s), no vo, que salta a −0.1 V.*

??? note "Desarrollo del problema 7.74"

    --8<-- "src/course/respuestas/cap07/desarrollo/problema_7_74.md"

??? example "Código del problema 7.74"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap07/problemas/problema_7_74.cir"
        ```

    === "Python"

        ```python title="problema_7_74.py"
        --8<-- "src/course/respuestas/cap07/problemas/problema_7_74.py"
        ```

    === "Octave"

        ```matlab title="problema_7_74.m"
        --8<-- "src/course/respuestas/cap07/problemas/problema_7_74.m"
        ```

</div>

<div class="problema" id="p7-75" markdown>

[![Figura 7.140 del libro](img/cap07/fig-7-140.png){ align=right width="160" loading="lazy" }](img/cap07/fig-7-140.png)

**7.75** — τ = 0.02 s; vo(0+) = 3 V; vo(∞) = 6 V; vo(t) = $6 - 3e^{-50t}$ V; io(t), t > 0 = −0.2 mA; v(t) = $-2 + 3e^{-50t}$ V

La entrada inversora sigue a vs = 4 V; por el paralelo RC circula siempre la corriente de 20 kΩ, io = −0.2 mA; v va de 1 V a −2 V con τ = 10 kΩ·2 µF; vo = vs − v.

??? note "Desarrollo del problema 7.75"

    --8<-- "src/course/respuestas/cap07/desarrollo/problema_7_75.md"

??? example "Código del problema 7.75"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap07/problemas/problema_7_75.cir"
        ```

    === "Python"

        ```python title="problema_7_75.py"
        --8<-- "src/course/respuestas/cap07/problemas/problema_7_75.py"
        ```

    === "Octave"

        ```matlab title="problema_7_75.m"
        --8<-- "src/course/respuestas/cap07/problemas/problema_7_75.m"
        ```

</div>

## Sección 7.8

<div class="problema" id="p7-76" markdown>

[![Figura 7.116 del libro](img/cap07/fig-7-116.png){ align=right width="160" loading="lazy" }](img/cap07/fig-7-116.png)

**7.76** — τ = 5 s; v(t), 0 < t < 1 = $8 - 8e^{-t/5}$ V; v(1) = 1.45 V; v(t), t > 1 = $1.45e^{-(t-1)/5}$ V

Simulación .tran en ngspice de problema-7-76.cir (pulso como PWL); coincide con la solución analítica del 7.49.

??? note "Desarrollo del problema 7.76"

    --8<-- "src/course/respuestas/cap07/desarrollo/problema_7_76.md"

??? example "Código del problema 7.76"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap07/problemas/problema_7_76.cir"
        ```

    === "Python"

        ```python title="problema_7_76.py"
        --8<-- "src/course/respuestas/cap07/problemas/problema_7_76.py"
        ```

    === "Octave"

        ```matlab title="problema_7_76.m"
        --8<-- "src/course/respuestas/cap07/problemas/problema_7_76.m"
        ```

</div>

<div class="problema" id="p7-77" markdown>

[![Figura 7.141 del libro](img/cap07/fig-7-141.png){ align=right width="160" loading="lazy" }](img/cap07/fig-7-141.png)

**7.77** — τ = 1 s; v(0+) = −12 V; v(∞) = −24 V; v(t) = $-24 + 12e^{-t}$ V

Simulación .tran de problema-7-77.cir; a mano: v(0) = 12 − 24 V, v(∞) = 0 − 24 V y τ = (6 + 20∥5) Ω·0.1 F.

??? note "Desarrollo del problema 7.77"

    --8<-- "src/course/respuestas/cap07/desarrollo/problema_7_77.md"

??? example "Código del problema 7.77"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap07/problemas/problema_7_77.cir"
        ```

    === "Python"

        ```python title="problema_7_77.py"
        --8<-- "src/course/respuestas/cap07/problemas/problema_7_77.py"
        ```

    === "Octave"

        ```matlab title="problema_7_77.m"
        --8<-- "src/course/respuestas/cap07/problemas/problema_7_77.m"
        ```

</div>

<div class="problema" id="p7-78" markdown>

[![Figura 7.142 del libro](img/cap07/fig-7-142.png){ align=right width="160" loading="lazy" }](img/cap07/fig-7-142.png)

**7.78** — τ = 0.3333 s; i(0+) = 7.714 A; i(∞) = 12 A; i(t) = $12 - 4.286e^{-3t}$ A

Simulación .tran de problema-7-78.cir; a mano: i(0) por divisores con L en cortocircuito, Thevenin en n de 72 V y 2 Ω después, τ = 2 H/6 Ω.

??? note "Desarrollo del problema 7.78"

    --8<-- "src/course/respuestas/cap07/desarrollo/problema_7_78.md"

??? example "Código del problema 7.78"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap07/problemas/problema_7_78.cir"
        ```

    === "Python"

        ```python title="problema_7_78.py"
        --8<-- "src/course/respuestas/cap07/problemas/problema_7_78.py"
        ```

    === "Octave"

        ```matlab title="problema_7_78.m"
        --8<-- "src/course/respuestas/cap07/problemas/problema_7_78.m"
        ```

</div>

<div class="problema" id="p7-79" markdown>

[![Figura 7.143 del libro](img/cap07/fig-7-143.png){ align=right width="160" loading="lazy" }](img/cap07/fig-7-143.png)

**7.79** — τ = 0.0375 s; io(0+) = 4 A; io(∞) = −0.5 A; io(t) = $-0.5 + 4.5e^{-26.67t}$ A

Simulación .tran de problema-7-79.cir; a mano: io(0) = 12/3 A (L en cortocircuito), io(∞) = −4/8 A y τ = L/(8∥4 Ω).

??? note "Desarrollo del problema 7.79"

    --8<-- "src/course/respuestas/cap07/desarrollo/problema_7_79.md"

??? example "Código del problema 7.79"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap07/problemas/problema_7_79.cir"
        ```

    === "Python"

        ```python title="problema_7_79.py"
        --8<-- "src/course/respuestas/cap07/problemas/problema_7_79.py"
        ```

    === "Octave"

        ```matlab title="problema_7_79.m"
        --8<-- "src/course/respuestas/cap07/problemas/problema_7_79.m"
        ```

</div>

<div class="problema" id="p7-80" markdown>

[![Figura 7.144 del libro](img/cap07/fig-7-144.png){ align=right width="160" loading="lazy" }](img/cap07/fig-7-144.png)

**7.80** — a) i1(0−) = 0 A; a) i2(0−) = 0 A; a) vo(0−) = 0 V; a) i1(0+) = 2 A; a) i2(0+) = −1 A; a) vo(0+) = −6 V; b) τ = 2 s; b) iL(t) = $3e^{-t/2}$ A; c) i1(∞) = 2 A; c) i2(∞) = 0 A; c) vo(∞) = 0 V

Antes, el inductor pone en cortocircuito 5 Ω y 6 Ω y toma 30/10 A. Después, la parte izquierda queda sola (30 V en 10 + 5 Ω) y el inductor se descarga en 6∥3 Ω; simulación de problema-7-80.cir. *Nota: El enunciado no aclara si a) pide los valores inmediatamente antes o después de la maniobra; se dan los dos.*

??? note "Desarrollo del problema 7.80"

    --8<-- "src/course/respuestas/cap07/desarrollo/problema_7_80.md"

??? example "Código del problema 7.80"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap07/problemas/problema_7_80.cir"
        ```

    === "Python"

        ```python title="problema_7_80.py"
        --8<-- "src/course/respuestas/cap07/problemas/problema_7_80.py"
        ```

    === "Octave"

        ```matlab title="problema_7_80.m"
        --8<-- "src/course/respuestas/cap07/problemas/problema_7_80.m"
        ```

</div>

<div class="problema" id="p7-81" markdown>

[![Figura 7.130 del libro](img/cap07/fig-7-130.png){ align=right width="160" loading="lazy" }](img/cap07/fig-7-130.png)

**7.81** — τ = 0.5 s; i(t), 0 < t < 1 = $2 - 2e^{-2t}$ A; i(1) = 1.729 A; i(t), t > 1 = $1.729e^{-2(t-1)}$ A

Simulación .tran en ngspice de problema-7-81.cir (pulso como PWL); coincide con la solución analítica del 7.65.

??? note "Desarrollo del problema 7.81"

    --8<-- "src/course/respuestas/cap07/desarrollo/problema_7_81.md"

??? example "Código del problema 7.81"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap07/problemas/problema_7_81.cir"
        ```

    === "Python"

        ```python title="problema_7_81.py"
        --8<-- "src/course/respuestas/cap07/problemas/problema_7_81.py"
        ```

    === "Octave"

        ```matlab title="problema_7_81.m"
        --8<-- "src/course/respuestas/cap07/problemas/problema_7_81.m"
        ```

</div>

## Sección 7.9

<div class="problema" id="p7-82" markdown>

**7.82** — R = 30 Ω

R = τ/C.

??? note "Desarrollo del problema 7.82"

    --8<-- "src/course/respuestas/cap07/desarrollo/problema_7_82.md"

??? example "Código del problema 7.82"

    === "Python"

        ```python title="problema_7_82.py"
        --8<-- "src/course/respuestas/cap07/problemas/problema_7_82.py"
        ```

    === "Octave"

        ```matlab title="problema_7_82.m"
        --8<-- "src/course/respuestas/cap07/problemas/problema_7_82.m"
        ```

</div>

<div class="problema" id="p7-83" markdown>

[![Esquema del problema 7.83](img/cap07/esquema-problema-7-83.png){ align=right width="160" loading="lazy" }](img/cap07/esquema-problema-7-83.png)

**7.83** — τ = 510 s; t = 637.2 s; velocidad = 6.277 m/s; velocidad = 22.6 km/h

v = 120(1 − e^(−t/τ)) = 85.6 V da t = τ·ln[120/(120 − 85.6)]; velocidad = 4 km/t.

??? note "Desarrollo del problema 7.83"

    --8<-- "src/course/respuestas/cap07/desarrollo/problema_7_83.md"

??? example "Código del problema 7.83"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap07/problemas/problema_7_83.cir"
        ```

    === "Python"

        ```python title="problema_7_83.py"
        --8<-- "src/course/respuestas/cap07/problemas/problema_7_83.py"
        ```

    === "Octave"

        ```matlab title="problema_7_83.m"
        --8<-- "src/course/respuestas/cap07/problemas/problema_7_83.m"
        ```

</div>

<div class="problema" id="p7-84" markdown>

[![Esquema del problema 7.84](img/cap07/esquema-problema-7-84.png){ align=right width="160" loading="lazy" }](img/cap07/esquema-problema-7-84.png)

**7.84** — τ = 20 ms; t 60 % = 18.33 ms

i = I(1 − e^(−t/τ)) = 0.6I da t = τ·ln 2.5, τ = L/R.

??? note "Desarrollo del problema 7.84"

    --8<-- "src/course/respuestas/cap07/desarrollo/problema_7_84.md"

??? example "Código del problema 7.84"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap07/problemas/problema_7_84.cir"
        ```

    === "Python"

        ```python title="problema_7_84.py"
        --8<-- "src/course/respuestas/cap07/problemas/problema_7_84.py"
        ```

    === "Octave"

        ```matlab title="problema_7_84.m"
        --8<-- "src/course/respuestas/cap07/problemas/problema_7_84.m"
        ```

</div>

<div class="problema" id="p7-85" markdown>

[![Figura 7.145 del libro](img/cap07/fig-7-145.png){ align=right width="160" loading="lazy" }](img/cap07/fig-7-145.png)

**7.85** — a) t encendida = 0.6598 ms; b) t entre destellos = 16.64 s; periodo = 16.64 s

Encendida: descarga de 75 V a 30 V con τ = (4 MΩ∥120 Ω)·6 µF. Apagada: carga de 30 V a 75 V hacia 120 V con τ = 4 MΩ·6 µF = 24 s, t = 24·ln 2. *Nota: b) se toma como el tiempo con la lámpara apagada; el período completo suma el tiempo encendida.*

??? note "Desarrollo del problema 7.85"

    --8<-- "src/course/respuestas/cap07/desarrollo/problema_7_85.md"

??? example "Código del problema 7.85"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap07/problemas/problema_7_85.cir"
        ```

    === "Python"

        ```python title="problema_7_85.py"
        --8<-- "src/course/respuestas/cap07/problemas/problema_7_85.py"
        ```

    === "Octave"

        ```matlab title="problema_7_85.m"
        --8<-- "src/course/respuestas/cap07/problemas/problema_7_85.m"
        ```

</div>

<div class="problema" id="p7-86" markdown>

[![Figura 7.146 del libro](img/cap07/fig-7-146.png){ align=right width="160" loading="lazy" }](img/cap07/fig-7-146.png)

**7.86** — t mínimo = 0.2197 s; t máximo = 2.197 s

v = 12(1 − e^(−t/RC)) = 8 V da t = RC·ln 3, en los dos extremos de R.

??? note "Desarrollo del problema 7.86"

    --8<-- "src/course/respuestas/cap07/desarrollo/problema_7_86.md"

??? example "Código del problema 7.86"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap07/problemas/problema_7_86.cir"
        ```

    === "Python"

        ```python title="problema_7_86.py"
        --8<-- "src/course/respuestas/cap07/problemas/problema_7_86.py"
        ```

    === "Octave"

        ```matlab title="problema_7_86.m"
        --8<-- "src/course/respuestas/cap07/problemas/problema_7_86.m"
        ```

</div>

<div class="problema" id="p7-87" markdown>

[![Figura 7.147 del libro](img/cap07/fig-7-147.png){ align=right width="160" loading="lazy" }](img/cap07/fig-7-147.png)

**7.87** — τ = 0.1 s; i 400 Ω en 100 ms = 0.4415 A

i(0) = 120/100 A en la bobina; después circula por 100 + 400 Ω con τ = L/R = 0.1 s. *Nota: Se da el módulo: la corriente en 400 Ω invierte su sentido respecto del que tenía con la fuente conectada (0.3 A).*

??? note "Desarrollo del problema 7.87"

    --8<-- "src/course/respuestas/cap07/desarrollo/problema_7_87.md"

??? example "Código del problema 7.87"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap07/problemas/problema_7_87.cir"
        ```

    === "Python"

        ```python title="problema_7_87.py"
        --8<-- "src/course/respuestas/cap07/problemas/problema_7_87.py"
        ```

    === "Octave"

        ```matlab title="problema_7_87.m"
        --8<-- "src/course/respuestas/cap07/problemas/problema_7_87.m"
        ```

</div>

## Mayor extensión

<div class="problema" id="p7-88" markdown>

[![Figura 7.148 del libro](img/cap07/fig-7-148.png){ align=right width="160" loading="lazy" }](img/cap07/fig-7-148.png)

**7.88** — τ = 60 µs; a) T mínimo = 600 µs; b) T máximo = 6 µs

Diferenciador si τ < 0.1T, es decir T > 10τ; integrador si τ > 10T, es decir T < τ/10. *Nota: En a), con la salida en el capacitor no se obtiene un diferenciador: se interpreta la pregunta como la duración mínima con que el circuito actúa como diferenciador (salida en el resistor).*

??? note "Desarrollo del problema 7.88"

    --8<-- "src/course/respuestas/cap07/desarrollo/problema_7_88.md"

??? example "Código del problema 7.88"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap07/problemas/problema_7_88.cir"
        ```

    === "Python"

        ```python title="problema_7_88.py"
        --8<-- "src/course/respuestas/cap07/problemas/problema_7_88.py"
        ```

    === "Octave"

        ```matlab title="problema_7_88.m"
        --8<-- "src/course/respuestas/cap07/problemas/problema_7_88.m"
        ```

</div>

<div class="problema" id="p7-89" markdown>

[![Esquema del problema 7.89](img/cap07/esquema-problema-7-89.png){ align=right width="160" loading="lazy" }](img/cap07/esquema-problema-7-89.png)

**7.89** — L máximo = 0.2 H

τ = L/R < 0.1T da L < 0.1·T·R.

??? note "Desarrollo del problema 7.89"

    --8<-- "src/course/respuestas/cap07/desarrollo/problema_7_89.md"

??? example "Código del problema 7.89"

    === "Python"

        ```python title="problema_7_89.py"
        --8<-- "src/course/respuestas/cap07/problemas/problema_7_89.py"
        ```

    === "Octave"

        ```matlab title="problema_7_89.m"
        --8<-- "src/course/respuestas/cap07/problemas/problema_7_89.m"
        ```

</div>

<div class="problema" id="p7-90" markdown>

[![Figura 7.149 del libro](img/cap07/fig-7-149.png){ align=right width="160" loading="lazy" }](img/cap07/fig-7-149.png)

**7.90** — Rs = 666.7 kΩ; Cs = 25 pF

Divisor Rs/(Rp + Rs) = 1/10; el capacitor ve Rp∥Rs, τ = (Rp∥Rs)·Cs.

??? note "Desarrollo del problema 7.90"

    --8<-- "src/course/respuestas/cap07/desarrollo/problema_7_90.md"

??? example "Código del problema 7.90"

    === "Python"

        ```python title="problema_7_90.py"
        --8<-- "src/course/respuestas/cap07/problemas/problema_7_90.py"
        ```

    === "Octave"

        ```matlab title="problema_7_90.m"
        --8<-- "src/course/respuestas/cap07/problemas/problema_7_90.m"
        ```

</div>

<div class="problema" id="p7-91" markdown>

[![Figura 7.150 del libro](img/cap07/fig-7-150.png){ align=right width="160" loading="lazy" }](img/cap07/fig-7-150.png)

**7.91** — R = 1.271 Ω

Con la llave cerrada el inductor lleva 0.24 A; al abrirse, esa corriente decae en R con τ = L/R y debe valer 10 mA en t = 5 s: R = (L/5 s)·ln(0.24/0.01).

??? note "Desarrollo del problema 7.91"

    --8<-- "src/course/respuestas/cap07/desarrollo/problema_7_91.md"

??? example "Código del problema 7.91"

    === "Python"

        ```python title="problema_7_91.py"
        --8<-- "src/course/respuestas/cap07/problemas/problema_7_91.py"
        ```

    === "Octave"

        ```matlab title="problema_7_91.m"
        --8<-- "src/course/respuestas/cap07/problemas/problema_7_91.m"
        ```

</div>

<div class="problema" id="p7-92" markdown>

[![Figura 7.151 del libro](img/cap07/fig-7-151.png){ align=right width="160" loading="lazy" }](img/cap07/fig-7-151.png)

**7.92** — i subida = 20 µA; i bajada = −8 mA

i = C dv/dt: una onda cuadrada de 20 µA durante 2 ms y −8 mA durante 5 µs, que se repite.

??? note "Desarrollo del problema 7.92"

    --8<-- "src/course/respuestas/cap07/desarrollo/problema_7_92.md"

??? example "Código del problema 7.92"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap07/problemas/problema_7_92.cir"
        ```

    === "Python"

        ```python title="problema_7_92.py"
        --8<-- "src/course/respuestas/cap07/problemas/problema_7_92.py"
        ```

    === "Octave"

        ```matlab title="problema_7_92.m"
        --8<-- "src/course/respuestas/cap07/problemas/problema_7_92.m"
        ```

</div>
