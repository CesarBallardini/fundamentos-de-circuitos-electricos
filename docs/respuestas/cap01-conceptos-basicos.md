# Respuestas del capítulo 1: Conceptos básicos

Respuestas de todos los problemas de fin de capítulo, calculadas con las soluciones de
`src/cap01/soluciones_cap01.py` y verificadas por sus pruebas.
No provienen del apéndice de respuestas del libro.
Las magnitudes van en unidades del SI.

## Sección 1.3

| Problema | Respuesta | Método |
|---|---|---|
| <span id="p1-1"></span>1.1 | a) q = −0.1039 C; b) q = −0.1987 C; c) q = −3.941 C; d) q = −26.08 C | q = −n·e, con e = 1.602×10⁻¹⁹ C. *Nota: El signo negativo es el de la carga del electrón; en módulo son las mismas cifras.* |
| <span id="p1-2"></span>1.2 | a) i = 3 mA; b) i = $16t+4$ A; c) i = $-3e^{-t}+10e^{-2t}$ nA; d) i = $1.2\pi\cos(120\pi t)$ nA; e) i = $-e^{-4t}\,(80\cos 50t+1000\sin 50t)$ μA | i = dq/dt, derivando cada expresión (regla del producto en e). |
| <span id="p1-3"></span>1.3 | a) q = $3t+1$ C; b) q = $t^2+5t$ mC; c) q = $2\sin(10t+\pi/6)+1$ μC; d) q = $0.16-e^{-30t}\,(0.16\cos 40t+0.12\sin 40t)$ C | q(t) = q(0) + ∫₀ᵗ i dτ. *Nota: En a la condición inicial impresa como «a(0) = 1 C» se toma como q(0) = 1 C.* |
| <span id="p1-4"></span>1.4 | q = 64 C | q = I·t con corriente constante. |
| <span id="p1-5"></span>1.5 | q = 25 C | q = ∫₀¹⁰ (t/2) dt = t²/4 evaluada en 10 s. |
| <span id="p1-6"></span>1.6<br>[![Figura 1.23 del libro](img/cap01/fig-1-23.png){ width="160" style="max-width: none" loading="lazy" }](img/cap01/fig-1-23.png) | a) i(1 ms) = 40 A; b) i(6 ms) = 0 A; c) i(10 ms) = −20 A | i = dq/dt: pendiente de cada tramo recto de q(t). |
| <span id="p1-7"></span>1.7<br>[![Figura 1.24 del libro](img/cap01/fig-1-24.png){ width="160" style="max-width: none" loading="lazy" }](img/cap01/fig-1-24.png) | i(t) = 25 A en 0 < t < 2 s, -25 A en 2 < t < 6 s, 25 A en 6 < t < 8 s | i = dq/dt: pendiente de cada tramo recto de q(t). *Nota: El problema pide el gráfico; se da la corriente constante de cada tramo, que lo define.* |
| <span id="p1-8"></span>1.8<br>[![Figura 1.25 del libro](img/cap01/fig-1-25.png){ width="160" style="max-width: none" loading="lazy" }](img/cap01/fig-1-25.png) | q = 15 μC | q = ∫ i dt, área bajo la curva i(t). |
| <span id="p1-9"></span>1.9<br>[![Figura 1.26 del libro](img/cap01/fig-1-26.png){ width="160" style="max-width: none" loading="lazy" }](img/cap01/fig-1-26.png) | a) q(1 s) = 10 C; b) q(3 s) = 22.5 C; c) q(5 s) = 30 C | q = ∫₀ᵗ i dτ por áreas de trapecios bajo i(t). |

## Secciones 1.4 y 1.5

| Problema | Respuesta | Método |
|---|---|---|
| <span id="p1-10"></span>1.10 | q = 0.12 C | q = I·t con corriente constante. |
| <span id="p1-11"></span>1.11 | q = 3672 C; W = 4406 J | q = I·t; W = V·q con tensión y corriente constantes. |
| <span id="p1-12"></span>1.12 | q(t) = $1.5t^2$ C en 0–6 s, $54+18(t-6)$ C en 6–10 s, $126-12(t-10)$ C en 10–15 s, 66 C en 15–20 s; q(6 s) = 54 C; q(10 s) = 126 C; q(15 s) = 66 C | q(t) = ∫₀ᵗ i dτ por tramos: parábola, rectas y constante. *Nota: El problema pide el gráfico; se da q(t) por tramos y sus valores en los quiebres, que lo definen.* |
| <span id="p1-13"></span>1.13 | a) p(0.3 s) = 0.5976 W; b) W = 45.23 mJ | i = dq/dt; p = v·i = 0.2π sen 8πt W; W = ∫₀^0.6 p dt en forma cerrada. |
| <span id="p1-14"></span>1.14 | a) q = 2.131 C; b) p(1 s) = −8.187 W | q = ∫₀¹ i dt en forma cerrada; p = v·i. *Nota: Se toma q como la carga que pasó entre 0 y 1 s. La potencia absorbida es negativa: en ese instante el dispositivo entrega potencia.* |
| <span id="p1-15"></span>1.15 | a) q = 1.473 C; b) p(t) = $-90e^{-4t}$ W; c) W = −22.5 J | v = 5 di/dt; p = v·i; q y W integrando exponenciales en forma cerrada. *Nota: La potencia y la energía absorbidas son negativas: el dispositivo entrega energía.* |
| <span id="p1-16"></span>1.16<br>[![Figura 1.27 del libro](img/cap01/fig-1-27.png){ width="160" style="max-width: none" loading="lazy" }](img/cap01/fig-1-27.png) | a) p(t) = $150t$ mW en 0–2 s, $150t-600$ mW en 2–4 s, 0 después; W de 0 a 2 s = 300 mJ; W de 2 a 4 s = −300 mJ; b) W = 0 mJ | p = v·i por tramos; W = ∫₀⁴ p dt por tramos. *Nota: La potencia salta de 300 mW a −300 mW en 2 s; las dos áreas se cancelan, así que la energía neta absorbida en 0–4 s es nula.* |

## Sección 1.6

| Problema | Respuesta | Método |
|---|---|---|
| <span id="p1-17"></span>1.17<br>[![Figura 1.28 del libro](img/cap01/fig-1-28.png){ width="160" style="max-width: none" loading="lazy" }](img/cap01/fig-1-28.png) | p3 = 115 W | Conservación de la potencia: Σ p = 0. *Nota: Se toman los datos como potencias absorbidas (convención pasiva): p3 > 0, el elemento 3 la recibe.* |
| <span id="p1-18"></span>1.18<br>[![Figura 1.29 del libro](img/cap01/fig-1-29.png){ width="160" style="max-width: none" loading="lazy" }](img/cap01/fig-1-29.png) | p1 = −300 W; p2 = 100 W; p3 = 280 W; p4 = −32 W; p5 = −48 W | Convención pasiva: p = v·i, negativa si la corriente entra por el terminal −. |
| <span id="p1-19"></span>1.19<br>[![Figura 1.30 del libro](img/cap01/fig-1-30.png){ width="160" style="max-width: none" loading="lazy" }](img/cap01/fig-1-30.png) | I = 3 A | LCK en el nodo superior: 4 = 1 + I. |
| <span id="p1-20"></span>1.20<br>[![Figura 1.31 del libro](img/cap01/fig-1-31.png){ width="160" style="max-width: none" loading="lazy" }](img/cap01/fig-1-31.png) | Vo = 18 V; V(C) = −10 V | LTK en la malla izquierda: 30 = 12 + Vo. |

## Sección 1.7

| Problema | Respuesta | Método |
|---|---|---|
| <span id="p1-21"></span>1.21 | I = 0.5 A; q = $4.32\times 10^{4}$ C; electrones = $2.696\times 10^{23}$ | I = P/V; q = I·t; n = q/e. |
| <span id="p1-22"></span>1.22 | q = 60 C | q = I·t con corriente constante. |
| <span id="p1-23"></span>1.23 | W = 13.5 kWh; costo = 1.35 dólares | W = P·t; costo = W·tarifa. |
| <span id="p1-24"></span>1.24 | W = 0.96 kWh; costo = 8.16 centavos | W = P·t; costo = W·tarifa. |
| <span id="p1-25"></span>1.25 | W = 2.4 kWh; costo = 21.6 centavos | W = P·t; costo = W·tarifa. |
| <span id="p1-26"></span>1.26 | a) I = 0.08 A; b) P = 0.48 W; c) W = 0.0048 kWh | I = capacidad/tiempo; P = V·I; W = P·t. *Nota: El «ciclo de vida» de 10 h se toma como el tiempo en que se descarga por completo a corriente constante.* |
| <span id="p1-27"></span>1.27 | a) q = $4.32\times 10^{4}$ C; b) W = 475.2 kJ; c) costo = 1.188 centavos | q = I·t; W = ∫ v·I dt con v lineal en t; costo = W·tarifa. |
| <span id="p1-28"></span>1.28 | a) I = 0.25 A; W = 262.8 kWh; b) costo = 31.54 dólares | I = P/V; W = P·t; costo = W·tarifa. *Nota: Se toma un año de 365 días.* |
| <span id="p1-29"></span>1.29 | W = 3.3 kWh; costo = 39.6 centavos | W = Σ P·t; costo = W·tarifa. |
| <span id="p1-30"></span>1.30 | costo = 78.76 dólares | Cargo fijo más cada escalón por su tarifa. |
| <span id="p1-31"></span>1.31 | W = 350.4 kWh; costo = 42.05 dólares | W = Σ P·t por día, por 365 días; costo = W·tarifa. *Nota: Se toma un año de 365 días.* |

## Mayor extensión

| Problema | Respuesta | Método |
|---|---|---|
| <span id="p1-32"></span>1.32 | t = $7.5\times 10^{5}$ s; t = 208.3 h; t = 8.681 días | t = q/I. |
| <span id="p1-33"></span>1.33 | q = 6 C | q = I·t con corriente constante. |
| <span id="p1-34"></span>1.34<br>[![Figura 1.32 del libro](img/cap01/fig-1-32.png){ width="160" style="max-width: none" loading="lazy" }](img/cap01/fig-1-32.png) | a) W = 10 kWh; b) P media = 416.7 W | W = Σ P·Δt sobre los escalones; P media = W/24 h. *Nota: Los escalones se leen del eje horario de la figura: 6–8 de la mañana y 6–10 de la noche. «Potencia promedio por hora» se toma como la potencia media del día.* |
| <span id="p1-35"></span>1.35<br>[![Figura 1.33 del libro](img/cap01/fig-1-33.png){ width="160" style="max-width: none" loading="lazy" }](img/cap01/fig-1-33.png) | W = 2.333 MWh | W = Σ P·Δt con escalones de 5 min = 1/12 h. *Nota: Las marcas 8.05, 8.10, … del eje se leen como horas y minutos (8:05, 8:10, …).* |
| <span id="p1-36"></span>1.36 | a) I = 4 A; b) t = 6667 días | I = capacidad/t; t = capacidad/I. *Nota: Se supone que toda la capacidad nominal se entrega a cualquier corriente.* |
| <span id="p1-37"></span>1.37 | W = $1.728\times 10^{6}$ J | W = V·q con q = 40 Ah = 144 000 C. |
| <span id="p1-38"></span>1.38 | W = 13.43 MJ; W = 3.73 kWh | W = P·t. |
| <span id="p1-39"></span>1.39 | W = 2.4 kWh; costo = 24 centavos | W = P·t; costo = W·tarifa. |
