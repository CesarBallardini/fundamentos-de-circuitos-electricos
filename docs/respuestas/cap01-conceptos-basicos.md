# Respuestas del capítulo 1: Conceptos básicos

Respuestas de todos los problemas de fin de capítulo, calculadas con las soluciones de
`src/course/respuestas/cap01/soluciones_cap01.py` y verificadas por sus pruebas.
No provienen del apéndice de respuestas del libro.
Las magnitudes van en unidades del SI.
La caja «Código del problema» de cada problema trae su planteo en ngspice (si tiene un circuito), Python
y Octave: tres programas sueltos, que se pueden copiar y correr por separado, y que las pruebas comparan
con estas respuestas.
Los problemas desarrollados tienen además la caja «Desarrollo del problema», con el planteo, las
ecuaciones, la solución y su verificación.

## Sección 1.3

<div class="problema" id="p1-1" markdown>

**1.1** — a) q = −0.1039 C; b) q = −0.1987 C; c) q = −3.941 C; d) q = −26.08 C

q = −n·e, con e = 1.602×10⁻¹⁹ C. *Nota: El signo negativo es el de la carga del electrón; en módulo son las mismas cifras.*

??? note "Desarrollo del problema 1.1"

    --8<-- "src/course/respuestas/cap01/desarrollo/problema_1_1.md"

??? example "Código del problema 1.1"

    === "Python"

        ```python title="problema_1_1.py"
        --8<-- "src/course/respuestas/cap01/problemas/problema_1_1.py"
        ```

    === "Octave"

        ```matlab title="problema_1_1.m"
        --8<-- "src/course/respuestas/cap01/problemas/problema_1_1.m"
        ```

</div>

<div class="problema" id="p1-2" markdown>

**1.2** — a) i = 3 mA; b) i = $16t+4$ A; c) i = $-3e^{-t}+10e^{-2t}$ nA; d) i = $1.2\pi\cos(120\pi t)$ nA; e) i = $-e^{-4t}\,(80\cos 50t+1000\sin 50t)$ μA

i = dq/dt, derivando cada expresión (regla del producto en e).

??? note "Desarrollo del problema 1.2"

    --8<-- "src/course/respuestas/cap01/desarrollo/problema_1_2.md"

??? example "Código del problema 1.2"

    === "Python"

        ```python title="problema_1_2.py"
        --8<-- "src/course/respuestas/cap01/problemas/problema_1_2.py"
        ```

    === "Octave"

        ```matlab title="problema_1_2.m"
        --8<-- "src/course/respuestas/cap01/problemas/problema_1_2.m"
        ```

</div>

<div class="problema" id="p1-3" markdown>

**1.3** — a) q = $3t+1$ C; b) q = $t^2+5t$ mC; c) q = $2\sin(10t+\pi/6)+1$ μC; d) q = $0.16-e^{-30t}\,(0.16\cos 40t+0.12\sin 40t)$ C

q(t) = q(0) + ∫₀ᵗ i dτ. *Nota: En a la condición inicial impresa como «a(0) = 1 C» se toma como q(0) = 1 C.*

??? note "Desarrollo del problema 1.3"

    --8<-- "src/course/respuestas/cap01/desarrollo/problema_1_3.md"

??? example "Código del problema 1.3"

    === "Python"

        ```python title="problema_1_3.py"
        --8<-- "src/course/respuestas/cap01/problemas/problema_1_3.py"
        ```

    === "Octave"

        ```matlab title="problema_1_3.m"
        --8<-- "src/course/respuestas/cap01/problemas/problema_1_3.m"
        ```

</div>

<div class="problema" id="p1-4" markdown>

**1.4** — q = 64 C

q = I·t con corriente constante.

??? note "Desarrollo del problema 1.4"

    --8<-- "src/course/respuestas/cap01/desarrollo/problema_1_4.md"

??? example "Código del problema 1.4"

    === "Python"

        ```python title="problema_1_4.py"
        --8<-- "src/course/respuestas/cap01/problemas/problema_1_4.py"
        ```

    === "Octave"

        ```matlab title="problema_1_4.m"
        --8<-- "src/course/respuestas/cap01/problemas/problema_1_4.m"
        ```

</div>

<div class="problema" id="p1-5" markdown>

**1.5** — q = 25 C

q = ∫₀¹⁰ (t/2) dt = t²/4 evaluada en 10 s.

??? note "Desarrollo del problema 1.5"

    --8<-- "src/course/respuestas/cap01/desarrollo/problema_1_5.md"

??? example "Código del problema 1.5"

    === "Python"

        ```python title="problema_1_5.py"
        --8<-- "src/course/respuestas/cap01/problemas/problema_1_5.py"
        ```

    === "Octave"

        ```matlab title="problema_1_5.m"
        --8<-- "src/course/respuestas/cap01/problemas/problema_1_5.m"
        ```

</div>

<div class="problema" id="p1-6" markdown>

[![Figura 1.23 del libro](img/cap01/fig-1-23.png){ align=right width="160" loading="lazy" }](img/cap01/fig-1-23.png)

**1.6** — a) i(1 ms) = 40 A; b) i(6 ms) = 0 A; c) i(10 ms) = −20 A

i = dq/dt: pendiente de cada tramo recto de q(t).

??? note "Desarrollo del problema 1.6"

    --8<-- "src/course/respuestas/cap01/desarrollo/problema_1_6.md"

??? example "Código del problema 1.6"

    === "Python"

        ```python title="problema_1_6.py"
        --8<-- "src/course/respuestas/cap01/problemas/problema_1_6.py"
        ```

    === "Octave"

        ```matlab title="problema_1_6.m"
        --8<-- "src/course/respuestas/cap01/problemas/problema_1_6.m"
        ```

</div>

<div class="problema" id="p1-7" markdown>

[![Figura 1.24 del libro](img/cap01/fig-1-24.png){ align=right width="160" loading="lazy" }](img/cap01/fig-1-24.png)

**1.7** — i(t) = 25 A en 0 < t < 2 s, -25 A en 2 < t < 6 s, 25 A en 6 < t < 8 s

i = dq/dt: pendiente de cada tramo recto de q(t). *Nota: El problema pide el gráfico; se da la corriente constante de cada tramo, que lo define.*

??? note "Desarrollo del problema 1.7"

    --8<-- "src/course/respuestas/cap01/desarrollo/problema_1_7.md"

??? example "Código del problema 1.7"

    === "Python"

        ```python title="problema_1_7.py"
        --8<-- "src/course/respuestas/cap01/problemas/problema_1_7.py"
        ```

    === "Octave"

        ```matlab title="problema_1_7.m"
        --8<-- "src/course/respuestas/cap01/problemas/problema_1_7.m"
        ```

</div>

<div class="problema" id="p1-8" markdown>

[![Figura 1.25 del libro](img/cap01/fig-1-25.png){ align=right width="160" loading="lazy" }](img/cap01/fig-1-25.png)

**1.8** — q = 15 μC

q = ∫ i dt, área bajo la curva i(t).

??? note "Desarrollo del problema 1.8"

    --8<-- "src/course/respuestas/cap01/desarrollo/problema_1_8.md"

??? example "Código del problema 1.8"

    === "Python"

        ```python title="problema_1_8.py"
        --8<-- "src/course/respuestas/cap01/problemas/problema_1_8.py"
        ```

    === "Octave"

        ```matlab title="problema_1_8.m"
        --8<-- "src/course/respuestas/cap01/problemas/problema_1_8.m"
        ```

</div>

<div class="problema" id="p1-9" markdown>

[![Figura 1.26 del libro](img/cap01/fig-1-26.png){ align=right width="160" loading="lazy" }](img/cap01/fig-1-26.png)

**1.9** — a) q(1 s) = 10 C; b) q(3 s) = 22.5 C; c) q(5 s) = 30 C

q = ∫₀ᵗ i dτ por áreas de trapecios bajo i(t).

??? note "Desarrollo del problema 1.9"

    --8<-- "src/course/respuestas/cap01/desarrollo/problema_1_9.md"

??? example "Código del problema 1.9"

    === "Python"

        ```python title="problema_1_9.py"
        --8<-- "src/course/respuestas/cap01/problemas/problema_1_9.py"
        ```

    === "Octave"

        ```matlab title="problema_1_9.m"
        --8<-- "src/course/respuestas/cap01/problemas/problema_1_9.m"
        ```

</div>

## Secciones 1.4 y 1.5

<div class="problema" id="p1-10" markdown>

**1.10** — q = 0.12 C

q = I·t con corriente constante.

??? note "Desarrollo del problema 1.10"

    --8<-- "src/course/respuestas/cap01/desarrollo/problema_1_10.md"

??? example "Código del problema 1.10"

    === "Python"

        ```python title="problema_1_10.py"
        --8<-- "src/course/respuestas/cap01/problemas/problema_1_10.py"
        ```

    === "Octave"

        ```matlab title="problema_1_10.m"
        --8<-- "src/course/respuestas/cap01/problemas/problema_1_10.m"
        ```

</div>

<div class="problema" id="p1-11" markdown>

**1.11** — q = 3672 C; W = 4406 J

q = I·t; W = V·q con tensión y corriente constantes.

??? note "Desarrollo del problema 1.11"

    --8<-- "src/course/respuestas/cap01/desarrollo/problema_1_11.md"

??? example "Código del problema 1.11"

    === "Python"

        ```python title="problema_1_11.py"
        --8<-- "src/course/respuestas/cap01/problemas/problema_1_11.py"
        ```

    === "Octave"

        ```matlab title="problema_1_11.m"
        --8<-- "src/course/respuestas/cap01/problemas/problema_1_11.m"
        ```

</div>

<div class="problema" id="p1-12" markdown>

**1.12** — q(t) = $1.5t^2$ C en 0–6 s, $54+18(t-6)$ C en 6–10 s, $126-12(t-10)$ C en 10–15 s, 66 C en 15–20 s; q(6 s) = 54 C; q(10 s) = 126 C; q(15 s) = 66 C

q(t) = ∫₀ᵗ i dτ por tramos: parábola, rectas y constante. *Nota: El problema pide el gráfico; se da q(t) por tramos y sus valores en los quiebres, que lo definen.*

??? note "Desarrollo del problema 1.12"

    --8<-- "src/course/respuestas/cap01/desarrollo/problema_1_12.md"

??? example "Código del problema 1.12"

    === "Python"

        ```python title="problema_1_12.py"
        --8<-- "src/course/respuestas/cap01/problemas/problema_1_12.py"
        ```

    === "Octave"

        ```matlab title="problema_1_12.m"
        --8<-- "src/course/respuestas/cap01/problemas/problema_1_12.m"
        ```

</div>

<div class="problema" id="p1-13" markdown>

**1.13** — a) p(0.3 s) = 0.5976 W; b) W = 45.23 mJ

i = dq/dt; p = v·i = 0.2π sen 8πt W; W = ∫₀^0.6 p dt en forma cerrada.

??? note "Desarrollo del problema 1.13"

    --8<-- "src/course/respuestas/cap01/desarrollo/problema_1_13.md"

??? example "Código del problema 1.13"

    === "Python"

        ```python title="problema_1_13.py"
        --8<-- "src/course/respuestas/cap01/problemas/problema_1_13.py"
        ```

    === "Octave"

        ```matlab title="problema_1_13.m"
        --8<-- "src/course/respuestas/cap01/problemas/problema_1_13.m"
        ```

</div>

<div class="problema" id="p1-14" markdown>

**1.14** — a) q = 2.131 C; b) p(1 s) = −8.187 W

q = ∫₀¹ i dt en forma cerrada; p = v·i. *Nota: Se toma q como la carga que pasó entre 0 y 1 s. La potencia absorbida es negativa: en ese instante el dispositivo entrega potencia.*

??? note "Desarrollo del problema 1.14"

    --8<-- "src/course/respuestas/cap01/desarrollo/problema_1_14.md"

??? example "Código del problema 1.14"

    === "Python"

        ```python title="problema_1_14.py"
        --8<-- "src/course/respuestas/cap01/problemas/problema_1_14.py"
        ```

    === "Octave"

        ```matlab title="problema_1_14.m"
        --8<-- "src/course/respuestas/cap01/problemas/problema_1_14.m"
        ```

</div>

<div class="problema" id="p1-15" markdown>

**1.15** — a) q = 1.473 C; b) p(t) = $-90e^{-4t}$ W; c) W = −22.5 J

v = 5 di/dt; p = v·i; q y W integrando exponenciales en forma cerrada. *Nota: La potencia y la energía absorbidas son negativas: el dispositivo entrega energía.*

??? note "Desarrollo del problema 1.15"

    --8<-- "src/course/respuestas/cap01/desarrollo/problema_1_15.md"

??? example "Código del problema 1.15"

    === "Python"

        ```python title="problema_1_15.py"
        --8<-- "src/course/respuestas/cap01/problemas/problema_1_15.py"
        ```

    === "Octave"

        ```matlab title="problema_1_15.m"
        --8<-- "src/course/respuestas/cap01/problemas/problema_1_15.m"
        ```

</div>

<div class="problema" id="p1-16" markdown>

[![Figura 1.27 del libro](img/cap01/fig-1-27.png){ align=right width="160" loading="lazy" }](img/cap01/fig-1-27.png)

**1.16** — a) p(t) = $150t$ mW en 0–2 s, $150t-600$ mW en 2–4 s, 0 después; W de 0 a 2 s = 300 mJ; W de 2 a 4 s = −300 mJ; b) W = 0 mJ

p = v·i por tramos; W = ∫₀⁴ p dt por tramos. *Nota: La potencia salta de 300 mW a −300 mW en 2 s; las dos áreas se cancelan, así que la energía neta absorbida en 0–4 s es nula.*

??? note "Desarrollo del problema 1.16"

    --8<-- "src/course/respuestas/cap01/desarrollo/problema_1_16.md"

??? example "Código del problema 1.16"

    === "Python"

        ```python title="problema_1_16.py"
        --8<-- "src/course/respuestas/cap01/problemas/problema_1_16.py"
        ```

    === "Octave"

        ```matlab title="problema_1_16.m"
        --8<-- "src/course/respuestas/cap01/problemas/problema_1_16.m"
        ```

</div>

## Sección 1.6

<div class="problema" id="p1-17" markdown>

[![Figura 1.28 del libro](img/cap01/fig-1-28.png){ align=right width="160" loading="lazy" }](img/cap01/fig-1-28.png)

**1.17** — p3 = 115 W

Conservación de la potencia: Σ p = 0. *Nota: Se toman los datos como potencias absorbidas (convención pasiva): p3 > 0, el elemento 3 la recibe.*

??? note "Desarrollo del problema 1.17"

    --8<-- "src/course/respuestas/cap01/desarrollo/problema_1_17.md"

??? example "Código del problema 1.17"

    === "Python"

        ```python title="problema_1_17.py"
        --8<-- "src/course/respuestas/cap01/problemas/problema_1_17.py"
        ```

    === "Octave"

        ```matlab title="problema_1_17.m"
        --8<-- "src/course/respuestas/cap01/problemas/problema_1_17.m"
        ```

</div>

<div class="problema" id="p1-18" markdown>

[![Figura 1.29 del libro](img/cap01/fig-1-29.png){ align=right width="160" loading="lazy" }](img/cap01/fig-1-29.png)

**1.18** — p1 = −300 W; p2 = 100 W; p3 = 280 W; p4 = −32 W; p5 = −48 W

Convención pasiva: p = v·i, negativa si la corriente entra por el terminal −.

??? note "Desarrollo del problema 1.18"

    --8<-- "src/course/respuestas/cap01/desarrollo/problema_1_18.md"

??? example "Código del problema 1.18"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap01/problemas/problema_1_18.cir"
        ```

    === "Python"

        ```python title="problema_1_18.py"
        --8<-- "src/course/respuestas/cap01/problemas/problema_1_18.py"
        ```

    === "Octave"

        ```matlab title="problema_1_18.m"
        --8<-- "src/course/respuestas/cap01/problemas/problema_1_18.m"
        ```

</div>

<div class="problema" id="p1-19" markdown>

[![Figura 1.30 del libro](img/cap01/fig-1-30.png){ align=right width="160" loading="lazy" }](img/cap01/fig-1-30.png)

**1.19** — I = 3 A

LCK en el nodo superior: 4 = 1 + I.

??? note "Desarrollo del problema 1.19"

    --8<-- "src/course/respuestas/cap01/desarrollo/problema_1_19.md"

??? example "Código del problema 1.19"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap01/problemas/problema_1_19.cir"
        ```

    === "Python"

        ```python title="problema_1_19.py"
        --8<-- "src/course/respuestas/cap01/problemas/problema_1_19.py"
        ```

    === "Octave"

        ```matlab title="problema_1_19.m"
        --8<-- "src/course/respuestas/cap01/problemas/problema_1_19.m"
        ```

</div>

<div class="problema" id="p1-20" markdown>

[![Figura 1.31 del libro](img/cap01/fig-1-31.png){ align=right width="160" loading="lazy" }](img/cap01/fig-1-31.png)

**1.20** — Vo = 18 V; V(C) = −10 V

LTK en la malla izquierda: 30 = 12 + Vo.

??? note "Desarrollo del problema 1.20"

    --8<-- "src/course/respuestas/cap01/desarrollo/problema_1_20.md"

??? example "Código del problema 1.20"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/respuestas/cap01/problemas/problema_1_20.cir"
        ```

    === "Python"

        ```python title="problema_1_20.py"
        --8<-- "src/course/respuestas/cap01/problemas/problema_1_20.py"
        ```

    === "Octave"

        ```matlab title="problema_1_20.m"
        --8<-- "src/course/respuestas/cap01/problemas/problema_1_20.m"
        ```

</div>

## Sección 1.7

<div class="problema" id="p1-21" markdown>

**1.21** — I = 0.5 A; q = $4.32\times 10^{4}$ C; electrones = $2.696\times 10^{23}$

I = P/V; q = I·t; n = q/e.

??? note "Desarrollo del problema 1.21"

    --8<-- "src/course/respuestas/cap01/desarrollo/problema_1_21.md"

??? example "Código del problema 1.21"

    === "Python"

        ```python title="problema_1_21.py"
        --8<-- "src/course/respuestas/cap01/problemas/problema_1_21.py"
        ```

    === "Octave"

        ```matlab title="problema_1_21.m"
        --8<-- "src/course/respuestas/cap01/problemas/problema_1_21.m"
        ```

</div>

<div class="problema" id="p1-22" markdown>

**1.22** — q = 60 C

q = I·t con corriente constante.

??? note "Desarrollo del problema 1.22"

    --8<-- "src/course/respuestas/cap01/desarrollo/problema_1_22.md"

??? example "Código del problema 1.22"

    === "Python"

        ```python title="problema_1_22.py"
        --8<-- "src/course/respuestas/cap01/problemas/problema_1_22.py"
        ```

    === "Octave"

        ```matlab title="problema_1_22.m"
        --8<-- "src/course/respuestas/cap01/problemas/problema_1_22.m"
        ```

</div>

<div class="problema" id="p1-23" markdown>

**1.23** — W = 13.5 kWh; costo = 1.35 dólares

W = P·t; costo = W·tarifa.

??? note "Desarrollo del problema 1.23"

    --8<-- "src/course/respuestas/cap01/desarrollo/problema_1_23.md"

??? example "Código del problema 1.23"

    === "Python"

        ```python title="problema_1_23.py"
        --8<-- "src/course/respuestas/cap01/problemas/problema_1_23.py"
        ```

    === "Octave"

        ```matlab title="problema_1_23.m"
        --8<-- "src/course/respuestas/cap01/problemas/problema_1_23.m"
        ```

</div>

<div class="problema" id="p1-24" markdown>

**1.24** — W = 0.96 kWh; costo = 8.16 centavos

W = P·t; costo = W·tarifa.

??? note "Desarrollo del problema 1.24"

    --8<-- "src/course/respuestas/cap01/desarrollo/problema_1_24.md"

??? example "Código del problema 1.24"

    === "Python"

        ```python title="problema_1_24.py"
        --8<-- "src/course/respuestas/cap01/problemas/problema_1_24.py"
        ```

    === "Octave"

        ```matlab title="problema_1_24.m"
        --8<-- "src/course/respuestas/cap01/problemas/problema_1_24.m"
        ```

</div>

<div class="problema" id="p1-25" markdown>

**1.25** — W = 2.4 kWh; costo = 21.6 centavos

W = P·t; costo = W·tarifa.

??? note "Desarrollo del problema 1.25"

    --8<-- "src/course/respuestas/cap01/desarrollo/problema_1_25.md"

??? example "Código del problema 1.25"

    === "Python"

        ```python title="problema_1_25.py"
        --8<-- "src/course/respuestas/cap01/problemas/problema_1_25.py"
        ```

    === "Octave"

        ```matlab title="problema_1_25.m"
        --8<-- "src/course/respuestas/cap01/problemas/problema_1_25.m"
        ```

</div>

<div class="problema" id="p1-26" markdown>

**1.26** — a) I = 0.08 A; b) P = 0.48 W; c) W = 0.0048 kWh

I = capacidad/tiempo; P = V·I; W = P·t. *Nota: El «ciclo de vida» de 10 h se toma como el tiempo en que se descarga por completo a corriente constante.*

??? note "Desarrollo del problema 1.26"

    --8<-- "src/course/respuestas/cap01/desarrollo/problema_1_26.md"

??? example "Código del problema 1.26"

    === "Python"

        ```python title="problema_1_26.py"
        --8<-- "src/course/respuestas/cap01/problemas/problema_1_26.py"
        ```

    === "Octave"

        ```matlab title="problema_1_26.m"
        --8<-- "src/course/respuestas/cap01/problemas/problema_1_26.m"
        ```

</div>

<div class="problema" id="p1-27" markdown>

**1.27** — a) q = $4.32\times 10^{4}$ C; b) W = 475.2 kJ; c) costo = 1.188 centavos

q = I·t; W = ∫ v·I dt con v lineal en t; costo = W·tarifa.

??? note "Desarrollo del problema 1.27"

    --8<-- "src/course/respuestas/cap01/desarrollo/problema_1_27.md"

??? example "Código del problema 1.27"

    === "Python"

        ```python title="problema_1_27.py"
        --8<-- "src/course/respuestas/cap01/problemas/problema_1_27.py"
        ```

    === "Octave"

        ```matlab title="problema_1_27.m"
        --8<-- "src/course/respuestas/cap01/problemas/problema_1_27.m"
        ```

</div>

<div class="problema" id="p1-28" markdown>

**1.28** — a) I = 0.25 A; W = 262.8 kWh; b) costo = 31.54 dólares

I = P/V; W = P·t; costo = W·tarifa. *Nota: Se toma un año de 365 días.*

??? note "Desarrollo del problema 1.28"

    --8<-- "src/course/respuestas/cap01/desarrollo/problema_1_28.md"

??? example "Código del problema 1.28"

    === "Python"

        ```python title="problema_1_28.py"
        --8<-- "src/course/respuestas/cap01/problemas/problema_1_28.py"
        ```

    === "Octave"

        ```matlab title="problema_1_28.m"
        --8<-- "src/course/respuestas/cap01/problemas/problema_1_28.m"
        ```

</div>

<div class="problema" id="p1-29" markdown>

**1.29** — W = 3.3 kWh; costo = 39.6 centavos

W = Σ P·t; costo = W·tarifa.

??? note "Desarrollo del problema 1.29"

    --8<-- "src/course/respuestas/cap01/desarrollo/problema_1_29.md"

??? example "Código del problema 1.29"

    === "Python"

        ```python title="problema_1_29.py"
        --8<-- "src/course/respuestas/cap01/problemas/problema_1_29.py"
        ```

    === "Octave"

        ```matlab title="problema_1_29.m"
        --8<-- "src/course/respuestas/cap01/problemas/problema_1_29.m"
        ```

</div>

<div class="problema" id="p1-30" markdown>

**1.30** — costo = 78.76 dólares

Cargo fijo más cada escalón por su tarifa.

??? note "Desarrollo del problema 1.30"

    --8<-- "src/course/respuestas/cap01/desarrollo/problema_1_30.md"

??? example "Código del problema 1.30"

    === "Python"

        ```python title="problema_1_30.py"
        --8<-- "src/course/respuestas/cap01/problemas/problema_1_30.py"
        ```

    === "Octave"

        ```matlab title="problema_1_30.m"
        --8<-- "src/course/respuestas/cap01/problemas/problema_1_30.m"
        ```

</div>

<div class="problema" id="p1-31" markdown>

**1.31** — W = 350.4 kWh; costo = 42.05 dólares

W = Σ P·t por día, por 365 días; costo = W·tarifa. *Nota: Se toma un año de 365 días.*

??? note "Desarrollo del problema 1.31"

    --8<-- "src/course/respuestas/cap01/desarrollo/problema_1_31.md"

??? example "Código del problema 1.31"

    === "Python"

        ```python title="problema_1_31.py"
        --8<-- "src/course/respuestas/cap01/problemas/problema_1_31.py"
        ```

    === "Octave"

        ```matlab title="problema_1_31.m"
        --8<-- "src/course/respuestas/cap01/problemas/problema_1_31.m"
        ```

</div>

## Mayor extensión

<div class="problema" id="p1-32" markdown>

**1.32** — t = $7.5\times 10^{5}$ s; t = 208.3 h; t = 8.681 días

t = q/I.

??? note "Desarrollo del problema 1.32"

    --8<-- "src/course/respuestas/cap01/desarrollo/problema_1_32.md"

??? example "Código del problema 1.32"

    === "Python"

        ```python title="problema_1_32.py"
        --8<-- "src/course/respuestas/cap01/problemas/problema_1_32.py"
        ```

    === "Octave"

        ```matlab title="problema_1_32.m"
        --8<-- "src/course/respuestas/cap01/problemas/problema_1_32.m"
        ```

</div>

<div class="problema" id="p1-33" markdown>

**1.33** — q = 6 C

q = I·t con corriente constante.

??? note "Desarrollo del problema 1.33"

    --8<-- "src/course/respuestas/cap01/desarrollo/problema_1_33.md"

??? example "Código del problema 1.33"

    === "Python"

        ```python title="problema_1_33.py"
        --8<-- "src/course/respuestas/cap01/problemas/problema_1_33.py"
        ```

    === "Octave"

        ```matlab title="problema_1_33.m"
        --8<-- "src/course/respuestas/cap01/problemas/problema_1_33.m"
        ```

</div>

<div class="problema" id="p1-34" markdown>

[![Figura 1.32 del libro](img/cap01/fig-1-32.png){ align=right width="160" loading="lazy" }](img/cap01/fig-1-32.png)

**1.34** — a) W = 10 kWh; b) P media = 416.7 W

W = Σ P·Δt sobre los escalones; P media = W/24 h. *Nota: Los escalones se leen del eje horario de la figura: 6–8 de la mañana y 6–10 de la noche. «Potencia promedio por hora» se toma como la potencia media del día.*

??? note "Desarrollo del problema 1.34"

    --8<-- "src/course/respuestas/cap01/desarrollo/problema_1_34.md"

??? example "Código del problema 1.34"

    === "Python"

        ```python title="problema_1_34.py"
        --8<-- "src/course/respuestas/cap01/problemas/problema_1_34.py"
        ```

    === "Octave"

        ```matlab title="problema_1_34.m"
        --8<-- "src/course/respuestas/cap01/problemas/problema_1_34.m"
        ```

</div>

<div class="problema" id="p1-35" markdown>

[![Figura 1.33 del libro](img/cap01/fig-1-33.png){ align=right width="160" loading="lazy" }](img/cap01/fig-1-33.png)

**1.35** — W = 2.333 MWh

W = Σ P·Δt con escalones de 5 min = 1/12 h. *Nota: Las marcas 8.05, 8.10, … del eje se leen como horas y minutos (8:05, 8:10, …).*

??? note "Desarrollo del problema 1.35"

    --8<-- "src/course/respuestas/cap01/desarrollo/problema_1_35.md"

??? example "Código del problema 1.35"

    === "Python"

        ```python title="problema_1_35.py"
        --8<-- "src/course/respuestas/cap01/problemas/problema_1_35.py"
        ```

    === "Octave"

        ```matlab title="problema_1_35.m"
        --8<-- "src/course/respuestas/cap01/problemas/problema_1_35.m"
        ```

</div>

<div class="problema" id="p1-36" markdown>

**1.36** — a) I = 4 A; b) t = 6667 días

I = capacidad/t; t = capacidad/I. *Nota: Se supone que toda la capacidad nominal se entrega a cualquier corriente.*

??? note "Desarrollo del problema 1.36"

    --8<-- "src/course/respuestas/cap01/desarrollo/problema_1_36.md"

??? example "Código del problema 1.36"

    === "Python"

        ```python title="problema_1_36.py"
        --8<-- "src/course/respuestas/cap01/problemas/problema_1_36.py"
        ```

    === "Octave"

        ```matlab title="problema_1_36.m"
        --8<-- "src/course/respuestas/cap01/problemas/problema_1_36.m"
        ```

</div>

<div class="problema" id="p1-37" markdown>

**1.37** — W = $1.728\times 10^{6}$ J

W = V·q con q = 40 Ah = 144 000 C.

??? note "Desarrollo del problema 1.37"

    --8<-- "src/course/respuestas/cap01/desarrollo/problema_1_37.md"

??? example "Código del problema 1.37"

    === "Python"

        ```python title="problema_1_37.py"
        --8<-- "src/course/respuestas/cap01/problemas/problema_1_37.py"
        ```

    === "Octave"

        ```matlab title="problema_1_37.m"
        --8<-- "src/course/respuestas/cap01/problemas/problema_1_37.m"
        ```

</div>

<div class="problema" id="p1-38" markdown>

**1.38** — W = 13.43 MJ; W = 3.73 kWh

W = P·t.

??? note "Desarrollo del problema 1.38"

    --8<-- "src/course/respuestas/cap01/desarrollo/problema_1_38.md"

??? example "Código del problema 1.38"

    === "Python"

        ```python title="problema_1_38.py"
        --8<-- "src/course/respuestas/cap01/problemas/problema_1_38.py"
        ```

    === "Octave"

        ```matlab title="problema_1_38.m"
        --8<-- "src/course/respuestas/cap01/problemas/problema_1_38.m"
        ```

</div>

<div class="problema" id="p1-39" markdown>

**1.39** — W = 2.4 kWh; costo = 24 centavos

W = P·t; costo = W·tarifa.

??? note "Desarrollo del problema 1.39"

    --8<-- "src/course/respuestas/cap01/desarrollo/problema_1_39.md"

??? example "Código del problema 1.39"

    === "Python"

        ```python title="problema_1_39.py"
        --8<-- "src/course/respuestas/cap01/problemas/problema_1_39.py"
        ```

    === "Octave"

        ```matlab title="problema_1_39.m"
        --8<-- "src/course/respuestas/cap01/problemas/problema_1_39.m"
        ```

</div>
