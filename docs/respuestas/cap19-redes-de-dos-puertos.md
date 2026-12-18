# Respuestas del capítulo 19: Redes de dos puertos

Respuestas de todos los problemas de fin de capítulo, calculadas con las soluciones de
`src/course/respuestas/cap19/soluciones_cap19.py` y verificadas por sus pruebas.
No provienen del apéndice de respuestas del libro.
Las magnitudes van en unidades del SI y los fasores en forma polar (módulo∠ángulo).
La caja «Código del problema» de cada problema trae su planteo en ngspice (si tiene un circuito), Python
y Octave: tres programas sueltos, que se pueden copiar y correr por separado, y que las pruebas comparan
con estas respuestas.

## Sección 19.2

<div class="problema" id="p19-1" markdown>

[![Figura 19.65 del libro](img/cap19/fig-19-65.png){ align=right width="160" loading="lazy" }](img/cap19/fig-19-65.png)

**19.1** — z11 = 4 Ω; z12 = 1 Ω; z21 = 1 Ω; z22 = 1.667 Ω

Análisis nodal con un puerto abierto y 1 A en el otro; red recíproca (z12 = z21).

??? example "Código del problema 19.1"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap19/problemas/problema_19_1.cir"
        ```

    === "Python"

        ```python title="problema_19_1.py"
        --8<-- "src/course/respuestas/cap19/problemas/problema_19_1.py"
        ```

    === "Octave"

        ```matlab title="problema_19_1.m"
        --8<-- "src/course/respuestas/cap19/problemas/problema_19_1.m"
        ```

</div>

<div class="problema" id="p19-2" markdown>

[![Figura 19.66 del libro](img/cap19/fig-19-66.png){ align=right width="160" loading="lazy" }](img/cap19/fig-19-66.png)

**19.2** — z11 = 2.733 Ω; z12 = 0.06667 Ω; z21 = 0.06667 Ω; z22 = 2.733 Ω

Análisis nodal (puerto abierto, 1 A en el otro); red simétrica y recíproca (z12 = z21).

??? example "Código del problema 19.2"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap19/problemas/problema_19_2.cir"
        ```

    === "Python"

        ```python title="problema_19_2.py"
        --8<-- "src/course/respuestas/cap19/problemas/problema_19_2.py"
        ```

    === "Octave"

        ```matlab title="problema_19_2.m"
        --8<-- "src/course/respuestas/cap19/problemas/problema_19_2.m"
        ```

</div>

<div class="problema" id="p19-3" markdown>

[![Figura 19.67 del libro](img/cap19/fig-19-67.png){ align=right width="160" loading="lazy" }](img/cap19/fig-19-67.png)

**19.3** — z11 = 7.211∠56.31° Ω; z12 = 6∠90.00° Ω; z21 = 6∠90.00° Ω; z22 = 4∠−90.00° Ω

Red T: zii = rama serie + rama común; z12 = z21 = rama común.

??? example "Código del problema 19.3"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap19/problemas/problema_19_3.cir"
        ```

    === "Python"

        ```python title="problema_19_3.py"
        --8<-- "src/course/respuestas/cap19/problemas/problema_19_3.py"
        ```

    === "Octave"

        ```matlab title="problema_19_3.m"
        --8<-- "src/course/respuestas/cap19/problemas/problema_19_3.m"
        ```

</div>

<div class="problema" id="p19-4" markdown>

[![Figura 19.68 del libro](img/cap19/fig-19-68.png){ align=right width="160" loading="lazy" }](img/cap19/fig-19-68.png)

**19.4** — z11 = 4.615∠67.38° Ω; z12 = 4.615∠−112.62° Ω; z21 = 4.615∠−112.62° Ω; z22 = 6.008∠−72.81° Ω

Análisis nodal con un puerto abierto y 1 A en el otro; red recíproca (z12 = z21).

??? example "Código del problema 19.4"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap19/problemas/problema_19_4.cir"
        ```

    === "Python"

        ```python title="problema_19_4.py"
        --8<-- "src/course/respuestas/cap19/problemas/problema_19_4.py"
        ```

    === "Octave"

        ```matlab title="problema_19_4.m"
        --8<-- "src/course/respuestas/cap19/problemas/problema_19_4.m"
        ```

</div>

<div class="problema" id="p19-5" markdown>

[![Figura 19.69 del libro](img/cap19/fig-19-69.png){ align=right width="160" loading="lazy" }](img/cap19/fig-19-69.png)

**19.5** — z11(s) = $\frac{s^{2} + s + 1}{s^{3} + 2s^{2} + 3s + 1}$ Ω; z12(s) = $\frac{1}{s^{3} + 2s^{2} + 3s + 1}$ Ω; z21(s) = $\frac{1}{s^{3} + 2s^{2} + 3s + 1}$ Ω; z22(s) = $\frac{s^{2} + 2s + 2}{s^{3} + 2s^{2} + 3s + 1}$ Ω

Parámetros y de la π, invertidos (z = y⁻¹), con impedancias en s.

??? example "Código del problema 19.5"

    === "Python"

        ```python title="problema_19_5.py"
        --8<-- "src/course/respuestas/cap19/problemas/problema_19_5.py"
        ```

    === "Octave"

        ```matlab title="problema_19_5.m"
        --8<-- "src/course/respuestas/cap19/problemas/problema_19_5.m"
        ```

</div>

<div class="problema" id="p19-6" markdown>

[![Figura 19.70 del libro](img/cap19/fig-19-70.png){ align=right width="160" loading="lazy" }](img/cap19/fig-19-70.png)

**19.6** — z11 = 25 Ω; z12 = 20 Ω; z21 = 24 Ω; z22 = 30 Ω

Mallas con un puerto abierto; la fuente controlada hace la red no recíproca (z12 = z21 no se cumple).

??? example "Código del problema 19.6"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap19/problemas/problema_19_6.cir"
        ```

    === "Python"

        ```python title="problema_19_6.py"
        --8<-- "src/course/respuestas/cap19/problemas/problema_19_6.py"
        ```

    === "Octave"

        ```matlab title="problema_19_6.m"
        --8<-- "src/course/respuestas/cap19/problemas/problema_19_6.m"
        ```

</div>

<div class="problema" id="p19-7" markdown>

[![Figura 19.71 del libro](img/cap19/fig-19-71.png){ align=right width="160" loading="lazy" }](img/cap19/fig-19-71.png)

**19.7** — z11 = 29.88 Ω; z12 = 3.704 Ω; z21 = −70.37 Ω; z22 = 11.11 Ω

Análisis nodal con un puerto abierto y 1 A en el otro; red no recíproca (z12 = z21 no se cumple).

??? example "Código del problema 19.7"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap19/problemas/problema_19_7.cir"
        ```

    === "Python"

        ```python title="problema_19_7.py"
        --8<-- "src/course/respuestas/cap19/problemas/problema_19_7.py"
        ```

    === "Octave"

        ```matlab title="problema_19_7.m"
        --8<-- "src/course/respuestas/cap19/problemas/problema_19_7.m"
        ```

</div>

<div class="problema" id="p19-8" markdown>

[![Figura 19.72 del libro](img/cap19/fig-19-72.png){ align=right width="160" loading="lazy" }](img/cap19/fig-19-72.png)

**19.8** — z11 = 10.77∠21.80° Ω; z12 = 10.77∠21.80° Ω; z21 = 10.77∠21.80° Ω; z22 = 17∠28.07° Ω

Mallas con las tensiones mutuas (jωM·I); red recíproca (z12 = z21).

??? example "Código del problema 19.8"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap19/problemas/problema_19_8.cir"
        ```

    === "Python"

        ```python title="problema_19_8.py"
        --8<-- "src/course/respuestas/cap19/problemas/problema_19_8.py"
        ```

    === "Octave"

        ```matlab title="problema_19_8.m"
        --8<-- "src/course/respuestas/cap19/problemas/problema_19_8.m"
        ```

</div>

<div class="problema" id="p19-9" markdown>

**19.9** — z11 = 2.5 Ω; z12 = 1.25 Ω; z21 = 1.25 Ω; z22 = 3.125 Ω

z = y⁻¹: z11 = y22/Δy, z12 = −y12/Δy, z22 = y11/Δy.

??? example "Código del problema 19.9"

    === "Python"

        ```python title="problema_19_9.py"
        --8<-- "src/course/respuestas/cap19/problemas/problema_19_9.py"
        ```

    === "Octave"

        ```matlab title="problema_19_9.m"
        --8<-- "src/course/respuestas/cap19/problemas/problema_19_9.m"
        ```

</div>

<div class="problema" id="p19-10" markdown>

**19.10** — a) red = T con 20 Ω en serie en la entrada, 5 Ω en la rama común, 5 Ω en serie en la salida y una fuente de tensión 15·I2 en serie con el puerto 1 (+ del lado del borne); b) red = T con 1 Ω y 0.5 F en serie en la entrada, 1 F en la rama común y 2 H en serie en la salida

Equivalente en T (rama común = z12 o z21) más una fuente controlada por la diferencia z12 − z21. *Nota: Hay otras redes con los mismos parámetros; en a) se eligió la rama común igual a z21 para que todos los resistores sean positivos.*

??? example "Código del problema 19.10"

    === "Python"

        ```python title="problema_19_10.py"
        --8<-- "src/course/respuestas/cap19/problemas/problema_19_10.py"
        ```

    === "Octave"

        ```matlab title="problema_19_10.m"
        --8<-- "src/course/respuestas/cap19/problemas/problema_19_10.m"
        ```

</div>

<div class="problema" id="p19-11" markdown>

**19.11** — Z1 (serie, entrada) = 5.099∠78.69° Ω; Z3 (rama común) = 5.385∠−21.80° Ω; Z2 (serie, salida) = 3.162∠18.43° Ω; a ω = 1 rad/s = 1 Ω + 5 H; 5 Ω + 0.5 F; 3 Ω + 1 H

Equivalente en T de una red recíproca: z11 − z12, z12 y z22 − z12. *Nota: El enunciado no da la frecuencia: los elementos se dan para ω = 1 rad/s (jX → L = X H; −jX → C = 1/X F).*

??? example "Código del problema 19.11"

    === "Python"

        ```python title="problema_19_11.py"
        --8<-- "src/course/respuestas/cap19/problemas/problema_19_11.py"
        ```

    === "Octave"

        ```matlab title="problema_19_11.m"
        --8<-- "src/course/respuestas/cap19/problemas/problema_19_11.m"
        ```

</div>

<div class="problema" id="p19-12" markdown>

[![Figura 19.73 del libro](img/cap19/fig-19-73.png){ align=right width="160" loading="lazy" }](img/cap19/fig-19-73.png)

**19.12** — I1 = 0.8049 A; I2 = 0.1463 A; V1 = 7.171 V; V2 = −1.463 V

Fuente reducida a su Thevenin (12 V, 6 Ω) y carga V2 = −10·I2 con las ecuaciones z.

??? example "Código del problema 19.12"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap19/problemas/problema_19_12.cir"
        ```

    === "Python"

        ```python title="problema_19_12.py"
        --8<-- "src/course/respuestas/cap19/problemas/problema_19_12.py"
        ```

    === "Octave"

        ```matlab title="problema_19_12.m"
        --8<-- "src/course/respuestas/cap19/problemas/problema_19_12.m"
        ```

</div>

<div class="problema" id="p19-13" markdown>

[![Figura 19.74 del libro](img/cap19/fig-19-74.png){ align=right width="160" loading="lazy" }](img/cap19/fig-19-74.png)

**19.13** — I2 = 8.123∠156.04° A; P = 329.9 W

Ecuaciones z con V1 = 50 − 10·I1 y V2 = −ZL·I2; P = |I2|²·Re(ZL). *Nota: La tensión es eficaz, como indica el enunciado, así que la potencia no lleva el factor ½.*

??? example "Código del problema 19.13"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap19/problemas/problema_19_13.cir"
        ```

    === "Python"

        ```python title="problema_19_13.py"
        --8<-- "src/course/respuestas/cap19/problemas/problema_19_13.py"
        ```

    === "Octave"

        ```matlab title="problema_19_13.m"
        --8<-- "src/course/respuestas/cap19/problemas/problema_19_13.m"
        ```

</div>

<div class="problema" id="p19-14" markdown>

[![Figura 19.75 del libro](img/cap19/fig-19-75.png){ align=right width="160" loading="lazy" }](img/cap19/fig-19-75.png)

**19.14** — ZTh = $\mathbf{z}_{22} - \frac{\mathbf{z}_{12}\mathbf{z}_{21}}{\mathbf{z}_{11} + \mathbf{Z}_s}$; VTh = $\frac{\mathbf{z}_{21}}{\mathbf{z}_{11} + \mathbf{Z}_s}\mathbf{V}_s$

VTh con el puerto 2 abierto (I2 = 0); ZTh con Vs anulada y una fuente de prueba en el puerto 2.

??? example "Código del problema 19.14"

    === "Python"

        ```python title="problema_19_14.py"
        --8<-- "src/course/respuestas/cap19/problemas/problema_19_14.py"
        ```

    === "Octave"

        ```matlab title="problema_19_14.m"
        --8<-- "src/course/respuestas/cap19/problemas/problema_19_14.m"
        ```

</div>

<div class="problema" id="p19-15" markdown>

[![Figura 19.76 del libro](img/cap19/fig-19-76.png){ align=right width="160" loading="lazy" }](img/cap19/fig-19-76.png)

**19.15** — ZL = 24 Ω; Pmax = 384 W

Thevenin en el puerto 2 con las fórmulas de 19.14; máxima transferencia con ZL igual al conjugado de ZTh. *Nota: Tensión eficaz: Pmax = VTh²/(4·RTh) sin el factor ½.*

??? example "Código del problema 19.15"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap19/problemas/problema_19_15.cir"
        ```

    === "Python"

        ```python title="problema_19_15.py"
        --8<-- "src/course/respuestas/cap19/problemas/problema_19_15.py"
        ```

    === "Octave"

        ```matlab title="problema_19_15.m"
        --8<-- "src/course/respuestas/cap19/problemas/problema_19_15.m"
        ```

</div>

<div class="problema" id="p19-16" markdown>

[![Figura 19.77 del libro](img/cap19/fig-19-77.png){ align=right width="160" loading="lazy" }](img/cap19/fig-19-77.png)

**19.16** — VTh = 6∠90.00° V; ZTh = 6.4 Ω; Vo = 3.18∠147.99° V; vo(t) = $3.18\cos(2t + 148^\circ)$ V

Thevenin en a-b con las fórmulas de 19.14 y divisor de tensión con ZL = jωL = j4 Ω. *Nota: Fasores de pico, porque la fuente se da como función del tiempo.*

??? example "Código del problema 19.16"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap19/problemas/problema_19_16.cir"
        ```

    === "Python"

        ```python title="problema_19_16.py"
        --8<-- "src/course/respuestas/cap19/problemas/problema_19_16.py"
        ```

    === "Octave"

        ```matlab title="problema_19_16.m"
        --8<-- "src/course/respuestas/cap19/problemas/problema_19_16.m"
        ```

</div>

## Sección 19.3

<div class="problema" id="p19-17" markdown>

[![Figura 19.78 del libro](img/cap19/fig-19-78.png){ align=right width="160" loading="lazy" }](img/cap19/fig-19-78.png)

**19.17** — z11 = 4.8 Ω; z12 = −0.4 Ω; z21 = −0.4 Ω; z22 = 4.2 Ω; y11 = 0.21 S; y12 = 0.02 S; y21 = 0.02 S; y22 = 0.24 S

Análisis nodal del puente con un puerto abierto (z) o en corto (y); red recíproca (z12 = z21).

??? example "Código del problema 19.17"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap19/problemas/problema_19_17.cir"
        ```

    === "Python"

        ```python title="problema_19_17.py"
        --8<-- "src/course/respuestas/cap19/problemas/problema_19_17.py"
        ```

    === "Octave"

        ```matlab title="problema_19_17.m"
        --8<-- "src/course/respuestas/cap19/problemas/problema_19_17.m"
        ```

</div>

<div class="problema" id="p19-18" markdown>

[![Figura 19.79 del libro](img/cap19/fig-19-79.png){ align=right width="160" loading="lazy" }](img/cap19/fig-19-79.png)

**19.18** — y11 = 0.125 S; y12 = −0.08333 S; y21 = −0.08333 S; y22 = 0.5 S

Análisis nodal con un puerto en corto y 1 V en el otro; red recíproca (y12 = y21).

??? example "Código del problema 19.18"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap19/problemas/problema_19_18.cir"
        ```

    === "Python"

        ```python title="problema_19_18.py"
        --8<-- "src/course/respuestas/cap19/problemas/problema_19_18.py"
        ```

    === "Octave"

        ```matlab title="problema_19_18.m"
        --8<-- "src/course/respuestas/cap19/problemas/problema_19_18.m"
        ```

</div>

<div class="problema" id="p19-19" markdown>

[![Figura 19.80 del libro](img/cap19/fig-19-80.png){ align=right width="160" loading="lazy" }](img/cap19/fig-19-80.png)

**19.19** — y11(s) = $s + 0.5$ S; y12(s) = $-0.5$ S; y21(s) = $-0.5$ S; y22(s) = $\frac{0.5s + 1}{s}$ S

Definición de y con un puerto en cortocircuito, con admitancias en s; red recíproca.

??? example "Código del problema 19.19"

    === "Python"

        ```python title="problema_19_19.py"
        --8<-- "src/course/respuestas/cap19/problemas/problema_19_19.py"
        ```

    === "Octave"

        ```matlab title="problema_19_19.m"
        --8<-- "src/course/respuestas/cap19/problemas/problema_19_19.m"
        ```

</div>

<div class="problema" id="p19-20" markdown>

[![Figura 19.81 del libro](img/cap19/fig-19-81.png){ align=right width="160" loading="lazy" }](img/cap19/fig-19-81.png)

**19.20** — y11 = 0.75 S; y12 = 0 S; y21 = −0.5 S; y22 = 0.1667 S

Análisis nodal con un puerto en corto; la fuente controlada hace la red no recíproca (y12 = y21 no se cumple).

??? example "Código del problema 19.20"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap19/problemas/problema_19_20.cir"
        ```

    === "Python"

        ```python title="problema_19_20.py"
        --8<-- "src/course/respuestas/cap19/problemas/problema_19_20.py"
        ```

    === "Octave"

        ```matlab title="problema_19_20.m"
        --8<-- "src/course/respuestas/cap19/problemas/problema_19_20.m"
        ```

</div>

<div class="problema" id="p19-21" markdown>

[![Figura 19.82 del libro](img/cap19/fig-19-82.png){ align=right width="160" loading="lazy" }](img/cap19/fig-19-82.png)

**19.21** — y11 = 0.4 S; y12 = 0 S; y21 = −0.2 S; y22 = 0.1 S; circuito equivalente = en el puerto 1, 2.5 Ω (y11 = 0.4 S) solo, porque y12 = 0; en el puerto 2, 10 Ω (y22 = 0.1 S) en paralelo con una fuente de corriente y21·V1 = −0.2·V1 que entra por el borne +

LCK en los dos nodos; el modelo y es una admitancia y una fuente controlada por puerto.

??? example "Código del problema 19.21"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap19/problemas/problema_19_21.cir"
        ```

    === "Python"

        ```python title="problema_19_21.py"
        --8<-- "src/course/respuestas/cap19/problemas/problema_19_21.py"
        ```

    === "Octave"

        ```matlab title="problema_19_21.m"
        --8<-- "src/course/respuestas/cap19/problemas/problema_19_21.m"
        ```

</div>

<div class="problema" id="p19-22" markdown>

[![Figura 19.83 del libro](img/cap19/fig-19-83.png){ align=right width="160" loading="lazy" }](img/cap19/fig-19-83.png)

**19.22** — y11 = 0.4 S; y12 = −0.2 S; y21 = −0.2 S; y22 = 1.2 S

LCK con un puerto en corto y 1 V en el otro; red recíproca (y12 = y21), porque la fuente sólo depende de V2.

??? example "Código del problema 19.22"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap19/problemas/problema_19_22.cir"
        ```

    === "Python"

        ```python title="problema_19_22.py"
        --8<-- "src/course/respuestas/cap19/problemas/problema_19_22.py"
        ```

    === "Octave"

        ```matlab title="problema_19_22.m"
        --8<-- "src/course/respuestas/cap19/problemas/problema_19_22.m"
        ```

</div>

<div class="problema" id="p19-23" markdown>

[![Figura 19.84 del libro](img/cap19/fig-19-84.png){ align=right width="160" loading="lazy" }](img/cap19/fig-19-84.png)

**19.23** — a) y11(s) = $s + 2$ S; a) y12(s) = $-s - 1$ S; a) y21(s) = $-s - 1$ S; a) y22(s) = $\frac{s^{2} + s + 1}{s}$ S; b) V2(s) = $\frac{0.8s + 0.8}{s^{2} + 1.8s + 1.2}$

y de la π con admitancias en s; la red cargada con V1 = Vs − 1·I1 e I2 = −V2/2.

??? example "Código del problema 19.23"

    === "Python"

        ```python title="problema_19_23.py"
        --8<-- "src/course/respuestas/cap19/problemas/problema_19_23.py"
        ```

    === "Octave"

        ```matlab title="problema_19_23.m"
        --8<-- "src/course/respuestas/cap19/problemas/problema_19_23.m"
        ```

</div>

<div class="problema" id="p19-24" markdown>

**19.24** — R derivación en el puerto 1 = 4 Ω; R en serie = 4 Ω; R derivación en el puerto 2 = 8 Ω

Equivalente π de una red recíproca: −y12 en serie, y11 + y12 y y22 + y12 en derivación.

??? example "Código del problema 19.24"

    === "Python"

        ```python title="problema_19_24.py"
        --8<-- "src/course/respuestas/cap19/problemas/problema_19_24.py"
        ```

    === "Octave"

        ```matlab title="problema_19_24.m"
        --8<-- "src/course/respuestas/cap19/problemas/problema_19_24.m"
        ```

</div>

<div class="problema" id="p19-25" markdown>

**19.25** — R derivación en el puerto 1 = 2 Ω; R en serie = 2 Ω; R derivación en el puerto 2 = 1 Ω

Equivalente π: −y12 = 0.5 S en serie, y11 + y12 = 0.5 S y y22 + y12 = 1 S en derivación. *Nota: Es la red más simple con esos parámetros; hay otras equivalentes.*

??? example "Código del problema 19.25"

    === "Python"

        ```python title="problema_19_25.py"
        --8<-- "src/course/respuestas/cap19/problemas/problema_19_25.py"
        ```

    === "Octave"

        ```matlab title="problema_19_25.m"
        --8<-- "src/course/respuestas/cap19/problemas/problema_19_25.m"
        ```

</div>

<div class="problema" id="p19-26" markdown>

[![Figura 19.85 del libro](img/cap19/fig-19-85.png){ align=right width="160" loading="lazy" }](img/cap19/fig-19-85.png)

**19.26** — y11 = 1.5 S; y12 = 0.5 S; y21 = −3.5 S; y22 = −1.5 S

Análisis nodal con un puerto en corto y 1 V en el otro; red no recíproca (y12 = y21 no se cumple).

??? example "Código del problema 19.26"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap19/problemas/problema_19_26.cir"
        ```

    === "Python"

        ```python title="problema_19_26.py"
        --8<-- "src/course/respuestas/cap19/problemas/problema_19_26.py"
        ```

    === "Octave"

        ```matlab title="problema_19_26.m"
        --8<-- "src/course/respuestas/cap19/problemas/problema_19_26.m"
        ```

</div>

<div class="problema" id="p19-27" markdown>

[![Figura 19.86 del libro](img/cap19/fig-19-86.png){ align=right width="160" loading="lazy" }](img/cap19/fig-19-86.png)

**19.27** — y11 = 0.25 S; y12 = 0.025 S; y21 = 5 S; y22 = 0.6 S

Una ecuación por puerto (malla de entrada, LCK en la salida); red no recíproca (y12 = y21 no se cumple).

??? example "Código del problema 19.27"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap19/problemas/problema_19_27.cir"
        ```

    === "Python"

        ```python title="problema_19_27.py"
        --8<-- "src/course/respuestas/cap19/problemas/problema_19_27.py"
        ```

    === "Octave"

        ```matlab title="problema_19_27.m"
        --8<-- "src/course/respuestas/cap19/problemas/problema_19_27.m"
        ```

</div>

<div class="problema" id="p19-28" markdown>

[![Figura 19.65 del libro](img/cap19/fig-19-65.png){ align=right width="160" loading="lazy" }](img/cap19/fig-19-65.png)

**19.28** — y11 = 0.2941 S; y12 = −0.1765 S; y21 = −0.1765 S; y22 = 0.7059 S; V2 = 1 V; P = 0.5 W; P por análisis directo = 0.5 W

Ecuaciones y con I1 = 1 A e I2 = 0; el análisis nodal directo da la misma tensión en el de 2 Ω. *Nota: Se toma el puerto 2 abierto, porque el enunciado no le conecta nada.*

??? example "Código del problema 19.28"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap19/problemas/problema_19_28.cir"
        ```

    === "Python"

        ```python title="problema_19_28.py"
        --8<-- "src/course/respuestas/cap19/problemas/problema_19_28.py"
        ```

    === "Octave"

        ```matlab title="problema_19_28.m"
        --8<-- "src/course/respuestas/cap19/problemas/problema_19_28.m"
        ```

</div>

<div class="problema" id="p19-29" markdown>

[![Figura 19.87 del libro](img/cap19/fig-19-87.png){ align=right width="160" loading="lazy" }](img/cap19/fig-19-87.png)

**19.29** — y11 = 0.6 S; y12 = −0.4 S; y21 = −0.4 S; y22 = 0.6 S; a) V1 = 22 V; a) V2 = 8 V; b) V1 = 22 V; b) V2 = 8 V

a) Ecuaciones y resueltas para V1 y V2; b) análisis nodal directo con las fuentes: coinciden.

??? example "Código del problema 19.29"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap19/problemas/problema_19_29.cir"
        ```

    === "Python"

        ```python title="problema_19_29.py"
        --8<-- "src/course/respuestas/cap19/problemas/problema_19_29.py"
        ```

    === "Octave"

        ```matlab title="problema_19_29.m"
        --8<-- "src/course/respuestas/cap19/problemas/problema_19_29.m"
        ```

</div>

## Sección 19.4

<div class="problema" id="p19-30" markdown>

[![Figura 19.88 del libro](img/cap19/fig-19-88.png){ align=right width="160" loading="lazy" }](img/cap19/fig-19-88.png)

**19.30** — a) h11 = 24 Ω; a) h12 = 0.6; a) h21 = −0.6; a) h22 = 0.01 S; b) h11 = 10 Ω; b) h12 = 1; b) h21 = −1; b) h22 = 0.05 S

Definición de h: salida en corto (h11, h21) y entrada abierta (h12, h22); h12 = −h21, recíprocas.

??? example "Código del problema 19.30"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap19/problemas/problema_19_30.cir"
        ```

    === "Python"

        ```python title="problema_19_30.py"
        --8<-- "src/course/respuestas/cap19/problemas/problema_19_30.py"
        ```

    === "Octave"

        ```matlab title="problema_19_30.m"
        --8<-- "src/course/respuestas/cap19/problemas/problema_19_30.m"
        ```

</div>

<div class="problema" id="p19-31" markdown>

[![Figura 19.89 del libro](img/cap19/fig-19-89.png){ align=right width="160" loading="lazy" }](img/cap19/fig-19-89.png)

**19.31** — h11 = 3.8 Ω; h12 = 0.4; h21 = −3.6; h22 = 0.2 S

Análisis nodal con la salida en corto (h11, h21) y la entrada abierta (h12, h22); red no recíproca (h12 = −h21 no se cumple).

??? example "Código del problema 19.31"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap19/problemas/problema_19_31.cir"
        ```

    === "Python"

        ```python title="problema_19_31.py"
        --8<-- "src/course/respuestas/cap19/problemas/problema_19_31.py"
        ```

    === "Octave"

        ```matlab title="problema_19_31.m"
        --8<-- "src/course/respuestas/cap19/problemas/problema_19_31.m"
        ```

</div>

<div class="problema" id="p19-32" markdown>

[![Figura 19.90 del libro](img/cap19/fig-19-90.png){ align=right width="160" loading="lazy" }](img/cap19/fig-19-90.png)

**19.32** — h11(s) = $\frac{s^{3} + s^{2} + 2s + 1}{s^{2} + 1}$ Ω; h12(s) = $\frac{1}{s^{2} + 1}$; h21(s) = $\frac{-1}{s^{2} + 1}$; h22(s) = $\frac{s}{s^{2} + 1}$ S; g11(s) = $\frac{s}{s^{2} + s + 1}$ S; g12(s) = $\frac{-1}{s^{2} + s + 1}$; g21(s) = $\frac{1}{s^{2} + s + 1}$; g22(s) = $\frac{s^{3} + s^{2} + 2s + 1}{s^{2} + s + 1}$ Ω

h de la T con impedancias en s (corto y abierto en la salida); g como inversa de h.

??? example "Código del problema 19.32"

    === "Python"

        ```python title="problema_19_32.py"
        --8<-- "src/course/respuestas/cap19/problemas/problema_19_32.py"
        ```

    === "Octave"

        ```matlab title="problema_19_32.m"
        --8<-- "src/course/respuestas/cap19/problemas/problema_19_32.m"
        ```

</div>

<div class="problema" id="p19-33" markdown>

[![Figura 19.91 del libro](img/cap19/fig-19-91.png){ align=right width="160" loading="lazy" }](img/cap19/fig-19-91.png)

**19.33** — h11 = 3.333∠22.62° Ω; h12 = 0.4623∠−33.69°; h21 = 0.4623∠146.31°; h22 = 0.2924∠74.74° S

Definición de h con divisores; red recíproca (h12 = −h21).

??? example "Código del problema 19.33"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap19/problemas/problema_19_33.cir"
        ```

    === "Python"

        ```python title="problema_19_33.py"
        --8<-- "src/course/respuestas/cap19/problemas/problema_19_33.py"
        ```

    === "Octave"

        ```matlab title="problema_19_33.m"
        --8<-- "src/course/respuestas/cap19/problemas/problema_19_33.m"
        ```

</div>

<div class="problema" id="p19-34" markdown>

[![Figura 19.92 del libro](img/cap19/fig-19-92.png){ align=right width="160" loading="lazy" }](img/cap19/fig-19-92.png)

**19.34** — h11 = 85 Ω; h12 = 0.25; h21 = 14.75; h22 = 0.0725 S; g11 = 0.02929 S; g12 = −0.101; g21 = −5.96; g22 = 34.34 Ω

Análisis nodal con un puerto en corto y el otro abierto; g = h⁻¹; red no recíproca (h12 = −h21 no se cumple).

??? example "Código del problema 19.34"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap19/problemas/problema_19_34.cir"
        ```

    === "Python"

        ```python title="problema_19_34.py"
        --8<-- "src/course/respuestas/cap19/problemas/problema_19_34.py"
        ```

    === "Octave"

        ```matlab title="problema_19_34.m"
        --8<-- "src/course/respuestas/cap19/problemas/problema_19_34.m"
        ```

</div>

<div class="problema" id="p19-35" markdown>

[![Figura 19.93 del libro](img/cap19/fig-19-93.png){ align=right width="160" loading="lazy" }](img/cap19/fig-19-93.png)

**19.35** — h11 = 2 Ω; h12 = 0.5; h21 = −0.5; h22 = 0 S

Transformador ideal (V2 = 2·V1, I2 = −I1/2) con la salida en corto o la entrada abierta.

??? example "Código del problema 19.35"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap19/problemas/problema_19_35.cir"
        ```

    === "Python"

        ```python title="problema_19_35.py"
        --8<-- "src/course/respuestas/cap19/problemas/problema_19_35.py"
        ```

    === "Octave"

        ```matlab title="problema_19_35.m"
        --8<-- "src/course/respuestas/cap19/problemas/problema_19_35.m"
        ```

</div>

<div class="problema" id="p19-36" markdown>

[![Figura 19.94 del libro](img/cap19/fig-19-94.png){ align=right width="160" loading="lazy" }](img/cap19/fig-19-94.png)

**19.36** — a) V2/V1 = 0.2941; b) I2/I1 = −1.6; c) I1/V1 = 0.007353 S; d) V2/I1 = 40 Ω

Ecuaciones h con la carga: I2 = h21·I1/(1 + h22·ZL), V2 = −ZL·I2, V1 = h11·I1 + h12·V2.

??? example "Código del problema 19.36"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap19/problemas/problema_19_36.cir"
        ```

    === "Python"

        ```python title="problema_19_36.py"
        --8<-- "src/course/respuestas/cap19/problemas/problema_19_36.py"
        ```

    === "Octave"

        ```matlab title="problema_19_36.m"
        --8<-- "src/course/respuestas/cap19/problemas/problema_19_36.m"
        ```

</div>

<div class="problema" id="p19-37" markdown>

[![Figura 19.79 del libro](img/cap19/fig-19-79.png){ align=right width="160" loading="lazy" }](img/cap19/fig-19-79.png)

**19.37** — h11 = 8 Ω; h12 = 0.6667; h21 = −0.6667; h22 = 0.4444 S; V (5 Ω) = 1.19 V; V por análisis directo = 1.19 V

Ecuaciones h con V1 = 10 V y V2 = −5·I2; el análisis nodal directo da el mismo resultado.

??? example "Código del problema 19.37"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap19/problemas/problema_19_37.cir"
        ```

    === "Python"

        ```python title="problema_19_37.py"
        --8<-- "src/course/respuestas/cap19/problemas/problema_19_37.py"
        ```

    === "Octave"

        ```matlab title="problema_19_37.m"
        --8<-- "src/course/respuestas/cap19/problemas/problema_19_37.m"
        ```

</div>

<div class="problema" id="p19-38" markdown>

[![Figura 19.95 del libro](img/cap19/fig-19-95.png){ align=right width="160" loading="lazy" }](img/cap19/fig-19-95.png)

**19.38** — Zent = 333.3 Ω; Zsal = 650 Ω

Zent con la carga en las ecuaciones h; Zsal con Vs anulada y una fuente de prueba en la salida.

??? example "Código del problema 19.38"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap19/problemas/problema_19_38.cir"
        ```

    === "Python"

        ```python title="problema_19_38.py"
        --8<-- "src/course/respuestas/cap19/problemas/problema_19_38.py"
        ```

    === "Octave"

        ```matlab title="problema_19_38.m"
        --8<-- "src/course/respuestas/cap19/problemas/problema_19_38.m"
        ```

</div>

<div class="problema" id="p19-39" markdown>

[![Figura 19.96 del libro](img/cap19/fig-19-96.png){ align=right width="160" loading="lazy" }](img/cap19/fig-19-96.png)

**19.39** — g11 = $\frac{1}{R_1 + R_2}$ S; g12 = $-\frac{R_2}{R_1 + R_2}$; g21 = $\frac{R_2}{R_1 + R_2}$; g22 = $R_3 + \frac{R_1 R_2}{R_1 + R_2}$ Ω

Definición de g: salida abierta (g11, g21) y entrada en corto (g12, g22).

??? example "Código del problema 19.39"

    === "Python"

        ```python title="problema_19_39.py"
        --8<-- "src/course/respuestas/cap19/problemas/problema_19_39.py"
        ```

    === "Octave"

        ```matlab title="problema_19_39.m"
        --8<-- "src/course/respuestas/cap19/problemas/problema_19_39.m"
        ```

</div>

<div class="problema" id="p19-40" markdown>

[![Figura 19.97 del libro](img/cap19/fig-19-97.png){ align=right width="160" loading="lazy" }](img/cap19/fig-19-97.png)

**19.40** — g11 = 0.07454∠26.57° S; g12 = 0.8944∠−153.43°; g21 = 0.8944∠26.57°; g22 = 5.727∠65.22° Ω

Fórmulas de g de la T (19.39) con Z1 = −j6, Z2 = 12, Z3 = j10.

??? example "Código del problema 19.40"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap19/problemas/problema_19_40.cir"
        ```

    === "Python"

        ```python title="problema_19_40.py"
        --8<-- "src/course/respuestas/cap19/problemas/problema_19_40.py"
        ```

    === "Octave"

        ```matlab title="problema_19_40.m"
        --8<-- "src/course/respuestas/cap19/problemas/problema_19_40.m"
        ```

</div>

<div class="problema" id="p19-41" markdown>

[![Figura 19.75 del libro](img/cap19/fig-19-75.png){ align=right width="160" loading="lazy" }](img/cap19/fig-19-75.png)

**19.41** — I2/I1 = $\frac{-\mathbf{g}_{21}}{\mathbf{g}_{11}\mathbf{Z}_L + \Delta_g}$; V2/Vs = $\frac{\mathbf{g}_{21}\mathbf{Z}_L}{(1 + \mathbf{g}_{11}\mathbf{Z}_s)(\mathbf{g}_{22} + \mathbf{Z}_L) - \mathbf{g}_{21}\mathbf{g}_{12}\mathbf{Z}_s}$

Se elimina V1 entre las dos ecuaciones g con V2 = −ZL·I2 y Vs = V1 + Zs·I1.

??? example "Código del problema 19.41"

    === "Python"

        ```python title="problema_19_41.py"
        --8<-- "src/course/respuestas/cap19/problemas/problema_19_41.py"
        ```

    === "Octave"

        ```matlab title="problema_19_41.m"
        --8<-- "src/course/respuestas/cap19/problemas/problema_19_41.m"
        ```

</div>

<div class="problema" id="p19-42" markdown>

**19.42** — entrada = 600 Ω en serie con una fuente de tensión controlada 10⁻³·V2 (+ hacia el borne +); salida = fuente de corriente controlada 120·I1 con la flecha del borne + al borne − (así I2 = h21·I1 con la salida en corto), en paralelo con 1/h22 = 500 kΩ

Modelo de la figura 19.20: Thevenin (h11, h12·V2) en la entrada y Norton (h21·I1, h22) en la salida.

??? example "Código del problema 19.42"

    === "Python"

        ```python title="problema_19_42.py"
        --8<-- "src/course/respuestas/cap19/problemas/problema_19_42.py"
        ```

    === "Octave"

        ```matlab title="problema_19_42.m"
        --8<-- "src/course/respuestas/cap19/problemas/problema_19_42.m"
        ```

</div>

## Sección 19.5

<div class="problema" id="p19-43" markdown>

[![Figura 19.98 del libro](img/cap19/fig-19-98.png){ align=right width="160" loading="lazy" }](img/cap19/fig-19-98.png)

**19.43** — a) matriz T = $\begin{bmatrix} 1 & \mathbf{Z} \\ 0 & 1 \end{bmatrix}$; b) matriz T = $\begin{bmatrix} 1 & 0 \\ \mathbf{Y} & 1 \end{bmatrix}$

Ensayos de la definición: salida abierta (A, C) y en corto (B, D); las dos cumplen AD − BC = 1. *Nota: La impedancia en serie no tiene parámetros z (C = 0) y la admitancia en derivación no tiene y (B = 0).*

??? example "Código del problema 19.43"

    === "Python"

        ```python title="problema_19_43.py"
        --8<-- "src/course/respuestas/cap19/problemas/problema_19_43.py"
        ```

    === "Octave"

        ```matlab title="problema_19_43.m"
        --8<-- "src/course/respuestas/cap19/problemas/problema_19_43.m"
        ```

</div>

<div class="problema" id="p19-44" markdown>

[![Figura 19.99 del libro](img/cap19/fig-19-99.png){ align=right width="160" loading="lazy" }](img/cap19/fig-19-99.png)

**19.44** — A = 0.8435∠24.23°; B = 26.31∠105.26° Ω; C = 0.0416∠33.69° S; D = 0.8771∠52.13°

Análisis nodal con la salida abierta (A, C) y en corto (B, D); red recíproca (AD − BC = 1).

??? example "Código del problema 19.44"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap19/problemas/problema_19_44.cir"
        ```

    === "Python"

        ```python title="problema_19_44.py"
        --8<-- "src/course/respuestas/cap19/problemas/problema_19_44.py"
        ```

    === "Octave"

        ```matlab title="problema_19_44.m"
        --8<-- "src/course/respuestas/cap19/problemas/problema_19_44.m"
        ```

</div>

<div class="problema" id="p19-45" markdown>

[![Figura 19.100 del libro](img/cap19/fig-19-100.png){ align=right width="160" loading="lazy" }](img/cap19/fig-19-100.png)

**19.45** — A = 1.118∠−26.57°; B = 2∠−90.00° Ω; C = 0.25 S; D = 1

Cascada de una impedancia en serie y una admitancia en derivación.

??? example "Código del problema 19.45"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap19/problemas/problema_19_45.cir"
        ```

    === "Python"

        ```python title="problema_19_45.py"
        --8<-- "src/course/respuestas/cap19/problemas/problema_19_45.py"
        ```

    === "Octave"

        ```matlab title="problema_19_45.m"
        --8<-- "src/course/respuestas/cap19/problemas/problema_19_45.m"
        ```

</div>

<div class="problema" id="p19-46" markdown>

[![Figura 19.101 del libro](img/cap19/fig-19-101.png){ align=right width="160" loading="lazy" }](img/cap19/fig-19-101.png)

**19.46** — A = −0.1667; B = 0.8333 Ω; C = −0.5 S; D = 0.5

Análisis nodal con la salida abierta y en corto; red no recíproca (AD − BC = 1 no se cumple).

??? example "Código del problema 19.46"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap19/problemas/problema_19_46.cir"
        ```

    === "Python"

        ```python title="problema_19_46.py"
        --8<-- "src/course/respuestas/cap19/problemas/problema_19_46.py"
        ```

    === "Octave"

        ```matlab title="problema_19_46.m"
        --8<-- "src/course/respuestas/cap19/problemas/problema_19_46.m"
        ```

</div>

<div class="problema" id="p19-47" markdown>

[![Figura 19.102 del libro](img/cap19/fig-19-102.png){ align=right width="160" loading="lazy" }](img/cap19/fig-19-102.png)

**19.47** — A, B, C, D = no existen (no hay transferencia: z12 = z21 = 0); z11 = 1 Ω; z12 = 0 Ω; z21 = 0 Ω; z22 = 2.4 Ω

Análisis nodal: la fuente 5·Vx en paralelo con el resistor de Vx fuerza Vx = 0. *Nota: Tal como está dibujada, la red no transmite nada de un puerto al otro y sus parámetros de transmisión no existen (A = V1/V2 con I2 = 0 sería infinito); se dan los z, que sí existen. Es probable que la figura tenga la fuente o el resistor en otro lugar.*

??? example "Código del problema 19.47"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap19/problemas/problema_19_47.cir"
        ```

    === "Python"

        ```python title="problema_19_47.py"
        --8<-- "src/course/respuestas/cap19/problemas/problema_19_47.py"
        ```

    === "Octave"

        ```matlab title="problema_19_47.m"
        --8<-- "src/course/respuestas/cap19/problemas/problema_19_47.m"
        ```

</div>

<div class="problema" id="p19-48" markdown>

**19.48** — a) Zent = 20 Ω; b) Zent = 40 Ω

Ecuaciones de transmisión con V2 = 0 (Zent = B/D) y con I2 = 0 (Zent = A/C). *Nota: AD − BC = 3: la red no es recíproca. El escaneo del enunciado sólo muestra los incisos a) y b).*

??? example "Código del problema 19.48"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap19/problemas/problema_19_48.cir"
        ```

    === "Python"

        ```python title="problema_19_48.py"
        --8<-- "src/course/respuestas/cap19/problemas/problema_19_48.py"
        ```

    === "Octave"

        ```matlab title="problema_19_48.m"
        --8<-- "src/course/respuestas/cap19/problemas/problema_19_48.m"
        ```

</div>

<div class="problema" id="p19-49" markdown>

[![Figura 19.103 del libro](img/cap19/fig-19-103.png){ align=right width="160" loading="lazy" }](img/cap19/fig-19-103.png)

**19.49** — A(s) = $\frac{2s + 1}{s}$; B(s) = $\frac{1}{s}$ Ω; C(s) = $\frac{3s^{2} + 4s + 1}{s}$ S; D(s) = $\frac{2s + 1}{s}$

Producto de las matrices de transmisión de los tres bloques; AD − BC = 1 (recíproca).

??? example "Código del problema 19.49"

    === "Python"

        ```python title="problema_19_49.py"
        --8<-- "src/course/respuestas/cap19/problemas/problema_19_49.py"
        ```

    === "Octave"

        ```matlab title="problema_19_49.m"
        --8<-- "src/course/respuestas/cap19/problemas/problema_19_49.m"
        ```

</div>

<div class="problema" id="p19-50" markdown>

[![Figura 19.104 del libro](img/cap19/fig-19-104.png){ align=right width="160" loading="lazy" }](img/cap19/fig-19-104.png)

**19.50** — a(s) = $0.25s^{2} + 1$; b(s) = $0.5s^{2} + s + 2$ Ω; c(s) = $0.25s$ S; d(s) = $0.5s + 1$

Cascada de bloques recorrida del puerto 2 al 1 (la red invertida); ad − bc = 1.

??? example "Código del problema 19.50"

    === "Python"

        ```python title="problema_19_50.py"
        --8<-- "src/course/respuestas/cap19/problemas/problema_19_50.py"
        ```

    === "Octave"

        ```matlab title="problema_19_50.m"
        --8<-- "src/course/respuestas/cap19/problemas/problema_19_50.m"
        ```

</div>

<div class="problema" id="p19-51" markdown>

[![Figura 19.105 del libro](img/cap19/fig-19-105.png){ align=right width="160" loading="lazy" }](img/cap19/fig-19-105.png)

**19.51** — a = −2; b = 5.385∠−111.80° Ω; c = 1∠−90.00° S; d = 2.236∠−26.57°

Puerto 1 abierto (a, c) y en corto (b, d) con 1 V en el puerto 2; ad − bc = 1 (recíproca).

??? example "Código del problema 19.51"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap19/problemas/problema_19_51.cir"
        ```

    === "Python"

        ```python title="problema_19_51.py"
        --8<-- "src/course/respuestas/cap19/problemas/problema_19_51.py"
        ```

    === "Octave"

        ```matlab title="problema_19_51.m"
        --8<-- "src/course/respuestas/cap19/problemas/problema_19_51.m"
        ```

</div>

## Sección 19.6

<div class="problema" id="p19-52" markdown>

[![Figura 19.106 del libro](img/cap19/fig-19-106.png){ align=right width="160" loading="lazy" }](img/cap19/fig-19-106.png)

**19.52** — a) h11 = $R_1 + \frac{R_2 R_3}{R_2 + R_3}$ Ω; a) h12, h21 = $\pm\frac{R_2}{R_2 + R_3}$; a) h22 = $\frac{1}{R_2 + R_3}$ S; b) A, B, C, D = $1 + \frac{R_1}{R_2},\ R_3 + \frac{R_1}{R_2}(R_2 + R_3),\ \frac{1}{R_2},\ 1 + \frac{R_3}{R_2}$

Ensayos de la definición sobre la T con divisores de tensión y de corriente. *Nota: El enunciado imprime h11 = R1 + R2·R3/(R1 + R3); el denominador correcto es R2 + R3, porque con la salida en corto R2 y R3 quedan en paralelo. Los otros siete parámetros coinciden con los impresos.*

??? example "Código del problema 19.52"

    === "Python"

        ```python title="problema_19_52.py"
        --8<-- "src/course/respuestas/cap19/problemas/problema_19_52.py"
        ```

    === "Octave"

        ```matlab title="problema_19_52.m"
        --8<-- "src/course/respuestas/cap19/problemas/problema_19_52.m"
        ```

</div>

<div class="problema" id="p19-53" markdown>

**19.53** — z11 = $\frac{\mathbf{A}}{\mathbf{C}}$ Ω; z12 = $\frac{\mathbf{A}\mathbf{D} - \mathbf{B}\mathbf{C}}{\mathbf{C}}$ Ω; z21 = $\frac{1}{\mathbf{C}}$ Ω; z22 = $\frac{\mathbf{D}}{\mathbf{C}}$ Ω

Se despejan V1 y V2 de las ecuaciones de transmisión en función de I1 e I2. *Nota: Existen si C ≠ 0.*

??? example "Código del problema 19.53"

    === "Python"

        ```python title="problema_19_53.py"
        --8<-- "src/course/respuestas/cap19/problemas/problema_19_53.py"
        ```

    === "Octave"

        ```matlab title="problema_19_53.m"
        --8<-- "src/course/respuestas/cap19/problemas/problema_19_53.m"
        ```

</div>

<div class="problema" id="p19-54" markdown>

**19.54** — A = $-\frac{\mathbf{y}_{22}}{\mathbf{y}_{21}}$; B = $-\frac{1}{\mathbf{y}_{21}}$ Ω; C = $-\frac{\Delta_y}{\mathbf{y}_{21}}$ S; D = $-\frac{\mathbf{y}_{11}}{\mathbf{y}_{21}}$

De I2 = y21·V1 + y22·V2 se obtiene V1 en función de V2 y −I2; se reemplaza en la de I1.

??? example "Código del problema 19.54"

    === "Python"

        ```python title="problema_19_54.py"
        --8<-- "src/course/respuestas/cap19/problemas/problema_19_54.py"
        ```

    === "Octave"

        ```matlab title="problema_19_54.m"
        --8<-- "src/course/respuestas/cap19/problemas/problema_19_54.m"
        ```

</div>

<div class="problema" id="p19-55" markdown>

**19.55** — g11 = $\frac{1}{\mathbf{z}_{11}}$ S; g12 = $-\frac{\mathbf{z}_{12}}{\mathbf{z}_{11}}$; g21 = $\frac{\mathbf{z}_{21}}{\mathbf{z}_{11}}$; g22 = $\frac{\Delta_z}{\mathbf{z}_{11}}$ Ω

Se despeja I1 de la primera ecuación z y se reemplaza en la segunda.

??? example "Código del problema 19.55"

    === "Python"

        ```python title="problema_19_55.py"
        --8<-- "src/course/respuestas/cap19/problemas/problema_19_55.py"
        ```

    === "Octave"

        ```matlab title="problema_19_55.m"
        --8<-- "src/course/respuestas/cap19/problemas/problema_19_55.m"
        ```

</div>

<div class="problema" id="p19-56" markdown>

[![Figura 19.107 del libro](img/cap19/fig-19-107.png){ align=right width="160" loading="lazy" }](img/cap19/fig-19-107.png)

**19.56** — Vo/Vs = −134.6

Ecuaciones h con V1 = Vs − 1000·I1 y V2 = −2000·I2.

??? example "Código del problema 19.56"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap19/problemas/problema_19_56.cir"
        ```

    === "Python"

        ```python title="problema_19_56.py"
        --8<-- "src/course/respuestas/cap19/problemas/problema_19_56.py"
        ```

    === "Octave"

        ```matlab title="problema_19_56.m"
        --8<-- "src/course/respuestas/cap19/problemas/problema_19_56.m"
        ```

</div>

<div class="problema" id="p19-57" markdown>

**19.57** — z11 = 3 Ω; z12 = 1 Ω; z21 = 1 Ω; z22 = 7 Ω; y11 = 0.35 S; y12 = −0.05 S; y21 = −0.05 S; y22 = 0.15 S; h11 = 2.857 Ω; h12 = 0.1429; h21 = −0.1429; h22 = 0.1429 S; g11 = 0.3333 S; g12 = −0.3333; g21 = 0.3333; g22 = 6.667 Ω; a = 7; b = 20 Ω; c = 1 S; d = 3

Fórmulas de la tabla 19.1 desde T (z = [A, ΔT; 1, D]/C, …); ΔT = 1, red recíproca.

??? example "Código del problema 19.57"

    === "Python"

        ```python title="problema_19_57.py"
        --8<-- "src/course/respuestas/cap19/problemas/problema_19_57.py"
        ```

    === "Octave"

        ```matlab title="problema_19_57.m"
        --8<-- "src/course/respuestas/cap19/problemas/problema_19_57.m"
        ```

</div>

<div class="problema" id="p19-58" markdown>

**19.58** — a) y11 = 1 S; a) y12 = −2 S; a) y21 = −2 S; a) y22 = 4.4 S; b) A = 2.2; b) B = 0.5 Ω; b) C = 0.2 S; b) D = 0.5

Se reconocen los h y se convierten: y = [1, −h12; h21, Δh]/h11 y T = [−Δh, −h11; −h22, −1]/h21.

??? example "Código del problema 19.58"

    === "Python"

        ```python title="problema_19_58.py"
        --8<-- "src/course/respuestas/cap19/problemas/problema_19_58.py"
        ```

    === "Octave"

        ```matlab title="problema_19_58.m"
        --8<-- "src/course/respuestas/cap19/problemas/problema_19_58.m"
        ```

</div>

<div class="problema" id="p19-59" markdown>

**19.59** — a) z11 = 16.67 Ω; a) z12 = 6.667 Ω; a) z21 = 3.333 Ω; a) z22 = 3.333 Ω; b) y11 = 0.1 S; b) y12 = −0.2 S; b) y21 = −0.1 S; b) y22 = 0.5 S; c) h11 = 10 Ω; c) h12 = 2; c) h21 = −1; c) h22 = 0.3 S; d) A = 5; d) B = 10 Ω; d) C = 0.3 S; d) D = 1

Tabla de conversiones desde g (h = g⁻¹, z = [1, −g12; g21, Δg]/g11, …); red no recíproca (g12 = −g21 no se cumple).

??? example "Código del problema 19.59"

    === "Python"

        ```python title="problema_19_59.py"
        --8<-- "src/course/respuestas/cap19/problemas/problema_19_59.py"
        ```

    === "Octave"

        ```matlab title="problema_19_59.m"
        --8<-- "src/course/respuestas/cap19/problemas/problema_19_59.m"
        ```

</div>

<div class="problema" id="p19-60" markdown>

**19.60** — rama de entrada = 2 kΩ en serie con 3 mH; rama común = 2 kΩ; rama de salida = 3 kΩ en serie con 1 nF

Equivalente en T de una red recíproca, con jωL = j3 kΩ y 1/(ωC) = 1 kΩ a ω = 10⁶ rad/s.

??? example "Código del problema 19.60"

    === "Python"

        ```python title="problema_19_60.py"
        --8<-- "src/course/respuestas/cap19/problemas/problema_19_60.py"
        ```

    === "Octave"

        ```matlab title="problema_19_60.m"
        --8<-- "src/course/respuestas/cap19/problemas/problema_19_60.m"
        ```

</div>

<div class="problema" id="p19-61" markdown>

[![Figura 19.108 del libro](img/cap19/fig-19-108.png){ align=right width="160" loading="lazy" }](img/cap19/fig-19-108.png)

**19.61** — a) z11 = 1.667 Ω; a) z12 = 1.333 Ω; a) z21 = 1.333 Ω; a) z22 = 1.667 Ω; b) h11 = 0.6 Ω; b) h12 = 0.8; b) h21 = −0.8; b) h22 = 0.6 S; c) A = 1.25; c) B = 0.75 Ω; c) C = 0.75 S; c) D = 1.25

Análisis nodal con un puerto abierto (z) y conversiones de la tabla 19.1; red simétrica y recíproca.

??? example "Código del problema 19.61"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap19/problemas/problema_19_61.cir"
        ```

    === "Python"

        ```python title="problema_19_61.py"
        --8<-- "src/course/respuestas/cap19/problemas/problema_19_61.py"
        ```

    === "Octave"

        ```matlab title="problema_19_61.m"
        --8<-- "src/course/respuestas/cap19/problemas/problema_19_61.m"
        ```

</div>

<div class="problema" id="p19-62" markdown>

[![Figura 19.109 del libro](img/cap19/fig-19-109.png){ align=right width="160" loading="lazy" }](img/cap19/fig-19-109.png)

**19.62** — z11 = $4\times 10^{4}$ Ω; z12 = 0 Ω; z21 = $1.05\times 10^{5}$ Ω; z22 = $4\times 10^{4}$ Ω; A = 0.381; B = $1.524\times 10^{4}$ Ω; C = $9.524\times 10^{-6}$ S; D = 0.381

AO ideal (V+ = V−, sin corriente de entrada) con un puerto abierto; T con la tabla 19.1.

??? example "Código del problema 19.62"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap19/problemas/problema_19_62.cir"
        ```

    === "Python"

        ```python title="problema_19_62.py"
        --8<-- "src/course/respuestas/cap19/problemas/problema_19_62.py"
        ```

    === "Octave"

        ```matlab title="problema_19_62.m"
        --8<-- "src/course/respuestas/cap19/problemas/problema_19_62.m"
        ```

</div>

<div class="problema" id="p19-63" markdown>

[![Figura 19.110 del libro](img/cap19/fig-19-110.png){ align=right width="160" loading="lazy" }](img/cap19/fig-19-110.png)

**19.63** — z11 = 0.8 Ω; z12 = 2.4 Ω; z21 = 2.4 Ω; z22 = 7.2 Ω

Impedancias reflejadas por el transformador (n² = 9) con un puerto abierto; red recíproca (z12 = z21).

??? example "Código del problema 19.63"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap19/problemas/problema_19_63.cir"
        ```

    === "Python"

        ```python title="problema_19_63.py"
        --8<-- "src/course/respuestas/cap19/problemas/problema_19_63.py"
        ```

    === "Octave"

        ```matlab title="problema_19_63.m"
        --8<-- "src/course/respuestas/cap19/problemas/problema_19_63.m"
        ```

</div>

<div class="problema" id="p19-64" markdown>

[![Figura 19.111 del libro](img/cap19/fig-19-111.png){ align=right width="160" loading="lazy" }](img/cap19/fig-19-111.png)

**19.64** — y, h = no existen; g11 = $4.969\times 10^{-5}$∠2.82° S; g12 = 0; g21 = 0.1978∠98.53°; g22 = 0 Ω; z11 = $2.012\times 10^{4}$∠−2.82° Ω; z12 = 0 Ω; z21 = 3980∠95.71° Ω; z22 = 0 Ω

Análisis nodal a ω = 1000 rad/s con el AO ideal; se buscan los conjuntos que existen. *Nota: Con un AO ideal la salida no se puede poner en corto ni imponerle una tensión: los parámetros y y h, que piden V2 = 0 o V2 independiente de V1, no existen. Se dan los g (g12 = g22 = 0) y los z, que describen la misma red; con un AO real (ganancia y resistencia de salida finitas) los y existirían.*

??? example "Código del problema 19.64"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap19/problemas/problema_19_64.cir"
        ```

    === "Python"

        ```python title="problema_19_64.py"
        --8<-- "src/course/respuestas/cap19/problemas/problema_19_64.py"
        ```

    === "Octave"

        ```matlab title="problema_19_64.m"
        --8<-- "src/course/respuestas/cap19/problemas/problema_19_64.m"
        ```

</div>

## Sección 19.7

<div class="problema" id="p19-65" markdown>

[![Figura 19.112 del libro](img/cap19/fig-19-112.png){ align=right width="160" loading="lazy" }](img/cap19/fig-19-112.png)

**19.65** — y11 = 0.5 S; y12 = −0.5 S; y21 = −0.5 S; y22 = 0.8333 S

Análisis nodal del circuito completo tal como está dibujado (puerto en corto, 1 V en el otro). *Nota: La suma de los z ([4, 2; 2, 2] + [2, 1; 1, 1]) daría y11 = 0.3333 S, y12 = −0.3333 S, y22 = 0.6667 S, pero no es válida: el lazo une los dos bornes superiores de la red de abajo y cortocircuita su resistor serie de 1 Ω, de modo que la corriente que entra a esa red por un borne no sale por el otro del mismo puerto.*

??? example "Código del problema 19.65"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap19/problemas/problema_19_65.cir"
        ```

    === "Python"

        ```python title="problema_19_65.py"
        --8<-- "src/course/respuestas/cap19/problemas/problema_19_65.py"
        ```

    === "Octave"

        ```matlab title="problema_19_65.m"
        --8<-- "src/course/respuestas/cap19/problemas/problema_19_65.m"
        ```

</div>

<div class="problema" id="p19-66" markdown>

[![Figura 19.113 del libro](img/cap19/fig-19-113.png){ align=right width="160" loading="lazy" }](img/cap19/fig-19-113.png)

**19.66** — z11 = 600 Ω; z12 = 100 Ω; z21 = 100 Ω; z22 = 200 Ω; Vo/Vs = 0.09375

Conexión en serie (suma de z) y red cargada con la fuente de 60 Ω y los 300 Ω.

??? example "Código del problema 19.66"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap19/problemas/problema_19_66.cir"
        ```

    === "Python"

        ```python title="problema_19_66.py"
        --8<-- "src/course/respuestas/cap19/problemas/problema_19_66.py"
        ```

    === "Octave"

        ```matlab title="problema_19_66.m"
        --8<-- "src/course/respuestas/cap19/problemas/problema_19_66.m"
        ```

</div>

<div class="problema" id="p19-67" markdown>

[![Figura 19.114 del libro](img/cap19/fig-19-114.png){ align=right width="160" loading="lazy" }](img/cap19/fig-19-114.png)

**19.67** — A = 4; B = 63.33 Ω; C = 0.3 S; D = 5

Conexión en paralelo (suma de y) y conversión a transmisión; AD − BC = 1.

??? example "Código del problema 19.67"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap19/problemas/problema_19_67.cir"
        ```

    === "Python"

        ```python title="problema_19_67.py"
        --8<-- "src/course/respuestas/cap19/problemas/problema_19_67.py"
        ```

    === "Octave"

        ```matlab title="problema_19_67.m"
        --8<-- "src/course/respuestas/cap19/problemas/problema_19_67.m"
        ```

</div>

<div class="problema" id="p19-68" markdown>

[![Figura 19.115 del libro](img/cap19/fig-19-115.png){ align=right width="160" loading="lazy" }](img/cap19/fig-19-115.png)

**19.68** — h11 = 0.3333 Ω; h12 = 0.5; h21 = −0.5; h22 = 2.25 S

Conexión en paralelo (suma de y) y conversión a h; las dos π comparten la línea inferior.

??? example "Código del problema 19.68"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap19/problemas/problema_19_68.cir"
        ```

    === "Python"

        ```python title="problema_19_68.py"
        --8<-- "src/course/respuestas/cap19/problemas/problema_19_68.py"
        ```

    === "Octave"

        ```matlab title="problema_19_68.m"
        --8<-- "src/course/respuestas/cap19/problemas/problema_19_68.m"
        ```

</div>

<div class="problema" id="p19-69" markdown>

[![Figura 19.116 del libro](img/cap19/fig-19-116.png){ align=right width="160" loading="lazy" }](img/cap19/fig-19-116.png)

**19.69** — y11(s) = $\frac{s + 1}{s + 2}$ S; y12(s) = $\frac{-1.5s - 1}{s + 2}$ S; y21(s) = $\frac{-1.5s - 1}{s + 2}$ S; y22(s) = $\frac{2.5s^{2} + 2s + 2}{s^{2} + 2s}$ S

Suma de los y de las dos redes (paralelo), cada una con impedancias en s; el transformador refleja el capacitor al primario con n² = 4.

??? example "Código del problema 19.69"

    === "Python"

        ```python title="problema_19_69.py"
        --8<-- "src/course/respuestas/cap19/problemas/problema_19_69.py"
        ```

    === "Octave"

        ```matlab title="problema_19_69.m"
        --8<-- "src/course/respuestas/cap19/problemas/problema_19_69.m"
        ```

</div>

<div class="problema" id="p19-70" markdown>

[![Figura 19.117 del libro](img/cap19/fig-19-117.png){ align=right width="160" loading="lazy" }](img/cap19/fig-19-117.png)

**19.70** — g11 = 0.06 S; g12 = −1.3; g21 = 0.7; g22 = 23.5 Ω

Conexión paralelo-serie: suma de los parámetros g de las dos redes (g desde z con la tabla 19.1). *Nota: Se supone que las dos redes cumplen la condición de puerto en la conexión (cajas de dos puertos).*

??? example "Código del problema 19.70"

    === "Python"

        ```python title="problema_19_70.py"
        --8<-- "src/course/respuestas/cap19/problemas/problema_19_70.py"
        ```

    === "Octave"

        ```matlab title="problema_19_70.m"
        --8<-- "src/course/respuestas/cap19/problemas/problema_19_70.m"
        ```

</div>

<div class="problema" id="p19-71" markdown>

[![Figura 19.118 del libro](img/cap19/fig-19-118.png){ align=right width="160" loading="lazy" }](img/cap19/fig-19-118.png)

**19.71** — z11 = 6 Ω; z12 = 10 Ω; z21 = 10 Ω; z22 = 44 Ω

Suma de los g (entradas en paralelo, salidas en serie) y conversión a z; el análisis nodal del circuito completo da el mismo resultado, porque el transformador aísla el secundario.

??? example "Código del problema 19.71"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap19/problemas/problema_19_71.cir"
        ```

    === "Python"

        ```python title="problema_19_71.py"
        --8<-- "src/course/respuestas/cap19/problemas/problema_19_71.py"
        ```

    === "Octave"

        ```matlab title="problema_19_71.m"
        --8<-- "src/course/respuestas/cap19/problemas/problema_19_71.m"
        ```

</div>

<div class="problema" id="p19-72" markdown>

[![Figura 19.119 del libro](img/cap19/fig-19-119.png){ align=right width="160" loading="lazy" }](img/cap19/fig-19-119.png)

**19.72** — z11 = 57.67 Ω; z12 = 3.333 Ω; z21 = 3.333 Ω; z22 = 0.6667 Ω

Conexión serie-paralelo: suma de los h y conversión a z con la tabla 19.1. *Nota: Se supone que las dos redes cumplen la condición de puerto en la conexión.*

??? example "Código del problema 19.72"

    === "Python"

        ```python title="problema_19_72.py"
        --8<-- "src/course/respuestas/cap19/problemas/problema_19_72.py"
        ```

    === "Octave"

        ```matlab title="problema_19_72.m"
        --8<-- "src/course/respuestas/cap19/problemas/problema_19_72.m"
        ```

</div>

<div class="problema" id="p19-73" markdown>

[![Figura 19.70 del libro](img/cap19/fig-19-70.png){ align=right width="160" loading="lazy" }](img/cap19/fig-19-70.png)

**19.73** — z11 = 14.63 Ω; z12 = 3.143 Ω; z21 = 5.432 Ω; z22 = 19.63 Ω

T de una etapa desde z (A = z11/z21, …), elevada al cubo, y vuelta a z.

??? example "Código del problema 19.73"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap19/problemas/problema_19_73.cir"
        ```

    === "Python"

        ```python title="problema_19_73.py"
        --8<-- "src/course/respuestas/cap19/problemas/problema_19_73.py"
        ```

    === "Octave"

        ```matlab title="problema_19_73.m"
        --8<-- "src/course/respuestas/cap19/problemas/problema_19_73.m"
        ```

</div>

<div class="problema" id="p19-74" markdown>

[![Figura 19.120 del libro](img/cap19/fig-19-120.png){ align=right width="160" loading="lazy" }](img/cap19/fig-19-120.png)

**19.74** — A(s) = $s^{4} + s^{3} + 3s^{2} + 2s + 1$; B(s) = $s^{3} + 2s$ Ω; C(s) = $s^{4} + 2s^{3} + 4s^{2} + 4s + 2$ S; D(s) = $s^{3} + s^{2} + 2s + 1$

Producto de las matrices de transmisión de los bloques serie y derivación; AD − BC = 1.

??? example "Código del problema 19.74"

    === "Python"

        ```python title="problema_19_74.py"
        --8<-- "src/course/respuestas/cap19/problemas/problema_19_74.py"
        ```

    === "Octave"

        ```matlab title="problema_19_74.m"
        --8<-- "src/course/respuestas/cap19/problemas/problema_19_74.m"
        ```

</div>

<div class="problema" id="p19-75" markdown>

[![Figura 19.121 del libro](img/cap19/fig-19-121.png){ align=right width="160" loading="lazy" }](img/cap19/fig-19-121.png)

**19.75** — a) y11 = 0.3015 S; a) y12 = −0.1765 S; a) y21 = 0.05882 S; a) y22 = 10.94 S; b) Vo/Vi = −0.005141

Cascada: producto de las matrices de transmisión; ganancia de la red cargada con 2 Ω.

??? example "Código del problema 19.75"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap19/problemas/problema_19_75.cir"
        ```

    === "Python"

        ```python title="problema_19_75.py"
        --8<-- "src/course/respuestas/cap19/problemas/problema_19_75.py"
        ```

    === "Octave"

        ```matlab title="problema_19_75.m"
        --8<-- "src/course/respuestas/cap19/problemas/problema_19_75.m"
        ```

</div>

## Sección 19.8

<div class="problema" id="p19-76" markdown>

[![Figura 19.122 del libro](img/cap19/fig-19-122.png){ align=right width="160" loading="lazy" }](img/cap19/fig-19-122.png)

**19.76** — z11 = 2.926 Ω; z12 = 1.08 Ω; z21 = 1.08 Ω; z22 = 2.926 Ω

Análisis nodal con un puerto abierto y 1 A en el otro (en ngspice, .op con fuentes de 1 A).

??? example "Código del problema 19.76"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap19/problemas/problema_19_76.cir"
        ```

    === "Python"

        ```python title="problema_19_76.py"
        --8<-- "src/course/respuestas/cap19/problemas/problema_19_76.py"
        ```

    === "Octave"

        ```matlab title="problema_19_76.m"
        --8<-- "src/course/respuestas/cap19/problemas/problema_19_76.m"
        ```

</div>

<div class="problema" id="p19-77" markdown>

[![Figura 19.123 del libro](img/cap19/fig-19-123.png){ align=right width="160" loading="lazy" }](img/cap19/fig-19-123.png)

**19.77** — h11 = 0.9487∠18.43° Ω; h12 = 0.3162∠18.43°; h21 = 0.3162∠−161.57°; h22 = 0.9487∠18.43° S

Análisis nodal a ω = 1 rad/s con la salida en corto y la entrada abierta (en ngspice, .ac).

??? example "Código del problema 19.77"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap19/problemas/problema_19_77.cir"
        ```

    === "Python"

        ```python title="problema_19_77.py"
        --8<-- "src/course/respuestas/cap19/problemas/problema_19_77.py"
        ```

    === "Octave"

        ```matlab title="problema_19_77.m"
        --8<-- "src/course/respuestas/cap19/problemas/problema_19_77.m"
        ```

</div>

<div class="problema" id="p19-78" markdown>

[![Figura 19.124 del libro](img/cap19/fig-19-124.png){ align=right width="160" loading="lazy" }](img/cap19/fig-19-124.png)

**19.78** — h11 = 3.771∠45.00° Ω; h12 = 1.202∠−33.69°; h21 = 1.202∠146.31°; h22 = 0.3727∠26.57° S

Análisis nodal a ω = 4 rad/s con la salida en corto y la entrada abierta.

??? example "Código del problema 19.78"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap19/problemas/problema_19_78.cir"
        ```

    === "Python"

        ```python title="problema_19_78.py"
        --8<-- "src/course/respuestas/cap19/problemas/problema_19_78.py"
        ```

    === "Octave"

        ```matlab title="problema_19_78.m"
        --8<-- "src/course/respuestas/cap19/problemas/problema_19_78.m"
        ```

</div>

<div class="problema" id="p19-79" markdown>

[![Figura 19.125 del libro](img/cap19/fig-19-125.png){ align=right width="160" loading="lazy" }](img/cap19/fig-19-125.png)

**19.79** — z11 = 4.669∠43.26° Ω; z12 = 2.53∠71.57° Ω; z21 = 2.53∠71.57° Ω; z22 = 1.789∠26.57° Ω

Análisis nodal a ω = 2 rad/s (j4 Ω y −j2 Ω) con un puerto abierto.

??? example "Código del problema 19.79"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap19/problemas/problema_19_79.cir"
        ```

    === "Python"

        ```python title="problema_19_79.py"
        --8<-- "src/course/respuestas/cap19/problemas/problema_19_79.py"
        ```

    === "Octave"

        ```matlab title="problema_19_79.m"
        --8<-- "src/course/respuestas/cap19/problemas/problema_19_79.m"
        ```

</div>

<div class="problema" id="p19-80" markdown>

[![Figura 19.71 del libro](img/cap19/fig-19-71.png){ align=right width="160" loading="lazy" }](img/cap19/fig-19-71.png)

**19.80** — z11 = 29.88 Ω; z12 = 3.704 Ω; z21 = −70.37 Ω; z22 = 11.11 Ω

Como en 19.7; ngspice (.op con 1 A en un puerto y el otro abierto) da los mismos valores.

??? example "Código del problema 19.80"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap19/problemas/problema_19_80.cir"
        ```

    === "Python"

        ```python title="problema_19_80.py"
        --8<-- "src/course/respuestas/cap19/problemas/problema_19_80.py"
        ```

    === "Octave"

        ```matlab title="problema_19_80.m"
        --8<-- "src/course/respuestas/cap19/problemas/problema_19_80.m"
        ```

</div>

<div class="problema" id="p19-81" markdown>

[![Figura 19.85 del libro](img/cap19/fig-19-85.png){ align=right width="160" loading="lazy" }](img/cap19/fig-19-85.png)

**19.81** — y11 = 1.5 S; y12 = 0.5 S; y21 = −3.5 S; y22 = −1.5 S

Como en 19.26; ngspice (.op con 1 V en un puerto y el otro en corto) da los mismos valores.

??? example "Código del problema 19.81"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap19/problemas/problema_19_81.cir"
        ```

    === "Python"

        ```python title="problema_19_81.py"
        --8<-- "src/course/respuestas/cap19/problemas/problema_19_81.py"
        ```

    === "Octave"

        ```matlab title="problema_19_81.m"
        --8<-- "src/course/respuestas/cap19/problemas/problema_19_81.m"
        ```

</div>

<div class="problema" id="p19-82" markdown>

**19.82** — h11 = 3.8 Ω; h12 = 0.4; h21 = −3.6; h22 = 0.2 S

Como en 19.31; ngspice da los mismos valores.

??? example "Código del problema 19.82"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap19/problemas/problema_19_82.cir"
        ```

    === "Python"

        ```python title="problema_19_82.py"
        --8<-- "src/course/respuestas/cap19/problemas/problema_19_82.py"
        ```

    === "Octave"

        ```matlab title="problema_19_82.m"
        --8<-- "src/course/respuestas/cap19/problemas/problema_19_82.m"
        ```

</div>

<div class="problema" id="p19-83" markdown>

[![Figura 19.102 del libro](img/cap19/fig-19-102.png){ align=right width="160" loading="lazy" }](img/cap19/fig-19-102.png)

**19.83** — A, B, C, D = no existen; z11 = 1 Ω; z12 = 0 Ω; z21 = 0 Ω; z22 = 2.4 Ω

Como en 19.47: con la salida abierta y 1 V en la entrada, ngspice da V2 = 0, y A = V1/V2 no existe. *Nota: La fuente 5·Vx en paralelo con el resistor de Vx anula Vx; el simulador muestra lo mismo que el análisis a mano.*

??? example "Código del problema 19.83"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap19/problemas/problema_19_83.cir"
        ```

    === "Python"

        ```python title="problema_19_83.py"
        --8<-- "src/course/respuestas/cap19/problemas/problema_19_83.py"
        ```

    === "Octave"

        ```matlab title="problema_19_83.m"
        --8<-- "src/course/respuestas/cap19/problemas/problema_19_83.m"
        ```

</div>

<div class="problema" id="p19-84" markdown>

[![Figura 19.126 del libro](img/cap19/fig-19-126.png){ align=right width="160" loading="lazy" }](img/cap19/fig-19-126.png)

**19.84** — A = 1.4; B = 0.8 Ω; C = 1.4 S; D = 1.8

Análisis nodal con la salida abierta y en corto (ngspice: .op con una fuente G); red no recíproca (AD − BC = 1 no se cumple).

??? example "Código del problema 19.84"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap19/problemas/problema_19_84.cir"
        ```

    === "Python"

        ```python title="problema_19_84.py"
        --8<-- "src/course/respuestas/cap19/problemas/problema_19_84.py"
        ```

    === "Octave"

        ```matlab title="problema_19_84.m"
        --8<-- "src/course/respuestas/cap19/problemas/problema_19_84.m"
        ```

</div>

<div class="problema" id="p19-85" markdown>

[![Figura 19.127 del libro](img/cap19/fig-19-127.png){ align=right width="160" loading="lazy" }](img/cap19/fig-19-127.png)

**19.85** — A = 1.414∠45.00°; B = 0.7071∠45.00° Ω; C = 1.414∠45.00° S; D = 1

Análisis nodal a ω = 1 rad/s con la salida abierta y en corto; AD − BC = 1.

??? example "Código del problema 19.85"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap19/problemas/problema_19_85.cir"
        ```

    === "Python"

        ```python title="problema_19_85.py"
        --8<-- "src/course/respuestas/cap19/problemas/problema_19_85.py"
        ```

    === "Octave"

        ```matlab title="problema_19_85.m"
        --8<-- "src/course/respuestas/cap19/problemas/problema_19_85.m"
        ```

</div>

<div class="problema" id="p19-86" markdown>

[![Figura 19.128 del libro](img/cap19/fig-19-128.png){ align=right width="160" loading="lazy" }](img/cap19/fig-19-128.png)

**19.86** — g11 = 0.1667 S; g12 = −0.1667; g21 = 5.167; g22 = 0.8333 Ω

Análisis nodal con la salida abierta (g11, g21) y la entrada en corto (g12, g22). *Nota: La fuente independiente de 2 A no forma parte de los parámetros (se anula, queda abierta); en la red real agrega términos constantes a las ecuaciones de los puertos.*

??? example "Código del problema 19.86"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap19/problemas/problema_19_86.cir"
        ```

    === "Python"

        ```python title="problema_19_86.py"
        --8<-- "src/course/respuestas/cap19/problemas/problema_19_86.py"
        ```

    === "Octave"

        ```matlab title="problema_19_86.m"
        --8<-- "src/course/respuestas/cap19/problemas/problema_19_86.m"
        ```

</div>

<div class="problema" id="p19-87" markdown>

[![Figura 19.129 del libro](img/cap19/fig-19-129.png){ align=right width="160" loading="lazy" }](img/cap19/fig-19-129.png)

**19.87** — a = 1.432∠65.22°; b = 3.041∠43.67° Ω; c = 0.922∠102.53° S; d = 1.432∠65.22°

Puerto 1 abierto (a, c) y en corto (b, d) con 1 V en el puerto 2; red simétrica y recíproca.

??? example "Código del problema 19.87"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap19/problemas/problema_19_87.cir"
        ```

    === "Python"

        ```python title="problema_19_87.py"
        --8<-- "src/course/respuestas/cap19/problemas/problema_19_87.py"
        ```

    === "Octave"

        ```matlab title="problema_19_87.m"
        --8<-- "src/course/respuestas/cap19/problemas/problema_19_87.m"
        ```

</div>

## Sección 19.9

<div class="problema" id="p19-88" markdown>

**19.88** — Zent = $\frac{\mathbf{y}_{22} + Y_L}{\Delta_y + \mathbf{y}_{11}Y_L}$; Zsal = $\frac{\mathbf{y}_{11} + Y_s}{\Delta_y + \mathbf{y}_{22}Y_s}$; Ai = I2/I1 = $\frac{\mathbf{y}_{21}Y_L}{\Delta_y + \mathbf{y}_{11}Y_L}$; Av = V2/V1 = $-\frac{\mathbf{y}_{21}}{\mathbf{y}_{22} + Y_L}$

Ecuaciones y con la carga (I2 = −V2/RL) y, para Zsal, con la fuente anulada (I1 = −V1/Rs). *Nota: YL = 1/RL, Ys = 1/Rs y Δy = y11·y22 − y12·y21; en emisor común y11 = yie, y12 = yre, y21 = yfe y y22 = yoe.*

??? example "Código del problema 19.88"

    === "Python"

        ```python title="problema_19_88.py"
        --8<-- "src/course/respuestas/cap19/problemas/problema_19_88.py"
        ```

    === "Octave"

        ```matlab title="problema_19_88.m"
        --8<-- "src/course/respuestas/cap19/problemas/problema_19_88.m"
        ```

</div>

<div class="problema" id="p19-89" markdown>

**19.89** — Av = −1442; ganancia = 63.18 dB

Av = V2/V1 de la red h cargada con RL; en decibeles, 20·log10|Av|. *Nota: El signo menos de Av indica la inversión de fase del emisor común; los decibeles usan el módulo.*

??? example "Código del problema 19.89"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap19/problemas/problema_19_89.cir"
        ```

    === "Python"

        ```python title="problema_19_89.py"
        --8<-- "src/course/respuestas/cap19/problemas/problema_19_89.py"
        ```

    === "Octave"

        ```matlab title="problema_19_89.m"
        --8<-- "src/course/respuestas/cap19/problemas/problema_19_89.m"
        ```

</div>

<div class="problema" id="p19-90" markdown>

**19.90** — a) RL = $2.5\times 10^{5}$ Ω; b) Av = −3333; b) Ai = 20; b) Zsal = $6.5\times 10^{4}$ Ω; c) Vcarga = −9.524 V

Fórmulas de la red h cargada (sección 19.9); RL se despeja de la de Zent, que es lineal en RL. *Nota: Av = V2/V1 y Ai = I2/I1 con I2 la corriente que entra al colector, como en el libro.*

??? example "Código del problema 19.90"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap19/problemas/problema_19_90.cir"
        ```

    === "Python"

        ```python title="problema_19_90.py"
        --8<-- "src/course/respuestas/cap19/problemas/problema_19_90.py"
        ```

    === "Octave"

        ```matlab title="problema_19_90.m"
        --8<-- "src/course/respuestas/cap19/problemas/problema_19_90.m"
        ```

</div>

<div class="problema" id="p19-91" markdown>

[![Figura 19.130 del libro](img/cap19/fig-19-130.png){ align=right width="160" loading="lazy" }](img/cap19/fig-19-130.png)

**19.91** — a) Av = Vo/Vs = −57.75; b) Ai = Io/Ii = −76.34; c) Zent = 1173 Ω; d) Zsal = $6.154\times 10^{4}$ Ω

Ecuaciones h con V1 = Vs − 2000·I1 y V2 = −2400·I2; Zsal con Vs anulada. *Nota: En la figura Io baja por la carga, es decir, sale del colector: Io = −I2 y Ai es negativa. Con la convención del libro (I2 entrando al colector) sería +76.34.*

??? example "Código del problema 19.91"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap19/problemas/problema_19_91.cir"
        ```

    === "Python"

        ```python title="problema_19_91.py"
        --8<-- "src/course/respuestas/cap19/problemas/problema_19_91.py"
        ```

    === "Octave"

        ```matlab title="problema_19_91.m"
        --8<-- "src/course/respuestas/cap19/problemas/problema_19_91.m"
        ```

</div>

<div class="problema" id="p19-92" markdown>

[![Figura 19.131 del libro](img/cap19/fig-19-131.png){ align=right width="160" loading="lazy" }](img/cap19/fig-19-131.png)

**19.92** — Av = Vc/Vb = −13.92; Ai = Ic/Ib = 88.71; Zent = $2.549\times 10^{4}$ Ω; Zsal = $1.924\times 10^{5}$ Ω; Vo/Vs = −13.29

Modelo h del transistor con el resistor de emisor; red de dos puertos base-tierra y colector-tierra resuelta por análisis nodal, cargada con la fuente y la carga. *Nota: Como en la sección 19.9, Av = V2/V1 (colector/base), Ai = I2/I1 (corriente que entra al colector sobre la de base) y Zsal es la de Thevenin vista desde la carga con Vs anulada; Vo/Vs es la ganancia desde la fuente.*

??? example "Código del problema 19.92"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap19/problemas/problema_19_92.cir"
        ```

    === "Python"

        ```python title="problema_19_92.py"
        --8<-- "src/course/respuestas/cap19/problemas/problema_19_92.py"
        ```

    === "Octave"

        ```matlab title="problema_19_92.m"
        --8<-- "src/course/respuestas/cap19/problemas/problema_19_92.m"
        ```

</div>

<div class="problema" id="p19-93" markdown>

[![Figura 19.132 del libro](img/cap19/fig-19-132.png){ align=right width="160" loading="lazy" }](img/cap19/fig-19-132.png)

**19.93** — Av = Vc/Vb = −17.74; Ai = Ic/Ib = 144.2; Zent = $3.09\times 10^{4}$ Ω; Zsal = $-6.036\times 10^{6}$ Ω; Vo/Vs = −17.18

Modelo h del transistor con el resistor de emisor; red de dos puertos base-tierra y colector-tierra resuelta por análisis nodal, cargada con la fuente y la carga. *Nota: Como en la sección 19.9, Av = V2/V1 (colector/base), Ai = I2/I1 (corriente que entra al colector sobre la de base) y Zsal es la de Thevenin vista desde la carga con Vs anulada; Vo/Vs es la ganancia desde la fuente. Zsal resulta negativa con estos datos: la realimentación interna hre·hfe = 0.0375 supera a (Rs + hie)·hoe = 0.03 (sin RE la fórmula del libro ya daría 3000/(0.03 − 0.0375) < 0), y el resistor de emisor no alcanza a compensarla. Es el resultado del modelo con los valores impresos.*

??? example "Código del problema 19.93"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap19/problemas/problema_19_93.cir"
        ```

    === "Python"

        ```python title="problema_19_93.py"
        --8<-- "src/course/respuestas/cap19/problemas/problema_19_93.py"
        ```

    === "Octave"

        ```matlab title="problema_19_93.m"
        --8<-- "src/course/respuestas/cap19/problemas/problema_19_93.m"
        ```

</div>

<div class="problema" id="p19-94" markdown>

**19.94** — Av = $1.992\times 10^{5}$; Zent = 200 Ω

Cascada de las dos etapas (producto de matrices de transmisión) cargada con 4 kΩ.

??? example "Código del problema 19.94"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap19/problemas/problema_19_94.cir"
        ```

    === "Python"

        ```python title="problema_19_94.py"
        --8<-- "src/course/respuestas/cap19/problemas/problema_19_94.py"
        ```

    === "Octave"

        ```matlab title="problema_19_94.m"
        --8<-- "src/course/respuestas/cap19/problemas/problema_19_94.m"
        ```

</div>

<div class="problema" id="p19-95" markdown>

**19.95** — L junto al puerto 2 = 1 H; C en derivación = 0.2 F; L en serie = 1.471 H; C en serie junto al puerto 1 = 0.425 F

Fracción continua de 1/y22 (forma de Cauer): cada cociente k·s es un elemento serie o derivación. *Nota: Orden desde el puerto 2: 1 H en serie, 0.2 F en derivación, 1.471 H en serie y 0.425 F en serie hasta el puerto 1. Sólo se pide y22, así que hay otras escaleras válidas.*

??? example "Código del problema 19.95"

    === "Python"

        ```python title="problema_19_95.py"
        --8<-- "src/course/respuestas/cap19/problemas/problema_19_95.py"
        ```

    === "Octave"

        ```matlab title="problema_19_95.m"
        --8<-- "src/course/respuestas/cap19/problemas/problema_19_95.m"
        ```

</div>

<div class="problema" id="p19-96" markdown>

**19.96** — L1 (serie, junto a la fuente) = 1.531 H; C2 (derivación) = 1.577 F; L3 (serie) = 1.082 H; C4 (derivación, junto a la carga) = 0.3827 F

Síntesis de la sección 19.9: y22 = parte par/parte impar del denominador y fracción continua. *Nota: El enunciado imprime «2.613s²» en el segundo término; debe ser 2.613s³, porque el polinomio de Butterworth de cuarto orden tiene los coeficientes 1, 2.613, 3.414, 2.613 y 1. Se supone fuente ideal y carga de 1 Ω, como en el ejemplo del libro.*

??? example "Código del problema 19.96"

    === "Python"

        ```python title="problema_19_96.py"
        --8<-- "src/course/respuestas/cap19/problemas/problema_19_96.py"
        ```

    === "Octave"

        ```matlab title="problema_19_96.m"
        --8<-- "src/course/respuestas/cap19/problemas/problema_19_96.m"
        ```

</div>

<div class="problema" id="p19-97" markdown>

[![Figura 19.133 del libro](img/cap19/fig-19-133.png){ align=right width="160" loading="lazy" }](img/cap19/fig-19-133.png)

**19.97** — C1 = 0.25 F; L2 = 0.3333 H; C3 = 0.5 F

Se iguala la H de la escalera (transmisión en cascada, carga de 1 Ω) con la pedida, coeficiente a coeficiente. *Nota: El enunciado imprime el denominador como s³ + 6s + 12s + 24; se toma s³ + 6s² + 12s + 24. Tal como está impreso (sin término en s²) no se puede realizar con esta escalera, porque el coeficiente de s² es 1/C1 + 1/C3, siempre positivo.*

??? example "Código del problema 19.97"

    === "Python"

        ```python title="problema_19_97.py"
        --8<-- "src/course/respuestas/cap19/problemas/problema_19_97.py"
        ```

    === "Octave"

        ```matlab title="problema_19_97.m"
        --8<-- "src/course/respuestas/cap19/problemas/problema_19_97.m"
        ```

</div>

<div class="problema" id="p19-98" markdown>

[![Figura 19.134 del libro](img/cap19/fig-19-134.png){ align=right width="160" loading="lazy" }](img/cap19/fig-19-134.png)

**19.98** — Vo/Vs = $3.446\times 10^{4}$; Vs = 0.0004643 V

Cascada de los dos bloques (producto de matrices de transmisión) con la fuente de 1 Ω y la carga. *Nota: El signo de Vs resulta de las dos inversiones de fase: la ganancia de cada etapa es negativa y la de las dos juntas, positiva.*

??? example "Código del problema 19.98"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap19/problemas/problema_19_98.cir"
        ```

    === "Python"

        ```python title="problema_19_98.py"
        --8<-- "src/course/respuestas/cap19/problemas/problema_19_98.py"
        ```

    === "Octave"

        ```matlab title="problema_19_98.m"
        --8<-- "src/course/respuestas/cap19/problemas/problema_19_98.m"
        ```

</div>

## Mayor extensión

<div class="problema" id="p19-99" markdown>

[![Figura 19.135 del libro](img/cap19/fig-19-135.png){ align=right width="160" loading="lazy" }](img/cap19/fig-19-135.png)

**19.99** — Δ → Y (9.68) = $\mathbf{Z}_1 = \frac{\mathbf{Z}_b\mathbf{Z}_c}{\Sigma},\ \mathbf{Z}_2 = \frac{\mathbf{Z}_a\mathbf{Z}_b}{\Sigma},\ \mathbf{Z}_3 = \frac{\mathbf{Z}_c\mathbf{Z}_a}{\Sigma},\ \Sigma = \mathbf{Z}_a + \mathbf{Z}_b + \mathbf{Z}_c$; Y → Δ (9.67) = $\mathbf{Z}_a = \frac{N}{\mathbf{Z}_1},\ \mathbf{Z}_b = \frac{N}{\mathbf{Z}_3},\ \mathbf{Z}_c = \frac{N}{\mathbf{Z}_2},\ N = \mathbf{Z}_1\mathbf{Z}_2 + \mathbf{Z}_2\mathbf{Z}_3 + \mathbf{Z}_3\mathbf{Z}_1$

Se igualan los parámetros z de las dos redes (la T da z directamente; la π, con divisores) y se despejan las impedancias de una en función de las de la otra. *Nota: Son las ecuaciones (9.67) y (9.68): cada rama de la π es N dividido por la rama de la T que no la toca, y cada rama de la T es el producto de las dos ramas de la π que llegan a su nodo sobre Σ. Con las letras de la figura 19.135, Zb (entre a y c) queda frente a Z3 y Zc (del lado a-b) frente a Z2, por eso Z2 y Z3 aparecen intercambiados respecto de la numeración del capítulo 9, en la que Za, Zb y Zc quedan frente a Z1, Z2 y Z3.*

??? example "Código del problema 19.99"

    === "Python"

        ```python title="problema_19_99.py"
        --8<-- "src/course/respuestas/cap19/problemas/problema_19_99.py"
        ```

    === "Octave"

        ```matlab title="problema_19_99.m"
        --8<-- "src/course/respuestas/cap19/problemas/problema_19_99.m"
        ```

</div>
