# Respuestas del capítulo 6: Capacitores e inductores

Respuestas de todos los problemas de fin de capítulo, calculadas con las soluciones de
`src/cap06/soluciones_cap06.py` y verificadas por sus pruebas.
No provienen del apéndice de respuestas del libro.
Las magnitudes van en unidades del SI.

## Sección 6.2

<div class="problema" id="p6-1" markdown>

**6.1** — i(t) = $10(1-3t)e^{-3t}$ A; p(t) = $20t(1-3t)e^{-6t}$ W

i = C dv/dt (regla del producto) y p = v·i.

</div>

<div class="problema" id="p6-2" markdown>

**6.2** — v(t) = $1000\cos 377t$ V; i(t) = $-7.54\sin 377t$ A

v = √(2w/C) y luego i = C dv/dt. *Nota: La energía no fija el signo de v: con v = −1000 cos 377t V la corriente cambia de signo.*

</div>

<div class="problema" id="p6-3" markdown>

**6.3** — i media = 0.48 A

i media = C·Δv/Δt.

</div>

<div class="problema" id="p6-4" markdown>

**6.4** — v(t) = $1.75-0.75\cos 4t$ V

v(t) = v(0) + (1/C)∫₀ᵗ i dτ.

</div>

<div class="problema" id="p6-5" markdown>

[![Figura 6.45 del libro](img/cap06/fig-6-45.png){ align=right width="160" loading="lazy" }](img/cap06/fig-6-45.png)

**6.5** — i(t) = 20 en 0 < t < 2 ms; −20 en 2 < t < 6 ms; 20 en 6 < t < 8 ms mA

i = C dv/dt con la pendiente de cada tramo.

</div>

<div class="problema" id="p6-6" markdown>

[![Figura 6.46 del libro](img/cap06/fig-6-46.png){ align=right width="160" loading="lazy" }](img/cap06/fig-6-46.png)

**6.6** — i(t) = 150 en 0 < t < 2 ms; 0 en 2 < t < 4 ms; −150 en 4 < t < 8 ms; 0 en 8 < t < 10 ms; 150 en 10 < t < 12 ms mA

i = C dv/dt con la pendiente de cada tramo.

</div>

<div class="problema" id="p6-7" markdown>

**6.7** — v(t) = $10+0.04t^2$ V

v(t) = v(0) + (1/C)∫₀ᵗ i dτ = 10 + 4×10⁻³ t²/(2·0.05).

</div>

<div class="problema" id="p6-8" markdown>

**6.8** — a) A = 61 V; a) B = −11 V; b) w(0) = 5 J; c) i(t) = $-24.4e^{-100t}+26.4e^{-600t}$ A

Continuidad de v en t = 0 e i(0) = C dv/dt(0); w = Cv²/2; i = C dv/dt.

</div>

<div class="problema" id="p6-9" markdown>

**6.9** — v(2 s) = 13.62 V; p(2 s) = 70.68 W

v = (1/C)∫₀ᵗ i dτ y p = v·i.

</div>

<div class="problema" id="p6-10" markdown>

[![Figura 6.47 del libro](img/cap06/fig-6-47.png){ align=right width="160" loading="lazy" }](img/cap06/fig-6-47.png)

**6.10** — i(t) = 32 en 0 < t < 1 µs; 0 en 1 < t < 3 µs; −32 en 3 < t < 4 µs kA

i = C dv/dt con la pendiente de cada tramo (16 V/µs). *Nota: Las corrientes de 32 kA salen de rampas de microsegundos sobre 2 mF; el dato es el impreso.*

</div>

<div class="problema" id="p6-11" markdown>

[![Figura 6.48 del libro](img/cap06/fig-6-48.png){ align=right width="160" loading="lazy" }](img/cap06/fig-6-48.png)

**6.11** — v(t) = rectas entre v(0 s) = 10 V; v(2 s) = 17.5 V; v(4 s) = 12.5 V; v(6 s) = 12.5 V; v(8 s) = 17.5 V; constante después; pendientes = 3.75, −2.5, 0, 2.5 V/s

v(t) = v(0) + (1/C)∫₀ᵗ i dτ por tramos (pendiente i/C).

</div>

<div class="problema" id="p6-12" markdown>

**6.12** — p(t) = $-7197e^{-4000t}$ W

p = v(C dv/dt + v/R). *Nota: Con 100 mF el capacitor domina y la combinación entrega energía (p < 0). Si el dato fuera 100 µF, p = −4.2e^(−4000t) W.*

</div>

<div class="problema" id="p6-13" markdown>

[![Figura 6.49 del libro](img/cap06/fig-6-49.png){ align=right width="160" loading="lazy" }](img/cap06/fig-6-49.png)

**6.13** — v1 = 30 V; v2 = 40 V

Capacitores abiertos en cd: una sola malla de 60 Ω y divisor de tensión.

</div>

## Sección 6.3

<div class="problema" id="p6-14" markdown>

**6.14** — Ceq = 36 pF

Cada rama serie (producto sobre suma) y luego las dos en paralelo (suma).

</div>

<div class="problema" id="p6-15" markdown>

**6.15** — a) w 20 µF = 100 mJ; a) w 30 µF = 150 mJ; b) w 20 µF = 36 mJ; b) w 30 µF = 24 mJ

w = Cv²/2 en paralelo; en serie, carga común q = Ceq·V y w = q²/(2C).

</div>

<div class="problema" id="p6-16" markdown>

[![Figura 6.50 del libro](img/cap06/fig-6-50.png){ align=right width="160" loading="lazy" }](img/cap06/fig-6-50.png)

**6.16** — C = 20 µF

Se despeja C de 14 + C·80/(C + 80) = 30.

</div>

<div class="problema" id="p6-17" markdown>

[![Figura 6.51 del libro](img/cap06/fig-6-51.png){ align=right width="160" loading="lazy" }](img/cap06/fig-6-51.png)

**6.17** — a) Ceq = 3 F; b) Ceq = 8 F; c) Ceq = 1 F

Reducción serie-paralelo desde el extremo alejado de los terminales.

</div>

<div class="problema" id="p6-18" markdown>

[![Figura 6.52 del libro](img/cap06/fig-6-52.png){ align=right width="160" loading="lazy" }](img/cap06/fig-6-52.png)

**6.18** — Ceq = 2.182 µF

Cada lado: C ∥ (C serie C) = 6 µF; el centro: C ∥ C = 8 µF; las tres partes en serie.

</div>

<div class="problema" id="p6-19" markdown>

[![Figura 6.53 del libro](img/cap06/fig-6-53.png){ align=right width="160" loading="lazy" }](img/cap06/fig-6-53.png)

**6.19** — Ceq = 10 µF

Reducción serie-paralelo desde el lado derecho.

</div>

<div class="problema" id="p6-20" markdown>

[![Figura 6.54 del libro](img/cap06/fig-6-54.png){ align=right width="160" loading="lazy" }](img/cap06/fig-6-54.png)

**6.20** — Ceq = 1.333 µF

Cada grupo en paralelo (2, 6 y 12 µF) y los tres en serie.

</div>

<div class="problema" id="p6-21" markdown>

[![Figura 6.55 del libro](img/cap06/fig-6-55.png){ align=right width="160" loading="lazy" }](img/cap06/fig-6-55.png)

**6.21** — Ceq = 2.5 µF

Reducción de la escalera desde el extremo: 3, 6, 3, 5 y 2.5 µF.

</div>

<div class="problema" id="p6-22" markdown>

[![Figura 6.56 del libro](img/cap06/fig-6-56.png){ align=right width="160" loading="lazy" }](img/cap06/fig-6-56.png)

**6.22** — Ceq = 50 µF

Los cables oblicuos unen los vértices con los terminales; quedan grupos en paralelo y en serie. *Nota: Se leen los lados oblicuos de la figura como cables sin elementos.*

</div>

<div class="problema" id="p6-23" markdown>

[![Figura 6.57 del libro](img/cap06/fig-6-57.png){ align=right width="160" loading="lazy" }](img/cap06/fig-6-57.png)

**6.23** — a) v 4 µF = 60 V; a) v 2 µF = 60 V; a) v 6 µF = 20 V; a) v 3 µF = 40 V; b) w 4 µF = 7.2 mJ; b) w 2 µF = 3.6 mJ; b) w 6 µF = 1.2 mJ; b) w 3 µF = 2.4 mJ

Ceq y carga total; la carga se reparte en serie igual y en paralelo según C; w = Cv²/2.

</div>

<div class="problema" id="p6-24" markdown>

[![Figura 6.58 del libro](img/cap06/fig-6-58.png){ align=right width="160" loading="lazy" }](img/cap06/fig-6-58.png)

**6.24** — a) v 30 µF = 90 V; a) v 60 µF = 30 V; a) v 14 µF = 60 V; a) v 20 µF = 48 V; a) v 80 µF = 12 V; b) w 30 µF = 121.5 mJ; b) w 60 µF = 27 mJ; b) w 14 µF = 25.2 mJ; b) w 20 µF = 23.04 mJ; b) w 80 µF = 5.76 mJ

Reducción a 20 µF tras el de 30 µF; carga común en serie y divisor capacitivo; w = Cv²/2.

</div>

<div class="problema" id="p6-25" markdown>

[![Figura 6.59 del libro](img/cap06/fig-6-59.png){ align=right width="160" loading="lazy" }](img/cap06/fig-6-59.png)

**6.25** — a) v1 = $v_1=\dfrac{C_2}{C_1+C_2}v_s$; a) v2 = $v_2=\dfrac{C_1}{C_1+C_2}v_s$; b) i1 = $i_1=\dfrac{C_1}{C_1+C_2}i_s$; b) i2 = $i_2=\dfrac{C_2}{C_1+C_2}i_s$

a) Carga común q = Ceq vs y v = q/C. b) Tensión común: i = C dv/dt con dv/dt = is/(C1 + C2).

</div>

<div class="problema" id="p6-26" markdown>

**6.26** — a) C total = 35 µF; b) q 5 µF = 0.75 mC; b) q 10 µF = 1.5 mC; b) q 20 µF = 3 mC; c) w = 0.3938 J

C total = ΣC; q = Cv con 150 V en cada uno; w = C total·v²/2.

</div>

<div class="problema" id="p6-27" markdown>

**6.27** — mínimo = 1 µF; máximo = 16 µF

La serie de los cuatro da la mínima (C/4); el paralelo, la máxima (4C).

</div>

<div class="problema" id="p6-28" markdown>

[![Figura 6.60 del libro](img/cap06/fig-6-60.png){ align=right width="160" loading="lazy" }](img/cap06/fig-6-60.png)

**6.28** — Ceq = 22.39 µF

Análisis nodal con admitancias proporcionales a C (equivale a una transformación Δ-Y).

</div>

<div class="problema" id="p6-29" markdown>

[![Figura 6.61 del libro](img/cap06/fig-6-61.png){ align=right width="160" loading="lazy" }](img/cap06/fig-6-61.png)

**6.29** — a) Ceq/C = 1.6; b) Ceq/C = 1

Reducción serie-paralelo; en b el cable horizontal pone en paralelo los capacitores de cada mitad.

</div>

<div class="problema" id="p6-30" markdown>

[![Figura 6.62 del libro](img/cap06/fig-6-62.png){ align=right width="160" loading="lazy" }](img/cap06/fig-6-62.png)

**6.30** — vo(t) = $10t^2$ en 0 < t < 1 s; $10(4t-t^2-2)$ en 1 < t < 2 s; 20 en t > 2 s kV

vo = (1/C)∫₀ᵗ is dτ por tramos sobre el capacitor de 3 µF (la serie lleva la misma corriente).

</div>

<div class="problema" id="p6-31" markdown>

[![Figura 6.63 del libro](img/cap06/fig-6-63.png){ align=right width="160" loading="lazy" }](img/cap06/fig-6-63.png)

**6.31** — v(t) = $t^2$ en 0 < t < 1 s; $2t-1$ en 1 < t < 3 s; $0.5t^2-5t+15.5$ en 3 < t < 5 s; 3 en t > 5 s kV; i1(t) = $12t$ en 0 < t < 1 s; 12 en 1 < t < 3 s; $6t-30$ en 3 < t < 5 s; 0 después mA; i2(t) = $8t$ en 0 < t < 1 s; 8 en 1 < t < 3 s; $4t-20$ en 3 < t < 5 s; 0 después mA

Ceq = 10 µF, v = (1/Ceq)∫ is dτ por tramos, y cada corriente es (C/Ceq)·is.

</div>

<div class="problema" id="p6-32" markdown>

[![Figura 6.64 del libro](img/cap06/fig-6-64.png){ align=right width="160" loading="lazy" }](img/cap06/fig-6-64.png)

**6.32** — a) v1(t) = $1300-1250e^{-2t}$ V; a) v2(t) = $270-250e^{-2t}$ V; b) w 12 µF = 4.235 J; b) w 20 µF = 0.3169 J; b) w 40 µF = 0.6339 J

v(t) = v(0) + (1/C)∫₀ᵗ i dτ; el par en paralelo integra con 60 µF; w = Cv²/2 en t = 0.5 s.

</div>

<div class="problema" id="p6-33" markdown>

[![Figura 6.65 del libro](img/cap06/fig-6-65.png){ align=right width="160" loading="lazy" }](img/cap06/fig-6-65.png)

**6.33** — VTh = 7.5 V; CTh = 10 F

Divisor capacitivo en vacío; capacitancia vista con la fuente anulada. *Nota: El equivalente es la fuente de 7.5 V en serie con un capacitor de 10 F (con cargas iniciales nulas).*

</div>

## Sección 6.4

<div class="problema" id="p6-34" markdown>

**6.34** — v(3 s) = −6.694 mV; p(3 s) = −8.962 mW

v = L di/dt y p = v·i.

</div>

<div class="problema" id="p6-35" markdown>

**6.35** — L = 6.4 mH

L = v·Δt/Δi con di/dt constante.

</div>

<div class="problema" id="p6-36" markdown>

**6.36** — a) v(t) = $0.36(1-2t)e^{-2t}$ V; b) p(1 s) = −0.1978 W; c) w(1 s) = 0.0989 J

v = L di/dt, p = v·i, w = Li²/2.

</div>

<div class="problema" id="p6-37" markdown>

**6.37** — v(t) = $4.8\cos 100t$ V; w(π/200 s) = 0.096 J

v = L di/dt; en t = π/200 s la corriente es máxima (4 A) y w = Li²/2.

</div>

<div class="problema" id="p6-38" markdown>

**6.38** — v(t) = 0 para t < 0; $40(1-2t)e^{-2t}$ para t > 0 mV

v = L di/dt por tramos (regla del producto).

</div>

<div class="problema" id="p6-39" markdown>

**6.39** — i(t) = $5t^3+5t^2+20t+1$ A

i(t) = i(0) + (1/L)∫₀ᵗ v dτ.

</div>

<div class="problema" id="p6-40" markdown>

[![Figura 6.66 del libro](img/cap06/fig-6-66.png){ align=right width="160" loading="lazy" }](img/cap06/fig-6-66.png)

**6.40** — v(1 ms) = 25 V; v(3 ms) = 0 V; v(5 ms) = −25 V

v = L di/dt con la pendiente del tramo de cada instante (±5 A/ms).

</div>

<div class="problema" id="p6-41" markdown>

**6.41** — i(1 s) = 5.977 A; w(1 s) = 35.72 J

i(t) = i(0) + (1/L)∫₀ᵗ v dτ = 10t − 4.7 + 5e^(−2t); w = Li²/2.

</div>

<div class="problema" id="p6-42" markdown>

[![Figura 6.67 del libro](img/cap06/fig-6-67.png){ align=right width="160" loading="lazy" }](img/cap06/fig-6-67.png)

**6.42** — i(t) = rampas de 2 A/s durante los pulsos y constante entre ellos: i(0 s) = −1 A; i(1 s) = 1 A; i(2 s) = 1 A; i(3 s) = 3 A; i(4 s) = 3 A; i(5 s) = 5 A; 5 A después

i(t) = i(0) + (1/L)∫₀ᵗ v dτ por tramos. *Nota: Se toma v = 0 después de t = 5 s, donde termina la figura.*

</div>

<div class="problema" id="p6-43" markdown>

**6.43** — w = 0.144 mJ

w = Li²/2 (parte de energía nula).

</div>

<div class="problema" id="p6-44" markdown>

**6.44** — a) vL(t) = $-2e^{-400t}$ V; b) vR(t) = $-2e^{-400t}$ V; c) ¿vR + vL = 0? = no: vale −4e^(−400t) V; lo que se anula es vL − vR (LTK en el lazo); d) w(0) = 125 µJ

vL = L di/dt; elementos en paralelo tienen la misma tensión; w = Li²/2. *Nota: Con vR = −2e^(−400t) V el resistor lleva −1e^(−400t) mA, que no anula la corriente del reactor: para que el par sea un lazo aislado hace falta otro elemento; el problema sólo pide tensiones.*

</div>

<div class="problema" id="p6-45" markdown>

[![Figura 6.68 del libro](img/cap06/fig-6-68.png){ align=right width="160" loading="lazy" }](img/cap06/fig-6-68.png)

**6.45** — i(t) = $250t^2$ en 0 < t < 1; $250t^2-1000t+1000$ en 1 < t < 2; 0 en t > 2 A

i(t) = (1/L)∫₀ᵗ v dτ por tramos. *Nota: La figura no da unidades: se toma t en segundos y v en volts.*

</div>

<div class="problema" id="p6-46" markdown>

[![Figura 6.69 del libro](img/cap06/fig-6-69.png){ align=right width="160" loading="lazy" }](img/cap06/fig-6-69.png)

**6.46** — vC = 0 V; iL = 2 A; wC = 0 J; wL = 1 J

En cd: reactor en corto y capacitor abierto; divisor de corriente entre 4 Ω y 2 Ω.

</div>

<div class="problema" id="p6-47" markdown>

[![Figura 6.70 del libro](img/cap06/fig-6-70.png){ align=right width="160" loading="lazy" }](img/cap06/fig-6-70.png)

**6.47** — R = 5 Ω

En cd vC = R·iL; C(R iL)² = L iL² da R = √(L/C).

</div>

<div class="problema" id="p6-48" markdown>

[![Figura 6.71 del libro](img/cap06/fig-6-71.png){ align=right width="160" loading="lazy" }](img/cap06/fig-6-71.png)

**6.48** — i = 3 mA; v = 60 V

Reactor en corto y capacitor abierto: 5 mA sobre 30 kΩ ∥ 20 kΩ; i es la corriente del 20 kΩ.

</div>

## Sección 6.5

<div class="problema" id="p6-49" markdown>

[![Figura 6.72 del libro](img/cap06/fig-6-72.png){ align=right width="160" loading="lazy" }](img/cap06/fig-6-72.png)

**6.49** — Leq = 3.75 mH

Reducción serie-paralelo: 5 + 10 = 15 mH, en paralelo con 10 y 10 mH.

</div>

<div class="problema" id="p6-50" markdown>

**6.50** — Leq = 20 mH

Ramas serie (suma) y luego en paralelo (producto sobre suma).

</div>

<div class="problema" id="p6-51" markdown>

[![Figura 6.73 del libro](img/cap06/fig-6-73.png){ align=right width="160" loading="lazy" }](img/cap06/fig-6-73.png)

**6.51** — Leq = 7.778 mH

El grupo en paralelo vale 10 mH; 25 + 10 = 35 mH en paralelo con 10 mH.

</div>

<div class="problema" id="p6-52" markdown>

[![Figura 6.74 del libro](img/cap06/fig-6-74.png){ align=right width="160" loading="lazy" }](img/cap06/fig-6-74.png)

**6.52** — Leq = 3.75 H

Reducción serie-paralelo: 5 + 10 = 15 H en paralelo con 5 H.

</div>

<div class="problema" id="p6-53" markdown>

[![Figura 6.75 del libro](img/cap06/fig-6-75.png){ align=right width="160" loading="lazy" }](img/cap06/fig-6-75.png)

**6.53** — Leq = 20 mH

Reducción serie-paralelo de los triángulos interiores.

</div>

<div class="problema" id="p6-54" markdown>

[![Figura 6.76 del libro](img/cap06/fig-6-76.png){ align=right width="160" loading="lazy" }](img/cap06/fig-6-76.png)

**6.54** — Leq = 7 H

El 10 H está en corto por el cable paralelo; el resto, serie-paralelo. *Nota: El cable horizontal bajo el 10 H une sus dos extremos, así que no lleva corriente.*

</div>

<div class="problema" id="p6-55" markdown>

[![Figura 6.77 del libro](img/cap06/fig-6-77.png){ align=right width="160" loading="lazy" }](img/cap06/fig-6-77.png)

**6.55** — a) Leq/L = 1.4; b) Leq/L = 0.5

a) 2L ∥ L/2 = 0.4L, más L. b) L/2 + L/2 por el marco, en paralelo con la L central.

</div>

<div class="problema" id="p6-56" markdown>

[![Figura 6.78 del libro](img/cap06/fig-6-78.png){ align=right width="160" loading="lazy" }](img/cap06/fig-6-78.png)

**6.56** — Leq/L = 0.625

Los arcos son cables: cada nodo interior queda unido a su terminal por tres L en paralelo.

</div>

<div class="problema" id="p6-57" markdown>

[![Figura 6.79 del libro](img/cap06/fig-6-79.png){ align=right width="160" loading="lazy" }](img/cap06/fig-6-79.png)

**6.57** — Leq = 6.625 H

LCK y LTK en derivadas de corriente con di/dt = 1 A/s: Leq es la tensión entre a y b.

</div>

<div class="problema" id="p6-58" markdown>

[![Figura 6.80 del libro](img/cap06/fig-6-80.png){ align=right width="160" loading="lazy" }](img/cap06/fig-6-80.png)

**6.58** — v(t) = 6 en 0 < t < 1 s; −6 en 1 < t < 2 s; 6 en 2 < t < 3 s; −6 en 3 < t < 4 s; 6 en 4 < t < 5 s; −6 en 5 < t < 6 s V

v = L di/dt con la pendiente de cada tramo.

</div>

<div class="problema" id="p6-59" markdown>

[![Figura 6.81 del libro](img/cap06/fig-6-81.png){ align=right width="160" loading="lazy" }](img/cap06/fig-6-81.png)

**6.59** — a) v1 = $v_1=\dfrac{L_1}{L_1+L_2}v_s$; a) v2 = $v_2=\dfrac{L_2}{L_1+L_2}v_s$; b) i1 = $i_1=\dfrac{L_2}{L_1+L_2}i_s$; b) i2 = $i_2=\dfrac{L_1}{L_1+L_2}i_s$

a) di/dt común. b) Flujo ∫v dτ común: i = (1/L)∫v dτ.

</div>

<div class="problema" id="p6-60" markdown>

[![Figura 6.82 del libro](img/cap06/fig-6-82.png){ align=right width="160" loading="lazy" }](img/cap06/fig-6-82.png)

**6.60** — vo(t) = $4e^{-2t}$ V; io(t) = $2.4-0.4e^{-2t}$ A

Tensión impuesta por la fuente; io(t) = io(0) + (1/L)∫₀ᵗ v dτ. *Nota: La figura dibuja el símbolo de fuente de corriente con un valor en volts; se la toma como fuente de tensión, que es lo que dice su valor (con una fuente de corriente faltaría la corriente inicial del 3 H).*

</div>

<div class="problema" id="p6-61" markdown>

[![Figura 6.83 del libro](img/cap06/fig-6-83.png){ align=right width="160" loading="lazy" }](img/cap06/fig-6-83.png)

**6.61** — a) Leq = 6.667 mH; a) i1(t) = $e^{-t}$ mA; a) i2(t) = $2e^{-t}$ mA; b) vo(t) = $-20e^{-t}$ µV; c) w 20 mH (1 s) = 1.353 nJ

Leq en paralelo, divisor de corriente i1 = is·10/30, vo = Leq dis/dt, w = Li²/2. *Nota: El divisor supone que las corrientes iniciales siguen la misma proporción (1 mA y 2 mA).*

</div>

<div class="problema" id="p6-62" markdown>

[![Figura 6.84 del libro](img/cap06/fig-6-84.png){ align=right width="160" loading="lazy" }](img/cap06/fig-6-84.png)

**6.62** — a) i2(0) = −90 mA; b) i1(t) = $65-75e^{-3t}$ mA; b) i2(t) = $-65-25e^{-3t}$ mA

Divisor inductivo de tensión (15/40) e integración en cada reactor. *Nota: Los datos no fijan i2(0) (i1(0) = −10 mA es el único inicial dado): se supone que la corriente total no tiene parte constante, i(t) = −100e^(−3t) mA.*

</div>

<div class="problema" id="p6-63" markdown>

[![Figura 6.85 del libro](img/cap06/fig-6-85.png){ align=right width="160" loading="lazy" }](img/cap06/fig-6-85.png)

**6.63** — vo(t) = 6 en 0 < t < 2 s; 2 en 2 < t < 3 s; −2 en 3 < t < 4 s; −6 en 4 < t < 6 s V; impulsos = −8 en t = 2 s; +8 en t = 4 s V·s

vo = L d(i1 + i2)/dt por tramos; los saltos de 4 A dan impulsos de L·Δi = 8 V·s.

</div>

<div class="problema" id="p6-64" markdown>

[![Figura 6.86 del libro](img/cap06/fig-6-86.png){ align=right width="160" loading="lazy" }](img/cap06/fig-6-86.png)

**6.64** — a) i = −6 A; b) v(0⁺) = 36 V; c) v(∞) = 0 V

Reactor en corto en cd; continuidad de su corriente; LTK 12 = 4i + v.

</div>

<div class="problema" id="p6-65" markdown>

[![Figura 6.87 del libro](img/cap06/fig-6-87.png){ align=right width="160" loading="lazy" }](img/cap06/fig-6-87.png)

**6.65** — a) w 5 H = 40 J; a) w 20 H = 40 J; b) w caja = 0.5 mJ; c) i1(t) = $3.99995+5\times 10^{-5}e^{-200t}$ A; c) i2(t) = $-2.0000125+1.25\times 10^{-5}e^{-200t}$ A; d) i(t) = $1.9999375+6.25\times 10^{-5}e^{-200t}$ A

w = Li²/2; i(t) = i(0) − (1/L)∫₀ᵗ v dτ en cada reactor; energía a la caja = ∫₀^∞ v·i dt. *Nota: La caja recibe sólo unos 0.5 mJ de los 80 J almacenados: la tensión es de milivolts.*

</div>

<div class="problema" id="p6-66" markdown>

**6.66** — i(t) = $2e^{-50t}$ A

Ecuación L di/dt = −i, de primer orden: i = i(0)e^(−t/L). *Nota: La otra elección de signo (v = i) da i = 2e^(50t) A, que crece sin límite.*

</div>

## Sección 6.6

<div class="problema" id="p6-67" markdown>

**6.67** — vo(t) = $-100(1-\cos 50t)$ mV; vo(t) con vo(0) = 100 mV = $100\cos 50t$ mV

vo = −(1/RC)∫₀ᵗ vi dτ, con 1/RC = 500 s⁻¹. *Nota: El enunciado no da vo(0). Con vo(0) = 0 aparece el término constante −100 mV; si el capacitor arranca con vo(0) = 100 mV, queda sólo la parte alterna, 100 cos 50t mV.*

</div>

<div class="problema" id="p6-68" markdown>

**6.68** — t saturación = 6 s

vo = −(1/RC)·10·t = −2t V llega a −12 V.

</div>

<div class="problema" id="p6-69" markdown>

[![Figura 6.88 del libro](img/cap06/fig-6-88.png){ align=right width="160" loading="lazy" }](img/cap06/fig-6-88.png)

**6.69** — vo(t) = rectas que unen 0 en 0 ms; −5 en 1 ms; −7.5 en 2 ms; 2.5 en 4 ms; 5 en 5 ms; −0 en 6 ms; 0 después µV

vo = −(1/RC)∫₀ᵗ vi dτ por tramos, RC = 4 s.

</div>

<div class="problema" id="p6-70" markdown>

**6.70** — R = 100 kΩ; C = 0.2 µF

Integrador inversor (R en la entrada, C de la salida a la entrada inversora) con RC = 20 ms. *Nota: Diseño posible, comprobado en la prueba con la netlist problema-6-70.cir; hay otros.*

</div>

<div class="problema" id="p6-71" markdown>

**6.71** — R1 = 500 kΩ; R2 = 125 kΩ; R3 = 50 kΩ

Integrador sumador: cada entrada por su resistor a la entrada inversora y C de realimentación. *Nota: Diseño posible, comprobado en la prueba con la netlist problema-6-71.cir; hay otros.*

</div>

<div class="problema" id="p6-72" markdown>

[![Figura 6.89 del libro](img/cap06/fig-6-89.png){ align=right width="160" loading="lazy" }](img/cap06/fig-6-89.png)

**6.72** — vo(1.5 ms) = 5.625 mV

Dos integradores inversores: el primero da una rampa y el segundo una parábola.

</div>

<div class="problema" id="p6-73" markdown>

[![Figura 6.90 del libro](img/cap06/fig-6-90.png){ align=right width="160" loading="lazy" }](img/cap06/fig-6-90.png)

**6.73** — vo(t) = $v_o=\dfrac{2}{RC}\displaystyle\int_0^t v_i\,dt$

Ganancia 2 del no inversor y LCK en la entrada no inversora: la corriente de C es vi/R.

</div>

<div class="problema" id="p6-74" markdown>

[![Figura 6.91 del libro](img/cap06/fig-6-91.png){ align=right width="160" loading="lazy" }](img/cap06/fig-6-91.png)

**6.74** — vo(t) = −2 en 0 < t < 1 s; 2 en 1 < t < 3 s; −2 en 3 < t < 4 s mV

vo = −RC dvi/dt, con RC = 0.2 ms y pendientes de ±10 V/s.

</div>

<div class="problema" id="p6-75" markdown>

**6.75** — vo = −30 mV

vo = −RC dvi/dt, con RC = 2.5 s.

</div>

<div class="problema" id="p6-76" markdown>

**6.76** — vo(t) = −10 en 0 < t < 5 ms; 5 en 5 < t < 15 ms V

vo = −RC dvi/dt, con RC = 0.5 s.

</div>

<div class="problema" id="p6-77" markdown>

[![Figura 6.92 del libro](img/cap06/fig-6-92.png){ align=right width="160" loading="lazy" }](img/cap06/fig-6-92.png)

**6.77** — vi(t) = $-4-4t$ en 0 < t < 1 s; $4t-4$ en 1 < t < 3 s; $12-4t$ en 3 < t < 4 s V

vi = −(Ri/Rf)vo − RiC dvo/dt por tramos; hay saltos de 8 V en t = 1 s y t = 3 s.

</div>

<div class="problema" id="p6-78" markdown>

**6.78** — integrador A = entradas 10 sen 2t por 1 MΩ, x por 500 kΩ y −v por 1 MΩ; C = 1 µF; x(0) = 0; integrador B = entrada x por 1 MΩ; C = 1 µF; salida v con v(0) = 2 V; inversor = 1 MΩ y 1 MΩ: da −v

Se despeja la derivada mayor y se integra dos veces; la realimentación de x da el término 2v'. *Nota: Diseño posible, comprobado en la prueba con la netlist problema-6-78.cir; hay otros.*

</div>

<div class="problema" id="p6-79" markdown>

**6.79** — integrador = f por 1 MΩ y w por 250 kΩ; C = 1 µF; w(0) = −1 V; inversor = 1 MΩ y 1 MΩ: y = −w

y' = f − 4y integrado con realimentación de la salida (peso 4). *Nota: El enunciado da la condición inicial como v(0); se la toma como y(0). Diseño posible, comprobado en la prueba con la netlist problema-6-79.cir; hay otros.*

</div>

<div class="problema" id="p6-80" markdown>

[![Figura 6.93 del libro](img/cap06/fig-6-93.png){ align=right width="160" loading="lazy" }](img/cap06/fig-6-93.png)

**6.80** — ecuación = $\dfrac{d^2v_o}{dt^2}+5\dfrac{dv_o}{dt}+2v_o=f(t)$

Se sigue la señal: cada integrador con RC = 1 s cambia el signo e integra; el sumador pondera. *Nota: La figura une el terminal −f(t) al nodo de suma sin resistor; se lo toma como entrada de peso 1 (1 MΩ, igual que Rf).*

</div>

<div class="problema" id="p6-81" markdown>

**6.81** — integrador A = f por 500 kΩ y v por 200 kΩ; C = 1 µF: da v'; integrador B = v' por 1 MΩ; C = 1 µF: da −v; inversor = 1 MΩ y 1 MΩ: da v

v'' = −2f − 5v integrado dos veces; los pesos 2 y 5 salen de R = 1/(peso·C). *Nota: Sin condiciones iniciales dadas, los capacitores parten descargados. Diseño posible, comprobado en la prueba con la netlist problema-6-81.cir; hay otros.*

</div>

<div class="problema" id="p6-82" markdown>

**6.82** — Ri = 100 kΩ; Rf = 900 kΩ; C = 5 µF

No inversor con impedancia de realimentación Rf + 1/(sC): 1 + Rf/Ri = 10 y 1/(RiC) = 2. *Nota: Diseño posible, comprobado en la prueba con la netlist problema-6-82.cir; hay otros.*

</div>

## Mayor extensión

<div class="problema" id="p6-83" markdown>

**6.83** — capacitores = 16; C banco = 40 µF; conexión = 8 ramas en paralelo, cada una con 2 capacitores en serie

La serie reparte la tensión (300 V cada uno) y el paralelo suma la capacitancia.

</div>

<div class="problema" id="p6-84" markdown>

**6.84** — p(t) = $0.2\pi\sin(2\pi t)\sin^2(\pi t)$ µW; p(0.5 s) = 0 W; w(0.5 s) = 100 nJ

v = L di/dt, p = v·i, w = Li²/2; en t = 0.5 s la corriente es máxima y di/dt = 0.

</div>

<div class="problema" id="p6-85" markdown>

[![Figura 6.94 del libro](img/cap06/fig-6-94.png){ align=right width="160" loading="lazy" }](img/cap06/fig-6-94.png)

**6.85** — componente = reactor (inductor); L = 1.25 mH

v = L di/dt: L = 5 V/(4 A/1 ms).

</div>

<div class="problema" id="p6-86" markdown>

**6.86** — v(t) = $(0.4+20t)e^{-10t}$ V

v = Ri + L di/dt = 24te^(−10t) + 0.4(1 − 10t)e^(−10t).

</div>
