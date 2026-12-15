# Respuestas del capítulo 4: Teoremas de circuitos

Respuestas de todos los problemas de fin de capítulo, calculadas con las soluciones de
`src/cap04/soluciones_cap04.py` y verificadas por sus pruebas.
No provienen del apéndice de respuestas del libro.
Las magnitudes van en unidades del SI.

## Sección 4.2

<div class="problema" id="p4-1" markdown>

[![Figura 4.69 del libro](img/cap04/fig-4-69.png){ align=right width="160" loading="lazy" }](img/cap04/fig-4-69.png)

**4.1** — io con 1 V = 0.1 A; io con 10 V = 1 A

Reducción serie-paralelo con 1 V (Req = 1 + 8∥8 = 5 Ω) y linealidad: io crece con la fuente.

</div>

<div class="problema" id="p4-2" markdown>

[![Figura 4.70 del libro](img/cap04/fig-4-70.png){ align=right width="160" loading="lazy" }](img/cap04/fig-4-70.png)

**4.2** — vo con 1 A = 0.5 V; vo con 1 µA = 0.5 µV

Divisores de corriente en la escalera con 1 A; por linealidad, 1 µA da una tensión un millón de veces menor.

</div>

<div class="problema" id="p4-3" markdown>

[![Figura 4.71 del libro](img/cap04/fig-4-71.png){ align=right width="160" loading="lazy" }](img/cap04/fig-4-71.png)

**4.3** — a) vo = 0.5 V; a) io = 0.5 A; b) vo = 5 V; b) io = 5 A; c) vo = 5 V; c) io = 0.5 A

Análisis nodal en b y d con vs = 1 V; luego linealidad y escalado de las resistencias.

</div>

<div class="problema" id="p4-4" markdown>

[![Figura 4.72 del libro](img/cap04/fig-4-72.png){ align=right width="160" loading="lazy" }](img/cap04/fig-4-72.png)

**4.4** — io = 1.5 A

Se supone io = 1 A: hace falta una fuente de 6 A; por linealidad io = 9/6.

</div>

<div class="problema" id="p4-5" markdown>

[![Figura 4.73 del libro](img/cap04/fig-4-73.png){ align=right width="160" loading="lazy" }](img/cap04/fig-4-73.png)

**4.5** — vo = 4.5 V

Con vo = 1 V la fuente debería valer 3.333 V; por linealidad vo = 15/3.333.

</div>

<div class="problema" id="p4-6" markdown>

[![Figura 4.74 del libro](img/cap04/fig-4-74.png){ align=right width="160" loading="lazy" }](img/cap04/fig-4-74.png)

**4.6** — experimento 2: Vs = 48 V; experimento 3: Vo = 0.3333 V; experimento 4: Vs = −6 V

Linealidad: Vo = k·Vs con k = 4/12 = 1/3. *Nota: El encabezado de la tabla repite Vs en la columna de salida; se lee como Vo.*

</div>

<div class="problema" id="p4-7" markdown>

[![Figura 4.75 del libro](img/cap04/fig-4-75.png){ align=right width="160" loading="lazy" }](img/cap04/fig-4-75.png)

**4.7** — Vo = 0.8889 V

Con Vo = 1 V la fuente debería valer 4.5 V; por linealidad Vo = 4/4.5.

</div>

## Sección 4.3

<div class="problema" id="p4-8" markdown>

[![Figura 4.76 del libro](img/cap04/fig-4-76.png){ align=right width="160" loading="lazy" }](img/cap04/fig-4-76.png)

**4.8** — Vo = 4.154 V; Vo por 9 V = 2.077 V; Vo por 3 V = 2.077 V

Superposición: cada fuente sola ve un divisor de tensión hacia el nodo Vo.

</div>

<div class="problema" id="p4-9" markdown>

[![Figura 4.77 del libro](img/cap04/fig-4-77.png){ align=right width="160" loading="lazy" }](img/cap04/fig-4-77.png)

**4.9** — vo = 7 V; vo por 6 A = 4 V; vo por 18 V = 3 V

Superposición: divisor de corriente para la fuente de 6 A y divisor de tensión para la de 18 V.

</div>

<div class="problema" id="p4-10" markdown>

[![Figura 4.78 del libro](img/cap04/fig-4-78.png){ align=right width="160" loading="lazy" }](img/cap04/fig-4-78.png)

**4.10** — Vab = 6 V; Vab por 4 V = 1 V; Vab por 2 A = 5 V

Superposición con la fuente dependiente activa; en cada caso, LTK en la única malla: Vab = vx − 3Vab.

</div>

<div class="problema" id="p4-11" markdown>

[![Figura 4.79 del libro](img/cap04/fig-4-79.png){ align=right width="160" loading="lazy" }](img/cap04/fig-4-79.png)

**4.11** — io = 1.8 A; io por 6 A = 1.6 A; io por 30 V = 0.2 A; vo = 18 V; vo por 6 A = 16 V; vo por 30 V = 2 V

Superposición con la fuente dependiente activa: análisis nodal en L y M para cada fuente.

</div>

<div class="problema" id="p4-12" markdown>

[![Figura 4.80 del libro](img/cap04/fig-4-80.png){ align=right width="160" loading="lazy" }](img/cap04/fig-4-80.png)

**4.12** — vo = −0.125 V; vo por 12 V = 2 V; vo por 19 V = −7.125 V; vo por 2 A = 5 V

Superposición: análisis nodal en B y C con una fuente por vez.

</div>

<div class="problema" id="p4-13" markdown>

[![Figura 4.81 del libro](img/cap04/fig-4-81.png){ align=right width="160" loading="lazy" }](img/cap04/fig-4-81.png)

**4.13** — vo = 8.696 V; vo por 2 A = 4.348 V; vo por 4 A = 6.957 V; vo por 12 V = −2.609 V

Superposición: las fuentes de corriente reparten su corriente entre 10 Ω y 8 Ω + 5 Ω; la de 12 V ve el divisor 5/(5 + 8 + 10).

</div>

<div class="problema" id="p4-14" markdown>

[![Figura 4.82 del libro](img/cap04/fig-4-82.png){ align=right width="160" loading="lazy" }](img/cap04/fig-4-82.png)

**4.14** — vo = 8 V; vo por 20 V = 10 V; vo por 2 A = −3 V; vo por 1 A = 1 V

Superposición: análisis nodal en M y R con una fuente por vez.

</div>

<div class="problema" id="p4-15" markdown>

[![Figura 4.83 del libro](img/cap04/fig-4-83.png){ align=right width="160" loading="lazy" }](img/cap04/fig-4-83.png)

**4.15** — i = 1.875 A; i por 20 V = 2.5 A; i por 2 A = 0.375 A; i por 16 V = −1 A; p 3 Ω = 10.55 W

Superposición para i; la potencia se calcula con la corriente total (p = 3i²), porque no se superpone.

</div>

<div class="problema" id="p4-16" markdown>

[![Figura 4.84 del libro](img/cap04/fig-4-84.png){ align=right width="160" loading="lazy" }](img/cap04/fig-4-84.png)

**4.16** — io = 0.1111 A; io por 12 V = 1.333 A; io por 4 A = −0.6667 A; io por 2 A = −0.5556 A

Superposición: análisis nodal en b, c y d con una fuente por vez.

</div>

<div class="problema" id="p4-17" markdown>

[![Figura 4.85 del libro](img/cap04/fig-4-85.png){ align=right width="160" loading="lazy" }](img/cap04/fig-4-85.png)

**4.17** — vx = −8.571 V; vx por 90 V = 14.29 V; vx por 6 A = −17.14 V; vx por 40 V = −5.714 V

Superposición: análisis nodal en b y c con una fuente por vez.

</div>

<div class="problema" id="p4-18" markdown>

[![Figura 4.86 del libro](img/cap04/fig-4-86.png){ align=right width="160" loading="lazy" }](img/cap04/fig-4-86.png)

**4.18** — Vo = 11.2 V; Vo por 10 V = 8 V; Vo por 2 A = 3.2 V

Superposición con la fuente dependiente activa: análisis nodal en b y c para cada fuente.

</div>

<div class="problema" id="p4-19" markdown>

[![Figura 4.87 del libro](img/cap04/fig-4-87.png){ align=right width="160" loading="lazy" }](img/cap04/fig-4-87.png)

**4.19** — vx = −26.67 V; vx por 6 A = −16 V; vx por 4 A = −10.67 V

Superposición con la fuente dependiente activa: LCK en el nodo superior, con vBR = 4ix.

</div>

## Sección 4.4

<div class="problema" id="p4-20" markdown>

[![Figura 4.88 del libro](img/cap04/fig-4-88.png){ align=right width="160" loading="lazy" }](img/cap04/fig-4-88.png)

**4.20** — Vs = 22.86 V; R = 5.714 Ω

Fuentes de corriente en paralelo: 4 A con 10∥20∥40 Ω; de nuevo a fuente de tensión.

</div>

<div class="problema" id="p4-21" markdown>

[![Figura 4.89 del libro](img/cap04/fig-4-89.png){ align=right width="160" loading="lazy" }](img/cap04/fig-4-89.png)

**4.21** — vo = 8 V; io = 0.6667 A

12 V con 6 Ω pasa a 2 A ∥ 6 Ω; 4 A en 6∥3 = 2 Ω dan vo; io vuelve al circuito original.

</div>

<div class="problema" id="p4-22" markdown>

[![Figura 4.90 del libro](img/cap04/fig-4-90.png){ align=right width="160" loading="lazy" }](img/cap04/fig-4-90.png)

**4.22** — i = 0.5556 A

Rama izquierda: −10 V con 10 Ω → −1 A ∥ 10 Ω; rama derecha: 2 A ∥ 10 Ω; 1 A sobre 10∥10∥4.

</div>

<div class="problema" id="p4-23" markdown>

[![Figura 4.91 del libro](img/cap04/fig-4-91.png){ align=right width="160" loading="lazy" }](img/cap04/fig-4-91.png)

**4.23** — i 8 Ω = 1 A; p 8 Ω = 8 W

3 A ∥ 10 Ω → 30 V con 10 Ω (18 Ω con el de 8 Ω); 15 V con 3 Ω → 5 A ∥ 3 Ω; LCK en M.

</div>

<div class="problema" id="p4-24" markdown>

[![Figura 4.92 del libro](img/cap04/fig-4-92.png){ align=right width="160" loading="lazy" }](img/cap04/fig-4-92.png)

**4.24** — Vx = 2.979 V; v 10 Ω vertical = 63.3 V

40 V con 8 Ω → 5 A ∥ 8 Ω; 3 A ∥ 10 Ω (rama b–c) → 30 V con 10 Ω; LCK en b y c con Vx = 40 − vb. *Nota: El enunciado pide «la tensión» sin nombrarla; se da Vx, la única rotulada, y la tensión del 10 Ω vertical.*

</div>

<div class="problema" id="p4-25" markdown>

[![Figura 4.93 del libro](img/cap04/fig-4-93.png){ align=right width="160" loading="lazy" }](img/cap04/fig-4-93.png)

**4.25** — vo = −6.6 V

Las tres fuentes de corriente con su resistor en paralelo pasan a fuentes de tensión en serie; queda un lazo de 20 Ω.

</div>

<div class="problema" id="p4-26" markdown>

[![Figura 4.94 del libro](img/cap04/fig-4-94.png){ align=right width="160" loading="lazy" }](img/cap04/fig-4-94.png)

**4.26** — io = 0.6364 A

6 A ∥ 2 Ω → 12 V con 2 Ω; 3 A ∥ 5 Ω → 15 V con 5 Ω; LTK en el lazo que queda con la de 20 V.

</div>

<div class="problema" id="p4-27" markdown>

[![Figura 4.95 del libro](img/cap04/fig-4-95.png){ align=right width="160" loading="lazy" }](img/cap04/fig-4-95.png)

**4.27** — vx = −48 V

Izquierda: 40 V con 8 Ω; derecha: 10 A ∥ 20 Ω → 200 V con 20 Ω; lazo único de 40 Ω.

</div>

<div class="problema" id="p4-28" markdown>

[![Figura 4.96 del libro](img/cap04/fig-4-96.png){ align=right width="160" loading="lazy" }](img/cap04/fig-4-96.png)

**4.28** — Io = 2 A

La fuente dependiente con el 3 Ω pasa a una fuente de tensión Vo = 4Io en serie que se opone a la caída del 3 Ω; LTK en el lazo.

</div>

<div class="problema" id="p4-29" markdown>

[![Figura 4.97 del libro](img/cap04/fig-4-97.png){ align=right width="160" loading="lazy" }](img/cap04/fig-4-97.png)

**4.29** — vo = 3 V

La fuente de 3 mA está en serie con el 1 kΩ (las otras ramas van de T a R): vo = 3 mA · 1 kΩ.

</div>

<div class="problema" id="p4-30" markdown>

[![Figura 4.98 del libro](img/cap04/fig-4-98.png){ align=right width="160" loading="lazy" }](img/cap04/fig-4-98.png)

**4.30** — ix = 0.2548 A

0.7ix ∥ 10 Ω → fuente 7ix en serie con 10 Ω, y con el 60 Ω, 70 Ω; LCK en b con ix = (12 − vb)/24.

</div>

<div class="problema" id="p4-31" markdown>

[![Figura 4.99 del libro](img/cap04/fig-4-99.png){ align=right width="160" loading="lazy" }](img/cap04/fig-4-99.png)

**4.31** — vx = 3.652 V

Las dos fuentes de tensión con su resistor en serie pasan a fuentes de corriente; LCK en el nodo central con vb = 12 − vx.

</div>

<div class="problema" id="p4-32" markdown>

[![Figura 4.100 del libro](img/cap04/fig-4-100.png){ align=right width="160" loading="lazy" }](img/cap04/fig-4-100.png)

**4.32** — ix = 1.6 A

0.5ix ∥ 10 Ω → fuente 5ix en serie con 10 Ω y el 40 Ω; LCK en b con ix = (60 − vb)/15.

</div>

## Secciones 4.5 y 4.6

<div class="problema" id="p4-33" markdown>

[![Figura 4.101 del libro](img/cap04/fig-4-101.png){ align=right width="160" loading="lazy" }](img/cap04/fig-4-101.png)

**4.33** — a) RTh = 8 Ω; a) VTh = 16 V; b) RTh = 20 Ω; b) VTh = 50 V

a) divisor de tensión y 10∥40; b) LCK en el terminal 1 y 30∥60.

</div>

<div class="problema" id="p4-34" markdown>

[![Figura 4.102 del libro](img/cap04/fig-4-102.png){ align=right width="160" loading="lazy" }](img/cap04/fig-4-102.png)

**4.34** — VTh = 92 V; RTh = 28 Ω

VTh: tensión de circuito abierto (análisis nodal); RTh: fuentes apagadas, reducción serie-paralelo.

</div>

<div class="problema" id="p4-35" markdown>

[![Figura 4.80 del libro](img/cap04/fig-4-80.png){ align=right width="160" loading="lazy" }](img/cap04/fig-4-80.png)

**4.35** — VTh = −0.25 V; RTh = 5 Ω; vo = −0.125 V

Thevenin entre los extremos del 5 Ω (RTh = 6∥3 + 12∥4) y divisor de tensión con el 5 Ω.

</div>

<div class="problema" id="p4-36" markdown>

[![Figura 4.103 del libro](img/cap04/fig-4-103.png){ align=right width="160" loading="lazy" }](img/cap04/fig-4-103.png)

**4.36** — VTh = 10 V; RTh = 8 Ω; i = 0.5 A

Thevenin visto por el 12 Ω: VTh = 40 − 30 V, RTh = 10∥40; i = VTh/(RTh + 12).

</div>

<div class="problema" id="p4-37" markdown>

[![Figura 4.104 del libro](img/cap04/fig-4-104.png){ align=right width="160" loading="lazy" }](img/cap04/fig-4-104.png)

**4.37** — IN = 0.6667 A; RN = 10 Ω

IN: corriente de cortocircuito (el 12 Ω queda en corto); RN = 12∥(20 + 40).

</div>

<div class="problema" id="p4-38" markdown>

[![Figura 4.105 del libro](img/cap04/fig-4-105.png){ align=right width="160" loading="lazy" }](img/cap04/fig-4-105.png)

**4.38** — VTh = 19.2 V; RTh = 5 Ω; Vo = 12.8 V

Thevenin visto por el 10 Ω: RTh = 1 + 5∥20; Vo por divisor de tensión. *Nota: El enunciado nombra un RL que la figura no tiene; se toma como carga el 10 Ω, sobre el que está Vo.*

</div>

<div class="problema" id="p4-39" markdown>

[![Figura 4.106 del libro](img/cap04/fig-4-106.png){ align=right width="160" loading="lazy" }](img/cap04/fig-4-106.png)

**4.39** — VTh = −49.2 V; RTh = 20 Ω

VTh por análisis nodal en L y M; RTh = 16 + 5∥20 (la fuente de 3 A se abre).

</div>

<div class="problema" id="p4-40" markdown>

[![Figura 4.107 del libro](img/cap04/fig-4-107.png){ align=right width="160" loading="lazy" }](img/cap04/fig-4-107.png)

**4.40** — VTh = 60 V; RTh = 2.857 kΩ

VTh de circuito abierto; RTh con una fuente de prueba de 1 A (hay fuentes dependientes).

</div>

<div class="problema" id="p4-41" markdown>

[![Figura 4.108 del libro](img/cap04/fig-4-108.png){ align=right width="160" loading="lazy" }](img/cap04/fig-4-108.png)

**4.41** — VTh = −8 V; RTh = 4 Ω; IN = −2 A; RN = 4 Ω

VTh: tensión de circuito abierto (análisis nodal); RTh: fuentes apagadas, reducción serie-paralelo.

</div>

<div class="problema" id="p4-42" markdown>

[![Figura 4.109 del libro](img/cap04/fig-4-109.png){ align=right width="160" loading="lazy" }](img/cap04/fig-4-109.png)

**4.42** — VTh = 10 V; RTh = 10 Ω

VTh = va − vb por análisis nodal; RTh con las fuentes apagadas, por análisis nodal con 1 A.

</div>

<div class="problema" id="p4-43" markdown>

[![Figura 4.110 del libro](img/cap04/fig-4-110.png){ align=right width="160" loading="lazy" }](img/cap04/fig-4-110.png)

**4.43** — VTh = 0 V; RTh = 10 Ω; ix = 0 A

Sin el 6 Ω: va = 10 V (divisor) y vb = 10 V (2 A · 5 Ω), RTh = 10∥10 + 5; ix = −VTh/(RTh + 6).

</div>

<div class="problema" id="p4-44" markdown>

[![Figura 4.111 del libro](img/cap04/fig-4-111.png){ align=right width="160" loading="lazy" }](img/cap04/fig-4-111.png)

**4.44** — a) VTh = 4 V; a) RTh = 3.857 Ω; b) VTh = 15 V; b) RTh = 3.214 Ω

Análisis nodal a circuito abierto; RTh con las fuentes apagadas: 1 + 4∥(5 + 3 + 2) y 5∥(4 + 5).

</div>

<div class="problema" id="p4-45" markdown>

[![Figura 4.112 del libro](img/cap04/fig-4-112.png){ align=right width="160" loading="lazy" }](img/cap04/fig-4-112.png)

**4.45** — IN = 2 A; RN = 3 Ω

IN: divisor de corriente entre los dos 6 Ω con a-b en corto; RN = 4∥(6 + 6).

</div>

<div class="problema" id="p4-46" markdown>

[![Figura 4.113 del libro](img/cap04/fig-4-113.png){ align=right width="160" loading="lazy" }](img/cap04/fig-4-113.png)

**4.46** — IN = 2 A; RN = 10 Ω

IN: divisor de corriente entre los dos 10 Ω con a-b en corto; RN = 20∥(10 + 10). *Nota: El pie de la figura 4.101 también menciona este problema; se usa la figura 4.113, que cita el enunciado.*

</div>

<div class="problema" id="p4-47" markdown>

[![Figura 4.114 del libro](img/cap04/fig-4-114.png){ align=right width="160" loading="lazy" }](img/cap04/fig-4-114.png)

**4.47** — VTh = 1.19 V; RTh = 0.4762 Ω; IN = 2.5 A; RN = 0.4762 Ω

LCK en a; la fuente 2Vx en paralelo equivale a una conductancia de 2 S, así que RTh = 12∥60∥0.5 Ω.

</div>

<div class="problema" id="p4-48" markdown>

[![Figura 4.115 del libro](img/cap04/fig-4-115.png){ align=right width="160" loading="lazy" }](img/cap04/fig-4-115.png)

**4.48** — IN = 3 A; RN = −4 Ω

VTh de circuito abierto; RTh con una fuente de prueba de 1 A (hay fuentes dependientes).

</div>

<div class="problema" id="p4-49" markdown>

[![Figura 4.102 del libro](img/cap04/fig-4-102.png){ align=right width="160" loading="lazy" }](img/cap04/fig-4-102.png)

**4.49** — IN = 3.286 A; RN = 28 Ω

IN = VTh/RTh con el equivalente de Thevenin del problema 4.34 (transformación de fuente).

</div>

<div class="problema" id="p4-50" markdown>

[![Figura 4.116 del libro](img/cap04/fig-4-116.png){ align=right width="160" loading="lazy" }](img/cap04/fig-4-116.png)

**4.50** — IN = −0.4 A; RN = 10 Ω; i = 2.4 A

Norton de la izquierda (RN = 4 + 6); con la fuente de 4 A y el 5 Ω, LCK en a.

</div>

<div class="problema" id="p4-51" markdown>

[![Figura 4.117 del libro](img/cap04/fig-4-117.png){ align=right width="160" loading="lazy" }](img/cap04/fig-4-117.png)

**4.51** — a) IN = 7 A; a) RN = 2 Ω; b) IN = 12.67 A; b) RN = 1.5 Ω

Corrientes de cortocircuito por análisis nodal; RN = 4∥(6∥3 + 2) y 2∥(4 + 6∥3).

</div>

<div class="problema" id="p4-52" markdown>

[![Figura 4.118 del libro](img/cap04/fig-4-118.png){ align=right width="160" loading="lazy" }](img/cap04/fig-4-118.png)

**4.52** — VTh = −80 V; RTh = 2 kΩ

Io = 6 V/3 kΩ; la fuente 20Io circula por el 2 kΩ: VTh = −20Io·2 kΩ; RTh = 2 kΩ.

</div>

<div class="problema" id="p4-53" markdown>

[![Figura 4.119 del libro](img/cap04/fig-4-119.png){ align=right width="160" loading="lazy" }](img/cap04/fig-4-119.png)

**4.53** — IN = 1 A; RN = 3 Ω

VTh de circuito abierto; RTh con una fuente de prueba de 1 A (hay fuentes dependientes).

</div>

<div class="problema" id="p4-54" markdown>

[![Figura 4.120 del libro](img/cap04/fig-4-120.png){ align=right width="160" loading="lazy" }](img/cap04/fig-4-120.png)

**4.54** — VTh = 2 V; RTh = −16.67 Ω

VTh de circuito abierto; RTh con una fuente de prueba de 1 A (hay fuentes dependientes).

</div>

<div class="problema" id="p4-55" markdown>

[![Figura 4.121 del libro](img/cap04/fig-4-121.png){ align=right width="160" loading="lazy" }](img/cap04/fig-4-121.png)

**4.55** — IN = −20 mA; RN = 100 kΩ

VTh de circuito abierto; RTh con una fuente de prueba de 1 A (hay fuentes dependientes).

</div>

<div class="problema" id="p4-56" markdown>

[![Figura 4.122 del libro](img/cap04/fig-4-122.png){ align=right width="160" loading="lazy" }](img/cap04/fig-4-122.png)

**4.56** — IN = −0.3 mA; RN = 20 kΩ; Vo = −0.2857 V

Norton visto por el 1 kΩ: RN = 10 + 2 + 12∥24 kΩ; Vo = IN·(RN∥1 kΩ). *Nota: El pie de la figura 4.83 también menciona este problema; se usa la figura 4.122, que cita el enunciado.*

</div>

<div class="problema" id="p4-57" markdown>

[![Figura 4.123 del libro](img/cap04/fig-4-123.png){ align=right width="160" loading="lazy" }](img/cap04/fig-4-123.png)

**4.57** — VTh = 166.7 V; RTh = 10 Ω; IN = 16.67 A; RN = 10 Ω

VTh de circuito abierto; RTh con una fuente de prueba de 1 A (hay fuentes dependientes).

</div>

<div class="problema" id="p4-58" markdown>

[![Figura 4.124 del libro](img/cap04/fig-4-124.png){ align=right width="160" loading="lazy" }](img/cap04/fig-4-124.png)

**4.58** — RTh = $\infty$

Fuente de prueba en el terminal de carga con vs apagada: la corriente es nula, RTh infinita. *Nota: La carga ve una fuente de corriente ideal (sólo tiene equivalente de Norton, de conductancia nula).*

</div>

<div class="problema" id="p4-59" markdown>

[![Figura 4.125 del libro](img/cap04/fig-4-125.png){ align=right width="160" loading="lazy" }](img/cap04/fig-4-125.png)

**4.59** — VTh = 40 V; RTh = 22.5 Ω; IN = 1.778 A; RN = 22.5 Ω

Las dos ramas de 60 Ω se reparten los 8 A; VTh = va − vb; con la fuente abierta, RTh = (10 + 20)∥(50 + 40).

</div>

<div class="problema" id="p4-60" markdown>

[![Figura 4.126 del libro](img/cap04/fig-4-126.png){ align=right width="160" loading="lazy" }](img/cap04/fig-4-126.png)

**4.60** — VTh = 10 V; RTh = 3.333 Ω; IN = 3 A; RN = 3.333 Ω

VTh por análisis nodal (supernodo con las dos fuentes de tensión); RTh = (4 + 6)∥5.

</div>

<div class="problema" id="p4-61" markdown>

[![Figura 4.127 del libro](img/cap04/fig-4-127.png){ align=right width="160" loading="lazy" }](img/cap04/fig-4-127.png)

**4.61** — VTh = 9.6 V; RTh = 1.2 Ω; IN = 8 A; RN = 1.2 Ω

Análisis nodal en T, a y M; RTh con las fuentes en corto, por análisis nodal con 1 A.

</div>

<div class="problema" id="p4-62" markdown>

[![Figura 4.128 del libro](img/cap04/fig-4-128.png){ align=right width="160" loading="lazy" }](img/cap04/fig-4-128.png)

**4.62** — VTh = 0 V; RTh = 31.72 Ω

Sin fuentes independientes VTh = 0; RTh con una fuente de prueba de 1 A en a.

</div>

<div class="problema" id="p4-63" markdown>

[![Figura 4.129 del libro](img/cap04/fig-4-129.png){ align=right width="160" loading="lazy" }](img/cap04/fig-4-129.png)

**4.63** — IN = 0 A; RN = −3.333 Ω

Sin fuentes independientes IN = 0; RN con una fuente de prueba: vo = 2/3 de la tensión aplicada. *Nota: RN es negativa: la fuente dependiente entrega más corriente de la que absorben los resistores.*

</div>

<div class="problema" id="p4-64" markdown>

[![Figura 4.130 del libro](img/cap04/fig-4-130.png){ align=right width="160" loading="lazy" }](img/cap04/fig-4-130.png)

**4.64** — VTh = 0 V; RTh = −1 Ω

Sin fuentes independientes VTh = 0; con 1 A en a, LCK en m da vm = −2 V y RTh = vm/1 A + 1 Ω. *Nota: RTh es negativa por la fuente dependiente.*

</div>

<div class="problema" id="p4-65" markdown>

[![Figura 4.131 del libro](img/cap04/fig-4-131.png){ align=right width="160" loading="lazy" }](img/cap04/fig-4-131.png)

**4.65** — VTh = 24 V; RTh = 5 Ω; relación = $V_o = 24 - 5I_o$ (Vo en V, Io en A)

Equivalente de Thevenin visto por la carga: divisor 32·12/16 y RTh = 2 + 4∥12.

</div>

## Sección 4.8

<div class="problema" id="p4-66" markdown>

[![Figura 4.132 del libro](img/cap04/fig-4-132.png){ align=right width="160" loading="lazy" }](img/cap04/fig-4-132.png)

**4.66** — VTh = 2 V; R = 1.6 Ω; p máx = 0.625 W

Thevenin entre los extremos de R: RTh = 2∥(3 + 5); R = RTh y p = VTh²/(4RTh).

</div>

<div class="problema" id="p4-67" markdown>

[![Figura 4.133 del libro](img/cap04/fig-4-133.png){ align=right width="160" loading="lazy" }](img/cap04/fig-4-133.png)

**4.67** — a) R = 25 Ω; b) p máx = 7.84 W

Thevenin entre T y B: dos divisores de tensión (VTh = 8 − 36 V) y RTh = 80∥20 + 10∥90.

</div>

<div class="problema" id="p4-68" markdown>

[![Figura 4.134 del libro](img/cap04/fig-4-134.png){ align=right width="160" loading="lazy" }](img/cap04/fig-4-134.png)

**4.68** — R = 0 Ω; p máx 10 Ω = 1.6 W

i del 10 Ω en función de R: i = (80 − 8R)/(30R + 200); su módulo es máximo en R = 0. *Nota: R es la resistencia interna de la fuente, no la carga: la potencia en la carga es máxima con la menor resistencia de fuente posible.*

</div>

<div class="problema" id="p4-69" markdown>

[![Figura 4.135 del libro](img/cap04/fig-4-135.png){ align=right width="160" loading="lazy" }](img/cap04/fig-4-135.png)

**4.69** — VTh = −243.6 V; RTh = −1.364 kΩ; R = ∣RTh∣ = 1.364 kΩ; p formal VTh²/(4∣RTh∣) = 10.88 W

VTh por análisis nodal en m y n; RTh con una fuente de prueba de 1 A (la fuente dependiente realimenta a través del 22 kΩ). *Nota: Con los datos impresos RTh resulta negativa: la potencia VTh²R/(R + RTh)² crece sin límite cerca de R = ∣RTh∣, así que no hay un máximo finito; se da el valor formal de la fórmula con ∣RTh∣.*

</div>

<div class="problema" id="p4-70" markdown>

[![Figura 4.136 del libro](img/cap04/fig-4-136.png){ align=right width="160" loading="lazy" }](img/cap04/fig-4-136.png)

**4.70** — VTh = 3 V; R = 104.8 Ω; p máx = 0.02148 W

A circuito abierto Vx = 0 y la fuente dependiente se anula; RTh con una fuente de prueba de 1 A.

</div>

<div class="problema" id="p4-71" markdown>

[![Figura 4.137 del libro](img/cap04/fig-4-137.png){ align=right width="160" loading="lazy" }](img/cap04/fig-4-137.png)

**4.71** — VTh = −192 V; R = 8 kΩ; p máx = 1.152 W

vo = 2 V por divisor; la fuente −240 V con 10 kΩ y 40 kΩ: VTh por divisor, RTh = 10∥40 kΩ.

</div>

<div class="problema" id="p4-72" markdown>

[![Figura 4.138 del libro](img/cap04/fig-4-138.png){ align=right width="160" loading="lazy" }](img/cap04/fig-4-138.png)

**4.72** — a) VTh = 40 V; a) RTh = 12 Ω; b) i con 8 Ω = 2 A; c) RL = 12 Ω; d) p máx = 33.33 W

VTh = 4 A·2 Ω + 2 A·6 Ω + 20 V (la corriente de 4 A no circula por el 4 Ω ni el 6 Ω a circuito abierto); RTh = 2 + 4 + 6.

</div>

<div class="problema" id="p4-73" markdown>

[![Figura 4.139 del libro](img/cap04/fig-4-139.png){ align=right width="160" loading="lazy" }](img/cap04/fig-4-139.png)

**4.73** — VTh = 30 V; R = 10.83 Ω; p máx = 20.77 W

Thevenin entre L y N: dos divisores (40 V y 10 V) y RTh = 10∥20 + 25∥5.

</div>

<div class="problema" id="p4-74" markdown>

[![Figura 4.140 del libro](img/cap04/fig-4-140.png){ align=right width="160" loading="lazy" }](img/cap04/fig-4-140.png)

**4.74** — RL = $\dfrac{R_1R_2}{R_1+R_2}+\dfrac{R_3R_4}{R_3+R_4}$; VTh = $v_s\left(\dfrac{R_2}{R_1+R_2}-\dfrac{R_4}{R_3+R_4}\right)$; p máx = $\dfrac{V_{Th}^2}{4R_L}$

Thevenin entre L y N: diferencia de dos divisores de tensión; con vs en corto, R1∥R2 en serie con R3∥R4.

</div>

<div class="problema" id="p4-75" markdown>

[![Figura 4.141 del libro](img/cap04/fig-4-141.png){ align=right width="160" loading="lazy" }](img/cap04/fig-4-141.png)

**4.75** — R = 1 kΩ

Millman: VTh = 2 V y RTh = R/3; VTh²/(4R/3) = 3 mW.

</div>

## Sección 4.9

<div class="problema" id="p4-76" markdown>

[![Figura 4.102 del libro](img/cap04/fig-4-102.png){ align=right width="160" loading="lazy" }](img/cap04/fig-4-102.png)

**4.76** — VTh = 92 V; RTh = 28 Ω

Análisis nodal en Python y simulación en ngspice (VTh = voc, RTh = voc/isc). *Nota: El libro pide PSpice; se usa ngspice: la prueba simula la netlist problema-4-76.cir a circuito abierto y en corto.*

</div>

<div class="problema" id="p4-77" markdown>

**4.77** — a) VTh = 4 V; a) RTh = 3.857 Ω; b) VTh = 15 V; b) RTh = 3.214 Ω

Análisis nodal en Python y simulación en ngspice (VTh = voc, RTh = voc/isc). *Nota: El libro pide PSpice; se usa ngspice: la prueba simula la netlist problema-4-77.cir a circuito abierto y en corto.*

</div>

<div class="problema" id="p4-78" markdown>

**4.78** — VTh = −80 V; RTh = 2 kΩ

Análisis nodal en Python y simulación en ngspice (VTh = voc, RTh = voc/isc). *Nota: El libro pide PSpice; se usa ngspice: la prueba simula la netlist problema-4-78.cir a circuito abierto y en corto.*

</div>

<div class="problema" id="p4-79" markdown>

[![Figura 4.123 del libro](img/cap04/fig-4-123.png){ align=right width="160" loading="lazy" }](img/cap04/fig-4-123.png)

**4.79** — VTh = 166.7 V; RTh = 10 Ω

Análisis nodal en Python y simulación en ngspice (VTh = voc, RTh = voc/isc). *Nota: El libro pide PSpice; se usa ngspice: la prueba simula la netlist problema-4-79.cir a circuito abierto y en corto.*

</div>

<div class="problema" id="p4-80" markdown>

[![Figura 4.125 del libro](img/cap04/fig-4-125.png){ align=right width="160" loading="lazy" }](img/cap04/fig-4-125.png)

**4.80** — VTh = 40 V; RTh = 22.5 Ω

Análisis nodal en Python y simulación en ngspice (VTh = voc, RTh = voc/isc). *Nota: El libro pide PSpice; se usa ngspice: la prueba simula la netlist problema-4-80.cir a circuito abierto y en corto.*

</div>

<div class="problema" id="p4-81" markdown>

[![Figura 4.126 del libro](img/cap04/fig-4-126.png){ align=right width="160" loading="lazy" }](img/cap04/fig-4-126.png)

**4.81** — VTh = 10 V; RTh = 3.333 Ω

Análisis nodal en Python y simulación en ngspice (VTh = voc, RTh = voc/isc). *Nota: El libro pide PSpice; se usa ngspice: la prueba simula la netlist problema-4-81.cir a circuito abierto y en corto.*

</div>

## Sección 4.10

<div class="problema" id="p4-82" markdown>

**4.82** — p = 42.6 W

RTh = voc/isc = 0.6 Ω; i = 12/(0.6 + 2) y p = 2i².

</div>

<div class="problema" id="p4-83" markdown>

**4.83** — VTh = 12 V; RTh = 8 Ω

VTh = voc y RTh = voc/isc.

</div>

<div class="problema" id="p4-84" markdown>

**4.84** — VTh = 12 V; RTh = 0.4444 Ω

i = 10.8/4; la caída interna 1.2 V es RTh·i.

</div>

<div class="problema" id="p4-85" markdown>

[![Figura 4.142 del libro](img/cap04/fig-4-142.png){ align=right width="160" loading="lazy" }](img/cap04/fig-4-142.png)

**4.85** — a) VTh = 24 V; a) RTh = 30 kΩ; b) Vab con 20 kΩ = 9.6 V

VTh = v + (v/R)·RTh en cada medición: sistema lineal 2×2; luego divisor de tensión.

</div>

<div class="problema" id="p4-86" markdown>

[![Figura 4.143 del libro](img/cap04/fig-4-143.png){ align=right width="160" loading="lazy" }](img/cap04/fig-4-143.png)

**4.86** — VTh = 18 V; RTh = 10 Ω; a) i con 4 Ω = 1.286 A; b) p máx = 8.1 W

V = VTh − RTh·i con las filas de 8 Ω y 14 Ω; luego i = VTh/(RTh + R) y p = VTh²/(4RTh). *Nota: La tabla da 8 V para R = 2 Ω, pero con 1.5 A la tensión debe ser 3 V (V = iR); la corriente de esa fila coincide con el equivalente (18/12 = 1.5 A).*

</div>

<div class="problema" id="p4-87" markdown>

**4.87** — a) Is = 9.976 mA; a) Rs = 199.5 kΩ; b) lectura con 4 kΩ = 9.779 mA

Divisor de corriente Is·Rs/(Rs + Rm) con Rm = 20 Ω y 2020 Ω; luego Rm = 4020 Ω. *Nota: Se toma el resistor agregado en serie con el amperímetro; en paralelo, los datos llevan a una Rs negativa.*

</div>

<div class="problema" id="p4-88" markdown>

[![Figura 4.144 del libro](img/cap04/fig-4-144.png){ align=right width="160" loading="lazy" }](img/cap04/fig-4-144.png)

**4.88** — VTh = 72 V; RTh = 44 kΩ; a) Io con 500 Ω = 1.548 mA; b) Io con 0 Ω = 1.565 mA

Thevenin visto por la rama a-b sin el 2 kΩ; Io = VTh/(RTh + 2 kΩ + Ri). *Nota: Se toma el amperímetro en serie con el 2 kΩ, que es la rama de Io.*

</div>

<div class="problema" id="p4-89" markdown>

[![Figura 4.145 del libro](img/cap04/fig-4-145.png){ align=right width="160" loading="lazy" }](img/cap04/fig-4-145.png)

**4.89** — a) lectura = 100 µA; b) lectura = 100 µA

Análisis nodal con el amperímetro como cortocircuito; en b) la fuente va en la diagonal L–N. *Nota: Las dos lecturas coinciden, como anticipa el teorema de reciprocidad.*

</div>

<div class="problema" id="p4-90" markdown>

[![Figura 4.146 del libro](img/cap04/fig-4-146.png){ align=right width="160" loading="lazy" }](img/cap04/fig-4-146.png)

**4.90** — R del cursor = 21.3 Ω; fracción del recorrido = 0.213

Equilibrio del puente: R1/R2 = R3/Rx; la escala del potenciómetro es lineal.

</div>

<div class="problema" id="p4-91" markdown>

[![Figura 4.147 del libro](img/cap04/fig-4-147.png){ align=right width="160" loading="lazy" }](img/cap04/fig-4-147.png)

**4.91** — a) R1 = 1000 Ω; a) R3 = 200 Ω; b) R1 = 1000 Ω; b) R3 = 2000 Ω

Equilibrio: Rx = Rp·R3/R1; R3/R1 = 10/50 en a) y 100/50 en b). *Nota: Sirve cualquier par con esa razón; se eligió R1 = 1 kΩ.*

</div>

<div class="problema" id="p4-92" markdown>

[![Figura 4.148 del libro](img/cap04/fig-4-148.png){ align=right width="160" loading="lazy" }](img/cap04/fig-4-148.png)

**4.92** — equilibrado = sí; VTh con 18 kΩ = −20.62 V; R = 6.398 kΩ; p máx = 16.62 mW

Equilibrio: 3k·10k = 6k·5k. Con 18 kΩ, Thevenin entre a y b (el 2 kΩ de la fuente entra en RTh).

</div>

## Mayor extensión

<div class="problema" id="p4-93" markdown>

[![Figura 4.149 del libro](img/cap04/fig-4-149.png){ align=right width="160" loading="lazy" }](img/cap04/fig-4-149.png)

**4.93** — ix = $\dfrac{v_s}{R_s + (1+\beta)R_o}$

Transformación de la fuente dependiente y LTK en el único lazo.

</div>

<div class="problema" id="p4-94" markdown>

[![Figura 4.150 del libro](img/cap04/fig-4-150.png){ align=right width="160" loading="lazy" }](img/cap04/fig-4-150.png)

**4.94** — a) Rs = 700 Ω; a) Rp = 114.3 Ω; b) i con 50 Ω = 10 mA

Divisor de tensión y resistencia de salida; en b) Thevenin de 1.5 V y 100 Ω con la carga.

</div>

<div class="problema" id="p4-95" markdown>

**4.95** — VTh = 5.333 V; RTh = 66.67 kΩ

Resistencia del voltímetro = sensibilidad × escala; sistema lineal 2×2 en VTh y RTh.

</div>

<div class="problema" id="p4-96" markdown>

[![Figura 4.151 del libro](img/cap04/fig-4-151.png){ align=right width="160" loading="lazy" }](img/cap04/fig-4-151.png)

**4.96** — VTh = 5.143 V; RTh = 37.14 Ω; a) R = 20 Ω; b) R = 0 Ω; b) i máx = 0.1385 A

Thevenin entre 3 y 2; a) divisor Vo = VTh·R/(R + RTh) = 1.8 V; b) la corriente VTh/(R + RTh) es máxima con R = 0.

</div>

<div class="problema" id="p4-97" markdown>

[![Figura 4.152 del libro](img/cap04/fig-4-152.png){ align=right width="160" loading="lazy" }](img/cap04/fig-4-152.png)

**4.97** — VTh = 4.8 V; RTh = 2.4 kΩ

Divisor de tensión entre B y E; RTh = 6∥4 kΩ con la fuente de 12 V en corto.

</div>

<div class="problema" id="p4-98" markdown>

**4.98** — i 40 Ω = 0.1984 A; p 40 Ω = 1.575 W

Análisis nodal en los vértices del galvanómetro (T y B). *Nota: La figura no marca la polaridad de la batería; se da el módulo de la corriente.*

</div>
