# Respuestas del capítulo 5: Amplificadores operacionales

Respuestas de todos los problemas de fin de capítulo, calculadas con las soluciones de
`src/cap05/soluciones_cap05.py` y verificadas por sus pruebas.
No provienen del apéndice de respuestas del libro.
Las magnitudes van en unidades del SI.

## Sección 5.2

<div class="problema" id="p5-1" markdown>

[![Figura 5.43 del libro](img/cap05/fig-5-43.png){ align=right width="160" loading="lazy" }](img/cap05/fig-5-43.png)

**5.1** — a) Ri = 1.5 MΩ; b) Ro = 60 Ω; c) A = 98.06 dB

Ri y Ro se leen del modelo; la ganancia en decibeles es 20·log10(A).

</div>

<div class="problema" id="p5-2" markdown>

**5.2** — vo = 1 V

vo = A(v2 − v1), con v2 la entrada no inversora.

</div>

<div class="problema" id="p5-3" markdown>

**5.3** — vo = 10 V

vo = A(v2 − v1) = 2×10⁵ · 50 µV. *Nota: Se supone que la alimentación permite 10 V a la salida (el problema no da los rieles).*

</div>

<div class="problema" id="p5-4" markdown>

**5.4** — v1 = 1.002 mV

De vo = A(v2 − v1): v1 = v2 − vo/A.

</div>

<div class="problema" id="p5-5" markdown>

[![Figura 5.44 del libro](img/cap05/fig-5-44.png){ align=right width="160" loading="lazy" }](img/cap05/fig-5-44.png)

**5.5** — vo/vi = 1; desvío del ideal = −10 ppm

Modelo con Ri, Ro y A·vd; LCK en la salida (con vi = 1 V): vo/vi = (A + Ro/Ri)/(1 + A + Ro/Ri).

</div>

<div class="problema" id="p5-6" markdown>

[![Figura 5.45 del libro](img/cap05/fig-5-45.png){ align=right width="160" loading="lazy" }](img/cap05/fig-5-45.png)

**5.6** — vo = −1 mV; desvío del ideal = −5 ppm

Modelo del 741: LCK en la entrada inversora y en la salida, con vn = vo + 1 mV. *Nota: Con el modelo ideal sale vo = −1 mV; A, Ri y Ro lo corrigen en la sexta cifra.*

</div>

<div class="problema" id="p5-7" markdown>

[![Figura 5.46 del libro](img/cap05/fig-5-46.png){ align=right width="160" loading="lazy" }](img/cap05/fig-5-46.png)

**5.7** — vd = 0.1001 µV; vd = v2 − v1 = −0.1001 µV; vo = −9.999 mV

Modelo con Ri, Ro y A·vd: LCK en la entrada inversora y en la salida. *Nota: vd se da con la polaridad de la figura (+ en la entrada inversora), opuesta a la del modelo; con la definición del capítulo, vd = v2 − v1 (no inversora menos inversora), tiene el signo opuesto.*

</div>

## Sección 5.3

<div class="problema" id="p5-8" markdown>

[![Figura 5.47 del libro](img/cap05/fig-5-47.png){ align=right width="160" loading="lazy" }](img/cap05/fig-5-47.png)

**5.8** — a) vo = −2 V; b) vo = −1 V

a) vn = 0 y la corriente pasa toda por 2 kΩ; b) vn = 1 V y por 10 kΩ no circula corriente.

</div>

<div class="problema" id="p5-9" markdown>

[![Figura 5.48 del libro](img/cap05/fig-5-48.png){ align=right width="160" loading="lazy" }](img/cap05/fig-5-48.png)

**5.9** — a) vo = 2 V; b) vo = 2 V

vn = vp; a) LCK en la entrada inversora; b) LTK en la fuente de 1 V.

</div>

<div class="problema" id="p5-10" markdown>

[![Figura 5.49 del libro](img/cap05/fig-5-49.png){ align=right width="160" loading="lazy" }](img/cap05/fig-5-49.png)

**5.10** — vo/vs = 2

No inversor: por 20 kΩ no circula corriente; vo/vs = 1 + 10k/10k.

</div>

<div class="problema" id="p5-11" markdown>

[![Figura 5.50 del libro](img/cap05/fig-5-50.png){ align=right width="160" loading="lazy" }](img/cap05/fig-5-50.png)

**5.11** — vo = −2 V; io = −1 mA

vp = 2 V por divisor; LCK en n; io = vo/4k + (vo − vn)/8k.

</div>

<div class="problema" id="p5-12" markdown>

[![Figura 5.51 del libro](img/cap05/fig-5-51.png){ align=right width="160" loading="lazy" }](img/cap05/fig-5-51.png)

**5.12** — vo/vs = −5

Inversor (por 10 kΩ no circula corriente, vp = 0): −25k/5k.

</div>

<div class="problema" id="p5-13" markdown>

[![Figura 5.52 del libro](img/cap05/fig-5-52.png){ align=right width="160" loading="lazy" }](img/cap05/fig-5-52.png)

**5.13** — vo = 2.7 V; io = 0.288 mA

vp = 0.9 V; no inversor de ganancia 3; io = vo/10k + (vo − vn)/100k.

</div>

<div class="problema" id="p5-14" markdown>

[![Figura 5.53 del libro](img/cap05/fig-5-53.png){ align=right width="160" loading="lazy" }](img/cap05/fig-5-53.png)

**5.14** — vo = −2.5 V

vn = 0; LCK en A y en n: vA = 5 V y vo = −vA/2. *Nota: El cable de la fuente cruza el del 5 kΩ sin el puente que la figura 5.71 usa para los cruces sin unión: se toma como un nodo.*

</div>

## Sección 5.4

<div class="problema" id="p5-15" markdown>

[![Figura 5.54 del libro](img/cap05/fig-5-54.png){ align=right width="160" loading="lazy" }](img/cap05/fig-5-54.png)

**5.15** — a) vo/is = $-\left(R_1+R_3+\dfrac{R_1R_3}{R_2}\right)$; b) vo/is = −92 kΩ

vn = 0: is pasa por R1, vT = −is·R1; LCK en T da la corriente de R3.

</div>

<div class="problema" id="p5-16" markdown>

[![Figura 5.55 del libro](img/cap05/fig-5-55.png){ align=right width="160" loading="lazy" }](img/cap05/fig-5-55.png)

**5.16** — ix = −14.29 µA; iy = 85.71 µA

vp = 0.8vo = vn; LCK en n da vo = 1/1.4 V; iy suma las corrientes de 10 kΩ y de 2 kΩ + 8 kΩ.

</div>

<div class="problema" id="p5-17" markdown>

[![Figura 5.56 del libro](img/cap05/fig-5-56.png){ align=right width="160" loading="lazy" }](img/cap05/fig-5-56.png)

**5.17** — a) vo/vi = −2.4; b) vo/vi = −16; c) vo/vi = −400

Inversor: vo/vi = −Rf/5k; la carga de 10 kΩ no influye.

</div>

<div class="problema" id="p5-18" markdown>

[![Figura 5.57 del libro](img/cap05/fig-5-57.png){ align=right width="160" loading="lazy" }](img/cap05/fig-5-57.png)

**5.18** — VTh = −10 mV; RTh = 12 kΩ; p = 1.953 nW

La salida ideal es una fuente de −10 mV (el 8 kΩ no cambia nada): VTh = vo, RTh = 12 kΩ.

</div>

<div class="problema" id="p5-19" markdown>

[![Figura 5.58 del libro](img/cap05/fig-5-58.png){ align=right width="160" loading="lazy" }](img/cap05/fig-5-58.png)

**5.19** — io = −0.375 mA

vn = 0: LCK en el nodo del divisor (vA = 0.5 V), vo = −10k·vA/4k; io = vo/5k + vo/10k.

</div>

<div class="problema" id="p5-20" markdown>

[![Figura 5.59 del libro](img/cap05/fig-5-59.png){ align=right width="160" loading="lazy" }](img/cap05/fig-5-59.png)

**5.20** — vo = −1.636 V

vn = 0; LCK en n (vo = −vA/2) y en A: 5.5vA = 18.

</div>

<div class="problema" id="p5-21" markdown>

[![Figura 5.60 del libro](img/cap05/fig-5-60.png){ align=right width="160" loading="lazy" }](img/cap05/fig-5-60.png)

**5.21** — vo = −4 V

vn = 1 V; LCK en n: (3 − 1)/4k = (1 − vo)/10k.

</div>

<div class="problema" id="p5-22" markdown>

**5.22** — R1 = 10 kΩ; Rf = 150 kΩ; vo/vs = −15

Inversor: −Rf/R1 = −15; se elige R1 = 10 kΩ y Rf = 150 kΩ. *Nota: Cualquier par con Rf = 15R1 sirve.*

</div>

<div class="problema" id="p5-23" markdown>

[![Figura 5.61 del libro](img/cap05/fig-5-61.png){ align=right width="160" loading="lazy" }](img/cap05/fig-5-61.png)

**5.23** — vo/vs = $-\dfrac{R_f}{R_1}$

vn = vp = 0: R2 queda con 0 V en sus bornes y no influye; la corriente de R1 pasa por Rf.

</div>

<div class="problema" id="p5-24" markdown>

[![Figura 5.62 del libro](img/cap05/fig-5-62.png){ align=right width="160" loading="lazy" }](img/cap05/fig-5-62.png)

**5.24** — k = $\dfrac{R_3}{R_3+R_4}\left(1+\dfrac{R_f}{R_1}+\dfrac{R_f}{R_2}\right)-\dfrac{R_f}{R_2}$

vp = vs·R3/(R3 + R4) por divisor (no entra corriente); LCK en el vértice superior con vn = vp.

</div>

## Sección 5.5

<div class="problema" id="p5-25" markdown>

[![Figura 5.63 del libro](img/cap05/fig-5-63.png){ align=right width="160" loading="lazy" }](img/cap05/fig-5-63.png)

**5.25** — vo = 1.25 V

El seguidor fija 2 V en su salida; divisor 20/(12 + 20).

</div>

<div class="problema" id="p5-26" markdown>

[![Figura 5.64 del libro](img/cap05/fig-5-64.png){ align=right width="160" loading="lazy" }](img/cap05/fig-5-64.png)

**5.26** — io = 0.1 mA

No inversor: vo = 0.4(1 + 2/8) = 0.5 V; io = vo/5k.

</div>

<div class="problema" id="p5-27" markdown>

[![Figura 5.65 del libro](img/cap05/fig-5-65.png){ align=right width="160" loading="lazy" }](img/cap05/fig-5-65.png)

**5.27** — vo = 1.8 V

Divisor a la entrada (v1 = 3 V), seguidor (v2 = v1) y divisor 12/(8 + 12).

</div>

<div class="problema" id="p5-28" markdown>

[![Figura 5.66 del libro](img/cap05/fig-5-66.png){ align=right width="160" loading="lazy" }](img/cap05/fig-5-66.png)

**5.28** — io = 0.12 mA

vo = 0.4(1 + 50/10) = 2.4 V; io = vo/20k.

</div>

<div class="problema" id="p5-29" markdown>

[![Figura 5.67 del libro](img/cap05/fig-5-67.png){ align=right width="160" loading="lazy" }](img/cap05/fig-5-67.png)

**5.29** — vo/vi = $\dfrac{R_2}{R_1}$

vp = vi·R2/(R1 + R2) y vo = vp(1 + R2/R1); el producto se simplifica a R2/R1.

</div>

<div class="problema" id="p5-30" markdown>

[![Figura 5.68 del libro](img/cap05/fig-5-68.png){ align=right width="160" loading="lazy" }](img/cap05/fig-5-68.png)

**5.30** — ix = 10 µA; p = 2 µW

Seguidor: 1.2 V sobre 60k en serie con 30k∥20k = 12k; vx = 0.2 V.

</div>

<div class="problema" id="p5-31" markdown>

[![Figura 5.69 del libro](img/cap05/fig-5-69.png){ align=right width="160" loading="lazy" }](img/cap05/fig-5-69.png)

**5.31** — ix = 0.7273 mA

Seguidor: vo = vB = vA/2; LCK en A: 4 mA = vA(1/3k + 1/12k + 1/24k). *Nota: El cruce de la fuente con la bajada del 3 kΩ se toma como un nodo (como en 5.14).*

</div>

<div class="problema" id="p5-32" markdown>

[![Figura 5.70 del libro](img/cap05/fig-5-70.png){ align=right width="160" loading="lazy" }](img/cap05/fig-5-70.png)

**5.32** — ix = 0.6 µA; vo = 12 mV; p = 2.4 nW

Salida del amplificador 24 mV; divisor 20k/(20k + 60k∥30k) = 1/2.

</div>

<div class="problema" id="p5-33" markdown>

[![Figura 5.71 del libro](img/cap05/fig-5-71.png){ align=right width="160" loading="lazy" }](img/cap05/fig-5-71.png)

**5.33** — ix = −2 mA; p = 12 mW

vp = 4 V; no inversor de ganancia 1.5: vo = 6 V; ix = (vn − vo)/1k. *Nota: ix negativa: la corriente del 1 kΩ va de la salida hacia la entrada inversora.*

</div>

<div class="problema" id="p5-34" markdown>

[![Figura 5.72 del libro](img/cap05/fig-5-72.png){ align=right width="160" loading="lazy" }](img/cap05/fig-5-72.png)

**5.34** — vo = $\left(1+\dfrac{R_4}{R_3}\right)\dfrac{R_2v_1+R_1v_2}{R_1+R_2}$

Millman en la entrada no inversora (no entra corriente) y ganancia del no inversor.

</div>

<div class="problema" id="p5-35" markdown>

**5.35** — R1 = 10 kΩ; Rf = 90 kΩ; vo/vi = 10

No inversor: 1 + Rf/R1 = 10; R1 = 10 kΩ a tierra y Rf = 90 kΩ de la salida a la entrada inversora. *Nota: Cualquier par con Rf = 9R1 sirve.*

</div>

<div class="problema" id="p5-36" markdown>

[![Figura 5.73 del libro](img/cap05/fig-5-73.png){ align=right width="160" loading="lazy" }](img/cap05/fig-5-73.png)

**5.36** — VTh = $\left(1+\dfrac{R_2}{R_1}\right)v_s$; RTh = 0 Ω

VTh es la salida en vacío; con una fuente io en a-b la salida ideal no cambia: RTh = 0.

</div>

## Sección 5.6

<div class="problema" id="p5-37" markdown>

[![Figura 5.74 del libro](img/cap05/fig-5-74.png){ align=right width="160" loading="lazy" }](img/cap05/fig-5-74.png)

**5.37** — vo = −3 V

vo = −30k(1/10k + 2/20k − 3/30k); la fuente de 3 V tiene el + del lado de tierra.

</div>

<div class="problema" id="p5-38" markdown>

[![Figura 5.75 del libro](img/cap05/fig-5-75.png){ align=right width="160" loading="lazy" }](img/cap05/fig-5-75.png)

**5.38** — vo = −120 mV

vo = −50k·Σ vk/Rk, con el signo de cada fuente según su polaridad.

</div>

<div class="problema" id="p5-39" markdown>

[![Figura 5.76 del libro](img/cap05/fig-5-76.png){ align=right width="160" loading="lazy" }](img/cap05/fig-5-76.png)

**5.39** — v2 = 3 V

vo = −(5·2 + 2.5v2 − 1) = −16.5 → v2.

</div>

<div class="problema" id="p5-40" markdown>

[![Figura 5.77 del libro](img/cap05/fig-5-77.png){ align=right width="160" loading="lazy" }](img/cap05/fig-5-77.png)

**5.40** — vo = $\left(1+\dfrac{R_1}{R_2}\right)\dfrac{v_1+v_2+v_3}{3}$

Millman en la entrada no inversora: vp es el promedio; no inversor con R1 arriba y R2 abajo.

</div>

<div class="problema" id="p5-41" markdown>

**5.41** — R entrada = 40 kΩ; Rf = 10 kΩ; vo con 1, 2, 3, 4 V = −2.5 V

Sumador inversor con Rf/Ri = 1/4: cuatro entradas de 40 kΩ.

</div>

<div class="problema" id="p5-42" markdown>

**5.42** — Rf = 10 kΩ

Rf/R = 1/3.

</div>

<div class="problema" id="p5-43" markdown>

**5.43** — Rf = 3 kΩ

Rf/R = 1/4.

</div>

<div class="problema" id="p5-44" markdown>

[![Figura 5.78 del libro](img/cap05/fig-5-78.png){ align=right width="160" loading="lazy" }](img/cap05/fig-5-78.png)

**5.44** — vo = $\dfrac{R_3+R_4}{R_3(R_1+R_2)}(R_2v_1+R_1v_2)$

vp = (R2v1 + R1v2)/(R1 + R2) (Millman, no entra corriente); vo = (1 + R4/R3)vp.

</div>

<div class="problema" id="p5-45" markdown>

**5.45** — circuito = v1 directo a la entrada no inversora; v2 por 10 kΩ a la inversora; 20 kΩ de realimentación; vo con v1 = v2 = 1 V = 1 V

vo = (1 + 20/10)v1 − (20/10)v2 = 3v1 − 2v2. *Nota: Hay otros diseños válidos (por ejemplo, un sumador de dos etapas).*

</div>

<div class="problema" id="p5-46" markdown>

**5.46** — etapa 1 = inversor de v2 con 10 kΩ y 10 kΩ: va = −v2; etapa 2 = sumador inversor con Rf = 10 kΩ; v1 por 30 kΩ, va por 30 kΩ y v3 por 20 kΩ

vo = −(v1/3 + va/3 + v3/2) = −[(v1 − v2)/3 + v3/2]. *Nota: Diseño posible, comprobado en la prueba; hay otros.*

</div>

## Sección 5.7

<div class="problema" id="p5-47" markdown>

[![Figura 5.79 del libro](img/cap05/fig-5-79.png){ align=right width="160" loading="lazy" }](img/cap05/fig-5-79.png)

**5.47** — vo = 14.09 V

vp = 2·20/22 V; vo = (1 + 30/2)vp − (30/2)v1.

</div>

<div class="problema" id="p5-48" markdown>

[![Figura 5.80 del libro](img/cap05/fig-5-80.png){ align=right width="160" loading="lazy" }](img/cap05/fig-5-80.png)

**5.48** — vo = −3.343 mV

Análisis nodal del conjunto: los 20 kΩ cargan el puente, así que no valen sus tensiones en vacío.

</div>

<div class="problema" id="p5-49" markdown>

**5.49** — R1 = R3 = 3.333 kΩ; R2 = R4 = 6.667 kΩ; Rent en modo común = 10 kΩ; con R1 = 10 kΩ: R1 = R3 = 10 kΩ; con R1 = 10 kΩ: R2 = R4 = 20 kΩ

Ganancia R2/R1 = 2; con v1 = v2 cada entrada ve R1 + R2 = 10 kΩ. *Nota: Se toma la resistencia que ve cada fuente cuando las dos entradas valen lo mismo. Si se lee como la resistencia R1 de cada entrada, R1 = R3 = 10 kΩ y R2 = R4 = 20 kΩ, con la misma ganancia.*

</div>

<div class="problema" id="p5-50" markdown>

**5.50** — a) = amplificador de diferencia con R1 = R3 = 10 kΩ y R2 = R4 = 20 kΩ; b) = inversor de v2 (10 kΩ, 10 kΩ) y sumador inversor con v1 y −v2 por 10 kΩ y Rf = 20 kΩ

a) vo = (R2/R1)(v2 − v1); b) vo = −2(v1 − v2) = 2(v2 − v1). *Nota: Diseño posible, comprobado en la prueba; hay otros.*

</div>

<div class="problema" id="p5-51" markdown>

**5.51** — etapa 1 = inversor de v1 con 10 kΩ y 10 kΩ: va = −v1; etapa 2 = sumador inversor con va y v2 por 10 kΩ y Rf = 10 kΩ

vo = −(va + v2) = v1 − v2. *Nota: Diseño posible, comprobado en la prueba; hay otros.*

</div>

<div class="problema" id="p5-52" markdown>

**5.52** — etapa 1 = sumador inversor con Rf = 40 Ω; v1 por 20 Ω y v2 por 10 Ω: va = −(2v1 + 4v2); etapa 2 = sumador inversor con Rf = 50 Ω; va por 50 Ω, v3 por 10 Ω y v4 por 50 Ω

vo = −(va + 5v3 + v4) = 2v1 + 4v2 − 5v3 − v4. *Nota: Diseño posible, comprobado en la prueba; hay otros.*

</div>

<div class="problema" id="p5-53" markdown>

[![Figura 5.81 del libro](img/cap05/fig-5-81.png){ align=right width="160" loading="lazy" }](img/cap05/fig-5-81.png)

**5.53** — a) vo/vi = $\dfrac{R_2}{R_1}$; b) vo/vi = $\dfrac{R_2}{R_1}\,\dfrac{1}{1+R_1/(2R_G)}$; c) vo/vi = $-\dfrac{R_2}{R_1}\left(1+\dfrac{R_2}{2R_G}\right)$

a) diferencia con vn = vp; b) Thevenin de cada mitad de entrada con RG/2 al punto medio (simetría); c) LCK en los puntos medios de R2 y en las entradas. *Nota: En c) la figura pone el + de vi en la entrada que va a la entrada inversora, por eso sale el signo menos; con vi medida al revés (como en a y b) vale la expresión positiva.*

</div>

## Sección 5.8

<div class="problema" id="p5-54" markdown>

[![Figura 5.82 del libro](img/cap05/fig-5-82.png){ align=right width="160" loading="lazy" }](img/cap05/fig-5-82.png)

**5.54** — vo/vs = −0.6667

vo = 2vo1 y LCK en n1: vs + vo1 + vo = 0 (todas por R).

</div>

<div class="problema" id="p5-55" markdown>

**5.55** — A1 = A2 = 7.956; A3 = 1.989; A1 = A2 = 18.01 dB; A3 = 5.973 dB

A³/4 = 10^(42/20).

</div>

<div class="problema" id="p5-56" markdown>

[![Figura 5.83 del libro](img/cap05/fig-5-83.png){ align=right width="160" loading="lazy" }](img/cap05/fig-5-83.png)

**5.56** — vo/vi = 20

Producto de las ganancias: (−10)(−2).

</div>

<div class="problema" id="p5-57" markdown>

[![Figura 5.84 del libro](img/cap05/fig-5-84.png){ align=right width="160" loading="lazy" }](img/cap05/fig-5-84.png)

**5.57** — vo = $6v_{s1}-6v_{s2}$

vo1 = −2vs1; vo2 = −(vo1 + 2vs2); vo = 3vo2.

</div>

<div class="problema" id="p5-58" markdown>

[![Figura 5.85 del libro](img/cap05/fig-5-85.png){ align=right width="160" loading="lazy" }](img/cap05/fig-5-85.png)

**5.58** — io = 0.6848 mA

El 5 kΩ carga el nodo A: LCK en A (vA = 0.6/1.533 V); vo = −10k(vA/2k + vA/5k); io = −vo/4k.

</div>

<div class="problema" id="p5-59" markdown>

[![Figura 5.86 del libro](img/cap05/fig-5-86.png){ align=right width="160" loading="lazy" }](img/cap05/fig-5-86.png)

**5.59** — vo/vs = −12

Producto de las ganancias: 3 · (−4).

</div>

<div class="problema" id="p5-60" markdown>

[![Figura 5.87 del libro](img/cap05/fig-5-87.png){ align=right width="160" loading="lazy" }](img/cap05/fig-5-87.png)

**5.60** — vo/vi = −0.6

vo = 1.2vo1 y LCK en n1: vi/5k + vo1/10k + vo/4k = 0.

</div>

<div class="problema" id="p5-61" markdown>

[![Figura 5.88 del libro](img/cap05/fig-5-88.png){ align=right width="160" loading="lazy" }](img/cap05/fig-5-88.png)

**5.61** — vo = 2.4 V

vo1 = −0.8 V; vo = −40k(vo1/20k − 0.2/10k).

</div>

<div class="problema" id="p5-62" markdown>

[![Figura 5.89 del libro](img/cap05/fig-5-89.png){ align=right width="160" loading="lazy" }](img/cap05/fig-5-89.png)

**5.62** — vo/vi = $-\dfrac{R_2R_4R_f}{R_1\left[(R_3+R_4)R_f+R_2R_4\right]}$

vo = vo1·R4/(R3 + R4); LCK en n1: vi/R1 + vo1/R2 + vo/Rf = 0.

</div>

<div class="problema" id="p5-63" markdown>

[![Figura 5.90 del libro](img/cap05/fig-5-90.png){ align=right width="160" loading="lazy" }](img/cap05/fig-5-90.png)

**5.63** — vo/vi = $\dfrac{R_3R_4(R_2R_6-R_1R_5)}{R_1R_6(R_3R_5-R_2R_4)}$

LCK en las entradas inversoras (a 0 V): vi/R1 + vo1/R2 + vo/R3 = 0 y vo1/R5 + vi/R6 + vo/R4 = 0.

</div>

<div class="problema" id="p5-64" markdown>

[![Figura 5.91 del libro](img/cap05/fig-5-91.png){ align=right width="160" loading="lazy" }](img/cap05/fig-5-91.png)

**5.64** — vo/vs = $\dfrac{G_1-G_2}{G_3-G_4}$

LCK en las entradas inversoras: G1vs + Gvo1 + G4vo = 0 y Gvo1 + G2vs + G3vo = 0; se restan.

</div>

<div class="problema" id="p5-65" markdown>

[![Figura 5.92 del libro](img/cap05/fig-5-92.png){ align=right width="160" loading="lazy" }](img/cap05/fig-5-92.png)

**5.65** — vo = −21.6 mV

Producto de ganancias: 1 · (−3) · 1.2.

</div>

<div class="problema" id="p5-66" markdown>

[![Figura 5.93 del libro](img/cap05/fig-5-93.png){ align=right width="160" loading="lazy" }](img/cap05/fig-5-93.png)

**5.66** — vo = −4 V

vo1 = −8 V; vo = −100k(6/25k − 8/20k + 2/10k). *Nota: El cable del 25 kΩ cruza la entrada del sumador sin puente: se toma como un nodo.*

</div>

<div class="problema" id="p5-67" markdown>

[![Figura 5.94 del libro](img/cap05/fig-5-94.png){ align=right width="160" loading="lazy" }](img/cap05/fig-5-94.png)

**5.67** — vo = 2.4 V

vo1 = −1.6 V; vo = −80k(vo1/40k + 0.2/20k).

</div>

<div class="problema" id="p5-68" markdown>

[![Figura 5.95 del libro](img/cap05/fig-5-95.png){ align=right width="160" loading="lazy" }](img/cap05/fig-5-95.png)

**5.68** — vo = −120 mV

Producto de ganancias: (−3) · 4 · 10 mV.

</div>

<div class="problema" id="p5-69" markdown>

[![Figura 5.95 del libro](img/cap05/fig-5-95.png){ align=right width="160" loading="lazy" }](img/cap05/fig-5-95.png)

**5.69** — vo = −17.14 mV

vo = 4vo1 y LCK en n1: 10 mV/5k + vo1/15k + vo/10k = 0. *Nota: El cable de Rf cruza la salida sin puente: se toma unido a ella.*

</div>

<div class="problema" id="p5-70" markdown>

[![Figura 5.96 del libro](img/cap05/fig-5-96.png){ align=right width="160" loading="lazy" }](img/cap05/fig-5-96.png)

**5.70** — vo = 12 V

voA = −9 V, voB = −14 V; C: vp = −2 V y vo = 3vp − 2voA.

</div>

<div class="problema" id="p5-71" markdown>

[![Figura 5.97 del libro](img/cap05/fig-5-97.png){ align=right width="160" loading="lazy" }](img/cap05/fig-5-97.png)

**5.71** — vo = 10 V

vo1 = −8 V, vo2 = 3(1 + 50/30) = 8 V; vo = −100k(vo1/40k + vo2/80k).

</div>

<div class="problema" id="p5-72" markdown>

[![Figura 5.98 del libro](img/cap05/fig-5-98.png){ align=right width="160" loading="lazy" }](img/cap05/fig-5-98.png)

**5.72** — vL = −1 V

vL = −(250/100) · 0.4 V.

</div>

<div class="problema" id="p5-73" markdown>

[![Figura 5.99 del libro](img/cap05/fig-5-99.png){ align=right width="160" loading="lazy" }](img/cap05/fig-5-99.png)

**5.73** — vL = 10.8 V

vL = (1 + 50/10) · 1.8 V; el seguidor no cambia la tensión.

</div>

<div class="problema" id="p5-74" markdown>

[![Figura 5.100 del libro](img/cap05/fig-5-100.png){ align=right width="160" loading="lazy" }](img/cap05/fig-5-100.png)

**5.74** — io = 0.1 mA

vo1 = −6 V, vo2 = −8 V; io = (vo1 − vo2)/20k.

</div>

## Sección 5.9

<div class="problema" id="p5-75" markdown>

**5.75** — vo/vs = −2; vo = −4 V; i = 0.2 mA; desvío del ideal = −30.17 ppm

Modelo lineal del amplificador (Ri, Ro, A·vd) y análisis nodal; i va de la entrada inversora a la salida por 20 kΩ. *Nota: ngspice no trae el macromodelo del LM324: se usa un modelo lineal con A = 10⁵ (100 V/mV, típica de la hoja de datos), Ri = 2 MΩ y Ro = 50 Ω; las cifras casi no dependen de Ri y Ro. El libro pide PSpice; se usa ngspice: la prueba simula la netlist problema-5-75.cir.*

</div>

<div class="problema" id="p5-76" markdown>

[![Figura 5.58 del libro](img/cap05/fig-5-58.png){ align=right width="160" loading="lazy" }](img/cap05/fig-5-58.png)

**5.76** — io = −0.375 mA; desvío del ideal = −12.92 ppm

Modelo del 741 (A = 2×10⁵, Ri = 2 MΩ, Ro = 50 Ω); io es la corriente por Ro hacia la salida. *Nota: El libro pide PSpice; se usa ngspice: la prueba simula la netlist problema-5-76.cir.*

</div>

<div class="problema" id="p5-77" markdown>

[![Figura 5.80 del libro](img/cap05/fig-5-80.png){ align=right width="160" loading="lazy" }](img/cap05/fig-5-80.png)

**5.77** — vo = −3.343 mV; desvío del ideal = −40.08 ppm

Análisis nodal con el modelo lineal del amplificador. *Nota: ngspice no trae el macromodelo del LM324: se usa un modelo lineal con A = 10⁵ (100 V/mV, típica de la hoja de datos), Ri = 2 MΩ y Ro = 50 Ω; las cifras casi no dependen de Ri y Ro. El libro pide PSpice; se usa ngspice: la prueba simula la netlist problema-5-77.cir.*

</div>

<div class="problema" id="p5-78" markdown>

[![Figura 5.101 del libro](img/cap05/fig-5-101.png){ align=right width="160" loading="lazy" }](img/cap05/fig-5-101.png)

**5.78** — vo = 0.6667 V

vo1 = 3 V; LCK en n2 (a 2 V): (3 − 2)/30k = (2 − vo)/40k. *Nota: El libro pide PSpice; se usa ngspice: la prueba simula la netlist problema-5-78.cir.*

</div>

<div class="problema" id="p5-79" markdown>

[![Figura 5.102 del libro](img/cap05/fig-5-102.png){ align=right width="160" loading="lazy" }](img/cap05/fig-5-102.png)

**5.79** — vo = −5 V

vX = vp1 = 5/3 V; LCK en X da vY = 2 V; el inversor de salida da vo = −vY/0.4. *Nota: El lazo pasa por dos inversiones y llega a la entrada inversora: la realimentación total es positiva, así que el punto hallado es inestable en un circuito real: un amplificador real se va a la saturación negativa, cerca de −15 V con alimentación de ±15 V. El libro pide PSpice; se usa ngspice: la prueba simula la netlist problema-5-79.cir.*

</div>

<div class="problema" id="p5-80" markdown>

**5.80** — vo = 2.4 V

Análisis nodal con amplificadores ideales. *Nota: El libro pide PSpice; se usa ngspice: la prueba simula la netlist problema-5-80.cir.*

</div>

<div class="problema" id="p5-81" markdown>

**5.81** — vo = 350 mV; io = 25 µA; desvío de vo respecto del ideal = −85.4 ppm

Análisis nodal con el modelo lineal; con amplificadores ideales sería vo = 5 · 3.5 · 20 mV. *Nota: ngspice no trae el macromodelo del LM324: se usa un modelo lineal con A = 10⁵ (100 V/mV, típica de la hoja de datos), Ri = 2 MΩ y Ro = 50 Ω; las cifras casi no dependen de Ri y Ro. El libro pide PSpice; se usa ngspice: la prueba simula la netlist problema-5-81.cir.*

</div>

## Sección 5.10

<div class="problema" id="p5-82" markdown>

**5.82** — bit menos significativo = 0.25 V; pesos del MSB al LSB = 4, 2, 1, 0.5, 0.25 V

La salida máxima corresponde a 11111 = 31 escalones: 7.75/31 por escalón.

</div>

<div class="problema" id="p5-83" markdown>

**5.83** — diseño = sumador inversor con Rf = 10 kΩ y entradas de 10, 20, 40, 80, 160 y 320 kΩ; bits de 0 o 1 V; a) palabra V1…V6 = 100110; b) −Vo = 0.8438 V; c) −Vo máx = 1.969 V

−Vo = V1 + V2/2 + V3/4 + V4/8 + V5/16 + V6/32. *Nota: Con otra escala (otro Rf o bits de otra tensión) cambian las palabras y los valores.*

</div>

<div class="problema" id="p5-84" markdown>

[![Figura 5.103 del libro](img/cap05/fig-5-103.png){ align=right width="160" loading="lazy" }](img/cap05/fig-5-103.png)

**5.84** — a) −Vo (figura) = $\dfrac{R_f}{R}\left(\dfrac{V_1}{2}+\dfrac{21V_2}{85}+\dfrac{10V_3}{85}+\dfrac{4V_4}{85}\right)$; b) −Vo 1011, figura = 0.7976 V; b) −Vo 0101, figura = 0.3529 V; b) −Vo 1011, con 2R al final = 0.825 V; b) −Vo 0101, con 2R al final = 0.375 V

Superposición: cada bit por separado, con la entrada inversora a 0 V; reducción serie-paralelo de la escalera. *Nota: La fórmula de pesos 1/2, 1/4, 1/8, 1/16 sólo vale si el último resistor a tierra es 2R; con el R de la figura los pesos son los de a). La palabra de b) se imprime con seis bits [0101]: se toma la de cuatro.*

</div>

<div class="problema" id="p5-85" markdown>

[![Figura 5.104 del libro](img/cap05/fig-5-104.png){ align=right width="160" loading="lazy" }](img/cap05/fig-5-104.png)

**5.85** — R = 160 kΩ

vo² /10k = 10 mW da vo = 10 V; 1 + R/40k = 5.

</div>

<div class="problema" id="p5-86" markdown>

**5.86** — a) vo = −3.2 V; b) vo = 1.8 V

vo = 200(v2 − v1).

</div>

<div class="problema" id="p5-87" markdown>

[![Figura 5.105 del libro](img/cap05/fig-5-105.png){ align=right width="160" loading="lazy" }](img/cap05/fig-5-105.png)

**5.87** — vo = $\left(1+\dfrac{R_4}{R_3}\right)v_2-\dfrac{R_4}{R_3}\left(1+\dfrac{R_2}{R_1}\right)v_1$; como restador = $\dfrac{R_4}{R_3}=\dfrac{R_1}{R_2}$, que da $v_o=\left(1+\dfrac{R_1}{R_2}\right)(v_2-v_1)$

vo1 = (1 + R2/R1)v1; la segunda etapa es un amplificador de diferencia con vp = v2.

</div>

<div class="problema" id="p5-88" markdown>

[![Figura 5.106 del libro](img/cap05/fig-5-106.png){ align=right width="160" loading="lazy" }](img/cap05/fig-5-106.png)

**5.88** — vo/vi = 14.67

Las entradas no cargan el puente: vT = 0.6vi, vB = (2/3)vi; vo = (500/25)(1 + 2·10/2)(vB − vT).

</div>

## Mayor extensión

<div class="problema" id="p5-89" markdown>

**5.89** — etapa 1 = inversor de vs con 10 kΩ y 120 kΩ: va = −12vs; etapa 2 = sumador inversor con Rf = 10 kΩ; va por 10 kΩ y la batería de 6 V por 6 kΩ

vo = −(va + 10/6 · 6) = 12vs − 10. *Nota: Diseño posible, comprobado en la prueba; hay otros.*

</div>

<div class="problema" id="p5-90" markdown>

[![Figura 5.107 del libro](img/cap05/fig-5-107.png){ align=right width="160" loading="lazy" }](img/cap05/fig-5-107.png)

**5.90** — io/is = 5

vA = vB; LCK en B (vo = 3vB) y en A: is = vB/5k − 2vB/20k.

</div>

<div class="problema" id="p5-91" markdown>

[![Figura 5.108 del libro](img/cap05/fig-5-108.png){ align=right width="160" loading="lazy" }](img/cap05/fig-5-108.png)

**5.91** — io/is = 9

vo = vA; LCK en A y en C: io = is(1 + R1/R2).

</div>

<div class="problema" id="p5-92" markdown>

[![Figura 5.109 del libro](img/cap05/fig-5-109.png){ align=right width="160" loading="lazy" }](img/cap05/fig-5-109.png)

**5.92** — vo/vi = 5.5

vo = vo1 − vo2 = 3vi − (−2.5vi); RL no influye.

</div>

<div class="problema" id="p5-93" markdown>

[![Figura 5.110 del libro](img/cap05/fig-5-110.png){ align=right width="160" loading="lazy" }](img/cap05/fig-5-110.png)

**5.93** — A = $-\dfrac{1}{R_2}$ S; iL en general = $\dfrac{R_3v_i/R_1}{R_L\left(R_3/R_1-R_4/R_2\right)-R_4}$

vn = vB = iL·RL; LCK en la entrada inversora y en B. iL no depende de RL si R3/R1 = R4/R2, y entonces iL = −vi/R2. *Nota: La condición que anula RL es R1R4 = R2R3; la impresa, R1R2 = R3R4, no la anula salvo que además R2 = R4. Se da A con la condición correcta.*

</div>
