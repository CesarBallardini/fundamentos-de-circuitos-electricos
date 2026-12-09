# Respuestas del capítulo 5: Amplificadores operacionales

Respuestas de todos los problemas de fin de capítulo, calculadas con las soluciones de
`src/cap05/soluciones_cap05.py` y verificadas por sus pruebas.
No provienen del apéndice de respuestas del libro.
Las magnitudes van en unidades del SI.

## Sección 5.2

| Problema | Respuesta | Método |
|---|---|---|
| <span id="p5-1"></span>5.1<br>[![Figura 5.43 del libro](img/cap05/fig-5-43.png){ width="160" style="max-width: none" loading="lazy" }](img/cap05/fig-5-43.png) | a) Ri = 1.5 MΩ; b) Ro = 60 Ω; c) A = 98.06 dB | Ri y Ro se leen del modelo; la ganancia en decibeles es 20·log10(A). |
| <span id="p5-2"></span>5.2 | vo = 1 V | vo = A(v2 − v1), con v2 la entrada no inversora. |
| <span id="p5-3"></span>5.3 | vo = 10 V | vo = A(v2 − v1) = 2×10⁵ · 50 µV. *Nota: Se supone que la alimentación permite 10 V a la salida (el problema no da los rieles).* |
| <span id="p5-4"></span>5.4 | v1 = 1.002 mV | De vo = A(v2 − v1): v1 = v2 − vo/A. |
| <span id="p5-5"></span>5.5<br>[![Figura 5.44 del libro](img/cap05/fig-5-44.png){ width="160" style="max-width: none" loading="lazy" }](img/cap05/fig-5-44.png) | vo/vi = 1; desvío del ideal = −10 ppm | Modelo con Ri, Ro y A·vd; LCK en la salida (con vi = 1 V): vo/vi = (A + Ro/Ri)/(1 + A + Ro/Ri). |
| <span id="p5-6"></span>5.6<br>[![Figura 5.45 del libro](img/cap05/fig-5-45.png){ width="160" style="max-width: none" loading="lazy" }](img/cap05/fig-5-45.png) | vo = −1 mV; desvío del ideal = −5 ppm | Modelo del 741: LCK en la entrada inversora y en la salida, con vn = vo + 1 mV. *Nota: Con el modelo ideal sale vo = −1 mV; A, Ri y Ro lo corrigen en la sexta cifra.* |
| <span id="p5-7"></span>5.7<br>[![Figura 5.46 del libro](img/cap05/fig-5-46.png){ width="160" style="max-width: none" loading="lazy" }](img/cap05/fig-5-46.png) | vd = 0.1001 µV; vd = v2 − v1 = −0.1001 µV; vo = −9.999 mV | Modelo con Ri, Ro y A·vd: LCK en la entrada inversora y en la salida. *Nota: vd se da con la polaridad de la figura (+ en la entrada inversora), opuesta a la del modelo; con la definición del capítulo, vd = v2 − v1 (no inversora menos inversora), tiene el signo opuesto.* |

## Sección 5.3

| Problema | Respuesta | Método |
|---|---|---|
| <span id="p5-8"></span>5.8<br>[![Figura 5.47 del libro](img/cap05/fig-5-47.png){ width="160" style="max-width: none" loading="lazy" }](img/cap05/fig-5-47.png) | a) vo = −2 V; b) vo = −1 V | a) vn = 0 y la corriente pasa toda por 2 kΩ; b) vn = 1 V y por 10 kΩ no circula corriente. |
| <span id="p5-9"></span>5.9<br>[![Figura 5.48 del libro](img/cap05/fig-5-48.png){ width="160" style="max-width: none" loading="lazy" }](img/cap05/fig-5-48.png) | a) vo = 2 V; b) vo = 2 V | vn = vp; a) LCK en la entrada inversora; b) LTK en la fuente de 1 V. |
| <span id="p5-10"></span>5.10<br>[![Figura 5.49 del libro](img/cap05/fig-5-49.png){ width="160" style="max-width: none" loading="lazy" }](img/cap05/fig-5-49.png) | vo/vs = 2 | No inversor: por 20 kΩ no circula corriente; vo/vs = 1 + 10k/10k. |
| <span id="p5-11"></span>5.11<br>[![Figura 5.50 del libro](img/cap05/fig-5-50.png){ width="160" style="max-width: none" loading="lazy" }](img/cap05/fig-5-50.png) | vo = −2 V; io = −1 mA | vp = 2 V por divisor; LCK en n; io = vo/4k + (vo − vn)/8k. |
| <span id="p5-12"></span>5.12<br>[![Figura 5.51 del libro](img/cap05/fig-5-51.png){ width="160" style="max-width: none" loading="lazy" }](img/cap05/fig-5-51.png) | vo/vs = −5 | Inversor (por 10 kΩ no circula corriente, vp = 0): −25k/5k. |
| <span id="p5-13"></span>5.13<br>[![Figura 5.52 del libro](img/cap05/fig-5-52.png){ width="160" style="max-width: none" loading="lazy" }](img/cap05/fig-5-52.png) | vo = 2.7 V; io = 0.288 mA | vp = 0.9 V; no inversor de ganancia 3; io = vo/10k + (vo − vn)/100k. |
| <span id="p5-14"></span>5.14<br>[![Figura 5.53 del libro](img/cap05/fig-5-53.png){ width="160" style="max-width: none" loading="lazy" }](img/cap05/fig-5-53.png) | vo = −2.5 V | vn = 0; LCK en A y en n: vA = 5 V y vo = −vA/2. *Nota: El cable de la fuente cruza el del 5 kΩ sin el puente que la figura 5.71 usa para los cruces sin unión: se toma como un nodo.* |

## Sección 5.4

| Problema | Respuesta | Método |
|---|---|---|
| <span id="p5-15"></span>5.15<br>[![Figura 5.54 del libro](img/cap05/fig-5-54.png){ width="160" style="max-width: none" loading="lazy" }](img/cap05/fig-5-54.png) | a) vo/is = $-\left(R_1+R_3+\dfrac{R_1R_3}{R_2}\right)$; b) vo/is = −92 kΩ | vn = 0: is pasa por R1, vT = −is·R1; LCK en T da la corriente de R3. |
| <span id="p5-16"></span>5.16<br>[![Figura 5.55 del libro](img/cap05/fig-5-55.png){ width="160" style="max-width: none" loading="lazy" }](img/cap05/fig-5-55.png) | ix = −14.29 µA; iy = 85.71 µA | vp = 0.8vo = vn; LCK en n da vo = 1/1.4 V; iy suma las corrientes de 10 kΩ y de 2 kΩ + 8 kΩ. |
| <span id="p5-17"></span>5.17<br>[![Figura 5.56 del libro](img/cap05/fig-5-56.png){ width="160" style="max-width: none" loading="lazy" }](img/cap05/fig-5-56.png) | a) vo/vi = −2.4; b) vo/vi = −16; c) vo/vi = −400 | Inversor: vo/vi = −Rf/5k; la carga de 10 kΩ no influye. |
| <span id="p5-18"></span>5.18<br>[![Figura 5.57 del libro](img/cap05/fig-5-57.png){ width="160" style="max-width: none" loading="lazy" }](img/cap05/fig-5-57.png) | VTh = −10 mV; RTh = 12 kΩ; p = 1.953 nW | La salida ideal es una fuente de −10 mV (el 8 kΩ no cambia nada): VTh = vo, RTh = 12 kΩ. |
| <span id="p5-19"></span>5.19<br>[![Figura 5.58 del libro](img/cap05/fig-5-58.png){ width="160" style="max-width: none" loading="lazy" }](img/cap05/fig-5-58.png) | io = −0.375 mA | vn = 0: LCK en el nodo del divisor (vA = 0.5 V), vo = −10k·vA/4k; io = vo/5k + vo/10k. |
| <span id="p5-20"></span>5.20<br>[![Figura 5.59 del libro](img/cap05/fig-5-59.png){ width="160" style="max-width: none" loading="lazy" }](img/cap05/fig-5-59.png) | vo = −1.636 V | vn = 0; LCK en n (vo = −vA/2) y en A: 5.5vA = 18. |
| <span id="p5-21"></span>5.21<br>[![Figura 5.60 del libro](img/cap05/fig-5-60.png){ width="160" style="max-width: none" loading="lazy" }](img/cap05/fig-5-60.png) | vo = −4 V | vn = 1 V; LCK en n: (3 − 1)/4k = (1 − vo)/10k. |
| <span id="p5-22"></span>5.22 | R1 = 10 kΩ; Rf = 150 kΩ; vo/vs = −15 | Inversor: −Rf/R1 = −15; se elige R1 = 10 kΩ y Rf = 150 kΩ. *Nota: Cualquier par con Rf = 15R1 sirve.* |
| <span id="p5-23"></span>5.23<br>[![Figura 5.61 del libro](img/cap05/fig-5-61.png){ width="160" style="max-width: none" loading="lazy" }](img/cap05/fig-5-61.png) | vo/vs = $-\dfrac{R_f}{R_1}$ | vn = vp = 0: R2 queda con 0 V en sus bornes y no influye; la corriente de R1 pasa por Rf. |
| <span id="p5-24"></span>5.24<br>[![Figura 5.62 del libro](img/cap05/fig-5-62.png){ width="160" style="max-width: none" loading="lazy" }](img/cap05/fig-5-62.png) | k = $\dfrac{R_3}{R_3+R_4}\left(1+\dfrac{R_f}{R_1}+\dfrac{R_f}{R_2}\right)-\dfrac{R_f}{R_2}$ | vp = vs·R3/(R3 + R4) por divisor (no entra corriente); LCK en el vértice superior con vn = vp. |

## Sección 5.5

| Problema | Respuesta | Método |
|---|---|---|
| <span id="p5-25"></span>5.25<br>[![Figura 5.63 del libro](img/cap05/fig-5-63.png){ width="160" style="max-width: none" loading="lazy" }](img/cap05/fig-5-63.png) | vo = 1.25 V | El seguidor fija 2 V en su salida; divisor 20/(12 + 20). |
| <span id="p5-26"></span>5.26<br>[![Figura 5.64 del libro](img/cap05/fig-5-64.png){ width="160" style="max-width: none" loading="lazy" }](img/cap05/fig-5-64.png) | io = 0.1 mA | No inversor: vo = 0.4(1 + 2/8) = 0.5 V; io = vo/5k. |
| <span id="p5-27"></span>5.27<br>[![Figura 5.65 del libro](img/cap05/fig-5-65.png){ width="160" style="max-width: none" loading="lazy" }](img/cap05/fig-5-65.png) | vo = 1.8 V | Divisor a la entrada (v1 = 3 V), seguidor (v2 = v1) y divisor 12/(8 + 12). |
| <span id="p5-28"></span>5.28<br>[![Figura 5.66 del libro](img/cap05/fig-5-66.png){ width="160" style="max-width: none" loading="lazy" }](img/cap05/fig-5-66.png) | io = 0.12 mA | vo = 0.4(1 + 50/10) = 2.4 V; io = vo/20k. |
| <span id="p5-29"></span>5.29<br>[![Figura 5.67 del libro](img/cap05/fig-5-67.png){ width="160" style="max-width: none" loading="lazy" }](img/cap05/fig-5-67.png) | vo/vi = $\dfrac{R_2}{R_1}$ | vp = vi·R2/(R1 + R2) y vo = vp(1 + R2/R1); el producto se simplifica a R2/R1. |
| <span id="p5-30"></span>5.30<br>[![Figura 5.68 del libro](img/cap05/fig-5-68.png){ width="160" style="max-width: none" loading="lazy" }](img/cap05/fig-5-68.png) | ix = 10 µA; p = 2 µW | Seguidor: 1.2 V sobre 60k en serie con 30k∥20k = 12k; vx = 0.2 V. |
| <span id="p5-31"></span>5.31<br>[![Figura 5.69 del libro](img/cap05/fig-5-69.png){ width="160" style="max-width: none" loading="lazy" }](img/cap05/fig-5-69.png) | ix = 0.7273 mA | Seguidor: vo = vB = vA/2; LCK en A: 4 mA = vA(1/3k + 1/12k + 1/24k). *Nota: El cruce de la fuente con la bajada del 3 kΩ se toma como un nodo (como en 5.14).* |
| <span id="p5-32"></span>5.32<br>[![Figura 5.70 del libro](img/cap05/fig-5-70.png){ width="160" style="max-width: none" loading="lazy" }](img/cap05/fig-5-70.png) | ix = 0.6 µA; vo = 12 mV; p = 2.4 nW | Salida del amplificador 24 mV; divisor 20k/(20k + 60k∥30k) = 1/2. |
| <span id="p5-33"></span>5.33<br>[![Figura 5.71 del libro](img/cap05/fig-5-71.png){ width="160" style="max-width: none" loading="lazy" }](img/cap05/fig-5-71.png) | ix = −2 mA; p = 12 mW | vp = 4 V; no inversor de ganancia 1.5: vo = 6 V; ix = (vn − vo)/1k. *Nota: ix negativa: la corriente del 1 kΩ va de la salida hacia la entrada inversora.* |
| <span id="p5-34"></span>5.34<br>[![Figura 5.72 del libro](img/cap05/fig-5-72.png){ width="160" style="max-width: none" loading="lazy" }](img/cap05/fig-5-72.png) | vo = $\left(1+\dfrac{R_4}{R_3}\right)\dfrac{R_2v_1+R_1v_2}{R_1+R_2}$ | Millman en la entrada no inversora (no entra corriente) y ganancia del no inversor. |
| <span id="p5-35"></span>5.35 | R1 = 10 kΩ; Rf = 90 kΩ; vo/vi = 10 | No inversor: 1 + Rf/R1 = 10; R1 = 10 kΩ a tierra y Rf = 90 kΩ de la salida a la entrada inversora. *Nota: Cualquier par con Rf = 9R1 sirve.* |
| <span id="p5-36"></span>5.36<br>[![Figura 5.73 del libro](img/cap05/fig-5-73.png){ width="160" style="max-width: none" loading="lazy" }](img/cap05/fig-5-73.png) | VTh = $\left(1+\dfrac{R_2}{R_1}\right)v_s$; RTh = 0 Ω | VTh es la salida en vacío; con una fuente io en a-b la salida ideal no cambia: RTh = 0. |

## Sección 5.6

| Problema | Respuesta | Método |
|---|---|---|
| <span id="p5-37"></span>5.37<br>[![Figura 5.74 del libro](img/cap05/fig-5-74.png){ width="160" style="max-width: none" loading="lazy" }](img/cap05/fig-5-74.png) | vo = −3 V | vo = −30k(1/10k + 2/20k − 3/30k); la fuente de 3 V tiene el + del lado de tierra. |
| <span id="p5-38"></span>5.38<br>[![Figura 5.75 del libro](img/cap05/fig-5-75.png){ width="160" style="max-width: none" loading="lazy" }](img/cap05/fig-5-75.png) | vo = −120 mV | vo = −50k·Σ vk/Rk, con el signo de cada fuente según su polaridad. |
| <span id="p5-39"></span>5.39<br>[![Figura 5.76 del libro](img/cap05/fig-5-76.png){ width="160" style="max-width: none" loading="lazy" }](img/cap05/fig-5-76.png) | v2 = 3 V | vo = −(5·2 + 2.5v2 − 1) = −16.5 → v2. |
| <span id="p5-40"></span>5.40<br>[![Figura 5.77 del libro](img/cap05/fig-5-77.png){ width="160" style="max-width: none" loading="lazy" }](img/cap05/fig-5-77.png) | vo = $\left(1+\dfrac{R_1}{R_2}\right)\dfrac{v_1+v_2+v_3}{3}$ | Millman en la entrada no inversora: vp es el promedio; no inversor con R1 arriba y R2 abajo. |
| <span id="p5-41"></span>5.41 | R entrada = 40 kΩ; Rf = 10 kΩ; vo con 1, 2, 3, 4 V = −2.5 V | Sumador inversor con Rf/Ri = 1/4: cuatro entradas de 40 kΩ. |
| <span id="p5-42"></span>5.42 | Rf = 10 kΩ | Rf/R = 1/3. |
| <span id="p5-43"></span>5.43 | Rf = 3 kΩ | Rf/R = 1/4. |
| <span id="p5-44"></span>5.44<br>[![Figura 5.78 del libro](img/cap05/fig-5-78.png){ width="160" style="max-width: none" loading="lazy" }](img/cap05/fig-5-78.png) | vo = $\dfrac{R_3+R_4}{R_3(R_1+R_2)}(R_2v_1+R_1v_2)$ | vp = (R2v1 + R1v2)/(R1 + R2) (Millman, no entra corriente); vo = (1 + R4/R3)vp. |
| <span id="p5-45"></span>5.45 | circuito = v1 directo a la entrada no inversora; v2 por 10 kΩ a la inversora; 20 kΩ de realimentación; vo con v1 = v2 = 1 V = 1 V | vo = (1 + 20/10)v1 − (20/10)v2 = 3v1 − 2v2. *Nota: Hay otros diseños válidos (por ejemplo, un sumador de dos etapas).* |
| <span id="p5-46"></span>5.46 | etapa 1 = inversor de v2 con 10 kΩ y 10 kΩ: va = −v2; etapa 2 = sumador inversor con Rf = 10 kΩ; v1 por 30 kΩ, va por 30 kΩ y v3 por 20 kΩ | vo = −(v1/3 + va/3 + v3/2) = −[(v1 − v2)/3 + v3/2]. *Nota: Diseño posible, comprobado en la prueba; hay otros.* |

## Sección 5.7

| Problema | Respuesta | Método |
|---|---|---|
| <span id="p5-47"></span>5.47<br>[![Figura 5.79 del libro](img/cap05/fig-5-79.png){ width="160" style="max-width: none" loading="lazy" }](img/cap05/fig-5-79.png) | vo = 14.09 V | vp = 2·20/22 V; vo = (1 + 30/2)vp − (30/2)v1. |
| <span id="p5-48"></span>5.48<br>[![Figura 5.80 del libro](img/cap05/fig-5-80.png){ width="160" style="max-width: none" loading="lazy" }](img/cap05/fig-5-80.png) | vo = −3.343 mV | Análisis nodal del conjunto: los 20 kΩ cargan el puente, así que no valen sus tensiones en vacío. |
| <span id="p5-49"></span>5.49 | R1 = R3 = 3.333 kΩ; R2 = R4 = 6.667 kΩ; Rent en modo común = 10 kΩ; con R1 = 10 kΩ: R1 = R3 = 10 kΩ; con R1 = 10 kΩ: R2 = R4 = 20 kΩ | Ganancia R2/R1 = 2; con v1 = v2 cada entrada ve R1 + R2 = 10 kΩ. *Nota: Se toma la resistencia que ve cada fuente cuando las dos entradas valen lo mismo. Si se lee como la resistencia R1 de cada entrada, R1 = R3 = 10 kΩ y R2 = R4 = 20 kΩ, con la misma ganancia.* |
| <span id="p5-50"></span>5.50 | a) = amplificador de diferencia con R1 = R3 = 10 kΩ y R2 = R4 = 20 kΩ; b) = inversor de v2 (10 kΩ, 10 kΩ) y sumador inversor con v1 y −v2 por 10 kΩ y Rf = 20 kΩ | a) vo = (R2/R1)(v2 − v1); b) vo = −2(v1 − v2) = 2(v2 − v1). *Nota: Diseño posible, comprobado en la prueba; hay otros.* |
| <span id="p5-51"></span>5.51 | etapa 1 = inversor de v1 con 10 kΩ y 10 kΩ: va = −v1; etapa 2 = sumador inversor con va y v2 por 10 kΩ y Rf = 10 kΩ | vo = −(va + v2) = v1 − v2. *Nota: Diseño posible, comprobado en la prueba; hay otros.* |
| <span id="p5-52"></span>5.52 | etapa 1 = sumador inversor con Rf = 40 Ω; v1 por 20 Ω y v2 por 10 Ω: va = −(2v1 + 4v2); etapa 2 = sumador inversor con Rf = 50 Ω; va por 50 Ω, v3 por 10 Ω y v4 por 50 Ω | vo = −(va + 5v3 + v4) = 2v1 + 4v2 − 5v3 − v4. *Nota: Diseño posible, comprobado en la prueba; hay otros.* |
| <span id="p5-53"></span>5.53<br>[![Figura 5.81 del libro](img/cap05/fig-5-81.png){ width="160" style="max-width: none" loading="lazy" }](img/cap05/fig-5-81.png) | a) vo/vi = $\dfrac{R_2}{R_1}$; b) vo/vi = $\dfrac{R_2}{R_1}\,\dfrac{1}{1+R_1/(2R_G)}$; c) vo/vi = $-\dfrac{R_2}{R_1}\left(1+\dfrac{R_2}{2R_G}\right)$ | a) diferencia con vn = vp; b) Thevenin de cada mitad de entrada con RG/2 al punto medio (simetría); c) LCK en los puntos medios de R2 y en las entradas. *Nota: En c) la figura pone el + de vi en la entrada que va a la entrada inversora, por eso sale el signo menos; con vi medida al revés (como en a y b) vale la expresión positiva.* |

## Sección 5.8

| Problema | Respuesta | Método |
|---|---|---|
| <span id="p5-54"></span>5.54<br>[![Figura 5.82 del libro](img/cap05/fig-5-82.png){ width="160" style="max-width: none" loading="lazy" }](img/cap05/fig-5-82.png) | vo/vs = −0.6667 | vo = 2vo1 y LCK en n1: vs + vo1 + vo = 0 (todas por R). |
| <span id="p5-55"></span>5.55 | A1 = A2 = 7.956; A3 = 1.989; A1 = A2 = 18.01 dB; A3 = 5.973 dB | A³/4 = 10^(42/20). |
| <span id="p5-56"></span>5.56<br>[![Figura 5.83 del libro](img/cap05/fig-5-83.png){ width="160" style="max-width: none" loading="lazy" }](img/cap05/fig-5-83.png) | vo/vi = 20 | Producto de las ganancias: (−10)(−2). |
| <span id="p5-57"></span>5.57<br>[![Figura 5.84 del libro](img/cap05/fig-5-84.png){ width="160" style="max-width: none" loading="lazy" }](img/cap05/fig-5-84.png) | vo = $6v_{s1}-6v_{s2}$ | vo1 = −2vs1; vo2 = −(vo1 + 2vs2); vo = 3vo2. |
| <span id="p5-58"></span>5.58<br>[![Figura 5.85 del libro](img/cap05/fig-5-85.png){ width="160" style="max-width: none" loading="lazy" }](img/cap05/fig-5-85.png) | io = 0.6848 mA | El 5 kΩ carga el nodo A: LCK en A (vA = 0.6/1.533 V); vo = −10k(vA/2k + vA/5k); io = −vo/4k. |
| <span id="p5-59"></span>5.59<br>[![Figura 5.86 del libro](img/cap05/fig-5-86.png){ width="160" style="max-width: none" loading="lazy" }](img/cap05/fig-5-86.png) | vo/vs = −12 | Producto de las ganancias: 3 · (−4). |
| <span id="p5-60"></span>5.60<br>[![Figura 5.87 del libro](img/cap05/fig-5-87.png){ width="160" style="max-width: none" loading="lazy" }](img/cap05/fig-5-87.png) | vo/vi = −0.6 | vo = 1.2vo1 y LCK en n1: vi/5k + vo1/10k + vo/4k = 0. |
| <span id="p5-61"></span>5.61<br>[![Figura 5.88 del libro](img/cap05/fig-5-88.png){ width="160" style="max-width: none" loading="lazy" }](img/cap05/fig-5-88.png) | vo = 2.4 V | vo1 = −0.8 V; vo = −40k(vo1/20k − 0.2/10k). |
| <span id="p5-62"></span>5.62<br>[![Figura 5.89 del libro](img/cap05/fig-5-89.png){ width="160" style="max-width: none" loading="lazy" }](img/cap05/fig-5-89.png) | vo/vi = $-\dfrac{R_2R_4R_f}{R_1\left[(R_3+R_4)R_f+R_2R_4\right]}$ | vo = vo1·R4/(R3 + R4); LCK en n1: vi/R1 + vo1/R2 + vo/Rf = 0. |
| <span id="p5-63"></span>5.63<br>[![Figura 5.90 del libro](img/cap05/fig-5-90.png){ width="160" style="max-width: none" loading="lazy" }](img/cap05/fig-5-90.png) | vo/vi = $\dfrac{R_3R_4(R_2R_6-R_1R_5)}{R_1R_6(R_3R_5-R_2R_4)}$ | LCK en las entradas inversoras (a 0 V): vi/R1 + vo1/R2 + vo/R3 = 0 y vo1/R5 + vi/R6 + vo/R4 = 0. |
| <span id="p5-64"></span>5.64<br>[![Figura 5.91 del libro](img/cap05/fig-5-91.png){ width="160" style="max-width: none" loading="lazy" }](img/cap05/fig-5-91.png) | vo/vs = $\dfrac{G_1-G_2}{G_3-G_4}$ | LCK en las entradas inversoras: G1vs + Gvo1 + G4vo = 0 y Gvo1 + G2vs + G3vo = 0; se restan. |
| <span id="p5-65"></span>5.65<br>[![Figura 5.92 del libro](img/cap05/fig-5-92.png){ width="160" style="max-width: none" loading="lazy" }](img/cap05/fig-5-92.png) | vo = −21.6 mV | Producto de ganancias: 1 · (−3) · 1.2. |
| <span id="p5-66"></span>5.66<br>[![Figura 5.93 del libro](img/cap05/fig-5-93.png){ width="160" style="max-width: none" loading="lazy" }](img/cap05/fig-5-93.png) | vo = −4 V | vo1 = −8 V; vo = −100k(6/25k − 8/20k + 2/10k). *Nota: El cable del 25 kΩ cruza la entrada del sumador sin puente: se toma como un nodo.* |
| <span id="p5-67"></span>5.67<br>[![Figura 5.94 del libro](img/cap05/fig-5-94.png){ width="160" style="max-width: none" loading="lazy" }](img/cap05/fig-5-94.png) | vo = 2.4 V | vo1 = −1.6 V; vo = −80k(vo1/40k + 0.2/20k). |
| <span id="p5-68"></span>5.68<br>[![Figura 5.95 del libro](img/cap05/fig-5-95.png){ width="160" style="max-width: none" loading="lazy" }](img/cap05/fig-5-95.png) | vo = −120 mV | Producto de ganancias: (−3) · 4 · 10 mV. |
| <span id="p5-69"></span>5.69<br>[![Figura 5.95 del libro](img/cap05/fig-5-95.png){ width="160" style="max-width: none" loading="lazy" }](img/cap05/fig-5-95.png) | vo = −17.14 mV | vo = 4vo1 y LCK en n1: 10 mV/5k + vo1/15k + vo/10k = 0. *Nota: El cable de Rf cruza la salida sin puente: se toma unido a ella.* |
| <span id="p5-70"></span>5.70<br>[![Figura 5.96 del libro](img/cap05/fig-5-96.png){ width="160" style="max-width: none" loading="lazy" }](img/cap05/fig-5-96.png) | vo = 12 V | voA = −9 V, voB = −14 V; C: vp = −2 V y vo = 3vp − 2voA. |
| <span id="p5-71"></span>5.71<br>[![Figura 5.97 del libro](img/cap05/fig-5-97.png){ width="160" style="max-width: none" loading="lazy" }](img/cap05/fig-5-97.png) | vo = 10 V | vo1 = −8 V, vo2 = 3(1 + 50/30) = 8 V; vo = −100k(vo1/40k + vo2/80k). |
| <span id="p5-72"></span>5.72<br>[![Figura 5.98 del libro](img/cap05/fig-5-98.png){ width="160" style="max-width: none" loading="lazy" }](img/cap05/fig-5-98.png) | vL = −1 V | vL = −(250/100) · 0.4 V. |
| <span id="p5-73"></span>5.73<br>[![Figura 5.99 del libro](img/cap05/fig-5-99.png){ width="160" style="max-width: none" loading="lazy" }](img/cap05/fig-5-99.png) | vL = 10.8 V | vL = (1 + 50/10) · 1.8 V; el seguidor no cambia la tensión. |
| <span id="p5-74"></span>5.74<br>[![Figura 5.100 del libro](img/cap05/fig-5-100.png){ width="160" style="max-width: none" loading="lazy" }](img/cap05/fig-5-100.png) | io = 0.1 mA | vo1 = −6 V, vo2 = −8 V; io = (vo1 − vo2)/20k. |

## Sección 5.9

| Problema | Respuesta | Método |
|---|---|---|
| <span id="p5-75"></span>5.75 | vo/vs = −2; vo = −4 V; i = 0.2 mA; desvío del ideal = −30.17 ppm | Modelo lineal del amplificador (Ri, Ro, A·vd) y análisis nodal; i va de la entrada inversora a la salida por 20 kΩ. *Nota: ngspice no trae el macromodelo del LM324: se usa un modelo lineal con A = 10⁵ (100 V/mV, típica de la hoja de datos), Ri = 2 MΩ y Ro = 50 Ω; las cifras casi no dependen de Ri y Ro. El libro pide PSpice; se usa ngspice: la prueba simula la netlist problema-5-75.cir.* |
| <span id="p5-76"></span>5.76<br>[![Figura 5.58 del libro](img/cap05/fig-5-58.png){ width="160" style="max-width: none" loading="lazy" }](img/cap05/fig-5-58.png) | io = −0.375 mA; desvío del ideal = −12.92 ppm | Modelo del 741 (A = 2×10⁵, Ri = 2 MΩ, Ro = 50 Ω); io es la corriente por Ro hacia la salida. *Nota: El libro pide PSpice; se usa ngspice: la prueba simula la netlist problema-5-76.cir.* |
| <span id="p5-77"></span>5.77<br>[![Figura 5.80 del libro](img/cap05/fig-5-80.png){ width="160" style="max-width: none" loading="lazy" }](img/cap05/fig-5-80.png) | vo = −3.343 mV; desvío del ideal = −40.08 ppm | Análisis nodal con el modelo lineal del amplificador. *Nota: ngspice no trae el macromodelo del LM324: se usa un modelo lineal con A = 10⁵ (100 V/mV, típica de la hoja de datos), Ri = 2 MΩ y Ro = 50 Ω; las cifras casi no dependen de Ri y Ro. El libro pide PSpice; se usa ngspice: la prueba simula la netlist problema-5-77.cir.* |
| <span id="p5-78"></span>5.78<br>[![Figura 5.101 del libro](img/cap05/fig-5-101.png){ width="160" style="max-width: none" loading="lazy" }](img/cap05/fig-5-101.png) | vo = 0.6667 V | vo1 = 3 V; LCK en n2 (a 2 V): (3 − 2)/30k = (2 − vo)/40k. *Nota: El libro pide PSpice; se usa ngspice: la prueba simula la netlist problema-5-78.cir.* |
| <span id="p5-79"></span>5.79<br>[![Figura 5.102 del libro](img/cap05/fig-5-102.png){ width="160" style="max-width: none" loading="lazy" }](img/cap05/fig-5-102.png) | vo = −5 V | vX = vp1 = 5/3 V; LCK en X da vY = 2 V; el inversor de salida da vo = −vY/0.4. *Nota: El lazo pasa por dos inversiones y llega a la entrada inversora: la realimentación total es positiva, así que el punto hallado es inestable en un circuito real: un amplificador real se va a la saturación negativa, cerca de −15 V con alimentación de ±15 V. El libro pide PSpice; se usa ngspice: la prueba simula la netlist problema-5-79.cir.* |
| <span id="p5-80"></span>5.80 | vo = 2.4 V | Análisis nodal con amplificadores ideales. *Nota: El libro pide PSpice; se usa ngspice: la prueba simula la netlist problema-5-80.cir.* |
| <span id="p5-81"></span>5.81 | vo = 350 mV; io = 25 µA; desvío de vo respecto del ideal = −85.4 ppm | Análisis nodal con el modelo lineal; con amplificadores ideales sería vo = 5 · 3.5 · 20 mV. *Nota: ngspice no trae el macromodelo del LM324: se usa un modelo lineal con A = 10⁵ (100 V/mV, típica de la hoja de datos), Ri = 2 MΩ y Ro = 50 Ω; las cifras casi no dependen de Ri y Ro. El libro pide PSpice; se usa ngspice: la prueba simula la netlist problema-5-81.cir.* |

## Sección 5.10

| Problema | Respuesta | Método |
|---|---|---|
| <span id="p5-82"></span>5.82 | bit menos significativo = 0.25 V; pesos del MSB al LSB = 4, 2, 1, 0.5, 0.25 V | La salida máxima corresponde a 11111 = 31 escalones: 7.75/31 por escalón. |
| <span id="p5-83"></span>5.83 | diseño = sumador inversor con Rf = 10 kΩ y entradas de 10, 20, 40, 80, 160 y 320 kΩ; bits de 0 o 1 V; a) palabra V1…V6 = 100110; b) −Vo = 0.8438 V; c) −Vo máx = 1.969 V | −Vo = V1 + V2/2 + V3/4 + V4/8 + V5/16 + V6/32. *Nota: Con otra escala (otro Rf o bits de otra tensión) cambian las palabras y los valores.* |
| <span id="p5-84"></span>5.84<br>[![Figura 5.103 del libro](img/cap05/fig-5-103.png){ width="160" style="max-width: none" loading="lazy" }](img/cap05/fig-5-103.png) | a) −Vo (figura) = $\dfrac{R_f}{R}\left(\dfrac{V_1}{2}+\dfrac{21V_2}{85}+\dfrac{10V_3}{85}+\dfrac{4V_4}{85}\right)$; b) −Vo 1011, figura = 0.7976 V; b) −Vo 0101, figura = 0.3529 V; b) −Vo 1011, con 2R al final = 0.825 V; b) −Vo 0101, con 2R al final = 0.375 V | Superposición: cada bit por separado, con la entrada inversora a 0 V; reducción serie-paralelo de la escalera. *Nota: La fórmula de pesos 1/2, 1/4, 1/8, 1/16 sólo vale si el último resistor a tierra es 2R; con el R de la figura los pesos son los de a). La palabra de b) se imprime con seis bits [0101]: se toma la de cuatro.* |
| <span id="p5-85"></span>5.85<br>[![Figura 5.104 del libro](img/cap05/fig-5-104.png){ width="160" style="max-width: none" loading="lazy" }](img/cap05/fig-5-104.png) | R = 160 kΩ | vo² /10k = 10 mW da vo = 10 V; 1 + R/40k = 5. |
| <span id="p5-86"></span>5.86 | a) vo = −3.2 V; b) vo = 1.8 V | vo = 200(v2 − v1). |
| <span id="p5-87"></span>5.87<br>[![Figura 5.105 del libro](img/cap05/fig-5-105.png){ width="160" style="max-width: none" loading="lazy" }](img/cap05/fig-5-105.png) | vo = $\left(1+\dfrac{R_4}{R_3}\right)v_2-\dfrac{R_4}{R_3}\left(1+\dfrac{R_2}{R_1}\right)v_1$; como restador = $\dfrac{R_4}{R_3}=\dfrac{R_1}{R_2}$, que da $v_o=\left(1+\dfrac{R_1}{R_2}\right)(v_2-v_1)$ | vo1 = (1 + R2/R1)v1; la segunda etapa es un amplificador de diferencia con vp = v2. |
| <span id="p5-88"></span>5.88<br>[![Figura 5.106 del libro](img/cap05/fig-5-106.png){ width="160" style="max-width: none" loading="lazy" }](img/cap05/fig-5-106.png) | vo/vi = 14.67 | Las entradas no cargan el puente: vT = 0.6vi, vB = (2/3)vi; vo = (500/25)(1 + 2·10/2)(vB − vT). |

## Mayor extensión

| Problema | Respuesta | Método |
|---|---|---|
| <span id="p5-89"></span>5.89 | etapa 1 = inversor de vs con 10 kΩ y 120 kΩ: va = −12vs; etapa 2 = sumador inversor con Rf = 10 kΩ; va por 10 kΩ y la batería de 6 V por 6 kΩ | vo = −(va + 10/6 · 6) = 12vs − 10. *Nota: Diseño posible, comprobado en la prueba; hay otros.* |
| <span id="p5-90"></span>5.90<br>[![Figura 5.107 del libro](img/cap05/fig-5-107.png){ width="160" style="max-width: none" loading="lazy" }](img/cap05/fig-5-107.png) | io/is = 5 | vA = vB; LCK en B (vo = 3vB) y en A: is = vB/5k − 2vB/20k. |
| <span id="p5-91"></span>5.91<br>[![Figura 5.108 del libro](img/cap05/fig-5-108.png){ width="160" style="max-width: none" loading="lazy" }](img/cap05/fig-5-108.png) | io/is = 9 | vo = vA; LCK en A y en C: io = is(1 + R1/R2). |
| <span id="p5-92"></span>5.92<br>[![Figura 5.109 del libro](img/cap05/fig-5-109.png){ width="160" style="max-width: none" loading="lazy" }](img/cap05/fig-5-109.png) | vo/vi = 5.5 | vo = vo1 − vo2 = 3vi − (−2.5vi); RL no influye. |
| <span id="p5-93"></span>5.93<br>[![Figura 5.110 del libro](img/cap05/fig-5-110.png){ width="160" style="max-width: none" loading="lazy" }](img/cap05/fig-5-110.png) | A = $-\dfrac{1}{R_2}$ S; iL en general = $\dfrac{R_3v_i/R_1}{R_L\left(R_3/R_1-R_4/R_2\right)-R_4}$ | vn = vB = iL·RL; LCK en la entrada inversora y en B. iL no depende de RL si R3/R1 = R4/R2, y entonces iL = −vi/R2. *Nota: La condición que anula RL es R1R4 = R2R3; la impresa, R1R2 = R3R4, no la anula salvo que además R2 = R4. Se da A con la condición correcta.* |
