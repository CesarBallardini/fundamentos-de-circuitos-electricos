# Respuestas del capítulo 2: Leyes básicas

Respuestas de todos los problemas de fin de capítulo, calculadas con las soluciones de
`src/cap02/soluciones_cap02.py` y verificadas por sus pruebas.
No provienen del apéndice de respuestas del libro.
Las magnitudes van en unidades del SI.

## Sección 2.2

| Problema | Respuesta | Método |
|---|---|---|
| <span id="p2-1"></span>2.1 | i = 3.2 mA | Ley de Ohm: i = v/R. |
| <span id="p2-2"></span>2.2 | R = 240 Ω | p = v²/R, así que R = v²/p con los valores nominales. |
| <span id="p2-3"></span>2.3 | r = 18.43 cm | R = ρL/A con A = πr²; ρ del silicio de la tabla 2.1. |
| <span id="p2-4"></span>2.4<br>[![Figura 2.68 del libro](img/cap02/fig-2-68.png){ width="160" style="max-width: none" loading="lazy" }](img/cap02/fig-2-68.png) | a) i = 30 mA; b) i = 20 mA | Ley de Ohm con el único resistor conectado en cada posición. |

## Sección 2.3

| Problema | Respuesta | Método |
|---|---|---|
| <span id="p2-5"></span>2.5<br>[![Figura 2.69 del libro](img/cap02/fig-2-69.png){ width="160" style="max-width: none" loading="lazy" }](img/cap02/fig-2-69.png) | nodos = 9; ramas = 15; lazos independientes = 7 | Conteo de vértices y segmentos; l = b − n + 1. *Nota: Se cuenta como nodo todo vértice del dibujo, incluida la esquina inferior izquierda, donde se unen sólo dos ramas; si se la fusiona con sus dos ramas quedan 8 nodos, 14 ramas y los mismos 7 lazos.* |
| <span id="p2-6"></span>2.6<br>[![Figura 2.70 del libro](img/cap02/fig-2-70.png){ width="160" style="max-width: none" loading="lazy" }](img/cap02/fig-2-70.png) | ramas = 15; nodos = 8; lazos independientes = 8 | Conteo de caminos entre los nodos marcados; l = b − n + 1. *Nota: Las cuatro puntas laterales no tienen punto y se toman como esquinas de una rama. Si se las contara como nodos, habría 12 nodos y 19 ramas, con los mismos 8 lazos independientes.* |
| <span id="p2-7"></span>2.7<br>[![Figura 2.71 del libro](img/cap02/fig-2-71.png){ width="160" style="max-width: none" loading="lazy" }](img/cap02/fig-2-71.png) | ramas = 6; nodos = 4 | Una rama por elemento; un nodo por cada unión de elementos. |

## Sección 2.4

| Problema | Respuesta | Método |
|---|---|---|
| <span id="p2-8"></span>2.8<br>[![Figura 2.72 del libro](img/cap02/fig-2-72.png){ width="160" style="max-width: none" loading="lazy" }](img/cap02/fig-2-72.png) | i1 = −4 mA; i2 = 1 mA; i3 = −3 mA | LCK en los nodos A, Q y N, en ese orden. |
| <span id="p2-9"></span>2.9<br>[![Figura 2.73 del libro](img/cap02/fig-2-73.png){ width="160" style="max-width: none" loading="lazy" }](img/cap02/fig-2-73.png) | i1 = 14 A; i2 = −2 A; i3 = 10 A | LCK en los nodos A, B y TR. |
| <span id="p2-10"></span>2.10<br>[![Figura 2.74 del libro](img/cap02/fig-2-74.png){ width="160" style="max-width: none" loading="lazy" }](img/cap02/fig-2-74.png) | i1 = 7 A; i2 = −5 A | LCK en los nodos izquierdo y derecho. |
| <span id="p2-11"></span>2.11<br>[![Figura 2.75 del libro](img/cap02/fig-2-75.png){ width="160" style="max-width: none" loading="lazy" }](img/cap02/fig-2-75.png) | V1 = 6 V; V2 = 3 V | LTK en cada malla: V1 = 1 + 5; 5 = 2 + V2. |
| <span id="p2-12"></span>2.12<br>[![Figura 2.76 del libro](img/cap02/fig-2-76.png){ width="160" style="max-width: none" loading="lazy" }](img/cap02/fig-2-76.png) | v1 = 35 V; v2 = 5 V; v3 = 30 V | LTK recorriendo los elementos desde la referencia. |
| <span id="p2-13"></span>2.13<br>[![Figura 2.77 del libro](img/cap02/fig-2-77.png){ width="160" style="max-width: none" loading="lazy" }](img/cap02/fig-2-77.png) | I1 = 12 A; I2 = −10 A; I3 = 5 A; I4 = −2 A | LCK en los nodos TR, n3, n2 y TL. |
| <span id="p2-14"></span>2.14<br>[![Figura 2.78 del libro](img/cap02/fig-2-78.png){ width="160" style="max-width: none" loading="lazy" }](img/cap02/fig-2-78.png) | V1 = −8 V; V2 = 6 V; V3 = −11 V; V4 = 7 V | LTK: potenciales de nodo recorriendo fuentes conocidas desde la referencia. |
| <span id="p2-15"></span>2.15<br>[![Figura 2.79 del libro](img/cap02/fig-2-79.png){ width="160" style="max-width: none" loading="lazy" }](img/cap02/fig-2-79.png) | v = 10 V; ix = −2 A | LTK en las mallas izquierda (v = 12 − 2) y derecha. |
| <span id="p2-16"></span>2.16<br>[![Figura 2.80 del libro](img/cap02/fig-2-80.png){ width="160" style="max-width: none" loading="lazy" }](img/cap02/fig-2-80.png) | Vo = 4.5 V | LTK en la única malla: i = 6/8 A; Vo = 9 − 6i. |
| <span id="p2-17"></span>2.17<br>[![Figura 2.81 del libro](img/cap02/fig-2-81.png){ width="160" style="max-width: none" loading="lazy" }](img/cap02/fig-2-81.png) | v1 = 2 V; v2 = −22 V; v3 = 10 V | LTK por las fuentes desde la referencia. |
| <span id="p2-18"></span>2.18<br>[![Figura 2.82 del libro](img/cap02/fig-2-82.png){ width="160" style="max-width: none" loading="lazy" }](img/cap02/fig-2-82.png) | I = 4 A; Vab = 28 V | LTK en la malla; Vab por la rama de 5 Ω y 8 V. |
| <span id="p2-19"></span>2.19<br>[![Figura 2.83 del libro](img/cap02/fig-2-83.png){ width="160" style="max-width: none" loading="lazy" }](img/cap02/fig-2-83.png) | I = −2 A; p 3 Ω = 12 W; p sum. 12 V = −24 W; p sum. 10 V = 20 W; p sum. −8 V = 16 W | LTK en la malla; p = v·i con la convención de fuente. *Nota: Una potencia suministrada negativa indica que la fuente absorbe: la de 12 V se carga.* |
| <span id="p2-20"></span>2.20<br>[![Figura 2.84 del libro](img/cap02/fig-2-84.png){ width="160" style="max-width: none" loading="lazy" }](img/cap02/fig-2-84.png) | io = 4 A | LTK: 36 = 4io + 5io. |
| <span id="p2-21"></span>2.21<br>[![Figura 2.85 del libro](img/cap02/fig-2-85.png){ width="160" style="max-width: none" loading="lazy" }](img/cap02/fig-2-85.png) | Vx = 4.167 V | LTK en la malla con Vx = 5i. |
| <span id="p2-22"></span>2.22<br>[![Figura 2.86 del libro](img/cap02/fig-2-86.png){ width="160" style="max-width: none" loading="lazy" }](img/cap02/fig-2-86.png) | Vo = −4.444 V; p absorbida 2Vo = 98.77 W | LCK en M y ley de Ohm en el lazo de 4 Ω y 6 Ω. *Nota: La fuente controlada entrega −98.8 W: absorbe 98.8 W.* |
| <span id="p2-23"></span>2.23<br>[![Figura 2.87 del libro](img/cap02/fig-2-87.png){ width="160" style="max-width: none" loading="lazy" }](img/cap02/fig-2-87.png) | vx = 2 V; p 12 Ω = 1.92 W | Reducción serie-paralelo y divisores. |
| <span id="p2-24"></span>2.24<br>[![Figura 2.88 del libro](img/cap02/fig-2-88.png){ width="160" style="max-width: none" loading="lazy" }](img/cap02/fig-2-88.png) | Vo/Vs = $-\dfrac{\alpha R_3 R_4}{(R_1+R_2)(R_3+R_4)}$; α (R iguales, Vo/Vs = −10) = 40 | Io por la malla izquierda; Vo = −αIo·(R3 ∥ R4). Con R iguales, Vo/Vs = −α/4. |
| <span id="p2-25"></span>2.25<br>[![Figura 2.89 del libro](img/cap02/fig-2-89.png){ width="160" style="max-width: none" loading="lazy" }](img/cap02/fig-2-89.png) | i 20 kΩ = 0.1 A; v 20 kΩ = 2000 V; p 20 kΩ = 200 W | Ley de Ohm en la red izquierda; divisor en la derecha. *Nota: La ganancia 0.01 de la fuente controlada se toma en A/V.* |

## Secciones 2.5 y 2.6

| Problema | Respuesta | Método |
|---|---|---|
| <span id="p2-26"></span>2.26<br>[![Figura 2.90 del libro](img/cap02/fig-2-90.png){ width="160" style="max-width: none" loading="lazy" }](img/cap02/fig-2-90.png) | ix = 30 A; p total = 960 W | v = 16·io común a todos; ix = Σ v/R; p = v·ix. |
| <span id="p2-27"></span>2.27<br>[![Figura 2.91 del libro](img/cap02/fig-2-91.png){ width="160" style="max-width: none" loading="lazy" }](img/cap02/fig-2-91.png) | Vo = 6.4 V | Divisor de tensión. |
| <span id="p2-28"></span>2.28<br>[![Figura 2.92 del libro](img/cap02/fig-2-92.png){ width="160" style="max-width: none" loading="lazy" }](img/cap02/fig-2-92.png) | v1 = 28 V; v2 = 12 V; v3 = 12 V | Reducción serie-paralelo y Ohm. |
| <span id="p2-29"></span>2.29<br>[![Figura 2.93 del libro](img/cap02/fig-2-93.png){ width="160" style="max-width: none" loading="lazy" }](img/cap02/fig-2-93.png) | Req = 1.625 Ω | Reducción desde el extremo. |
| <span id="p2-30"></span>2.30<br>[![Figura 2.94 del libro](img/cap02/fig-2-94.png){ width="160" style="max-width: none" loading="lazy" }](img/cap02/fig-2-94.png) | Req = 7.6 Ω | Reducción desde el extremo: 6 + 2 ∥ 8. |
| <span id="p2-31"></span>2.31<br>[![Figura 2.95 del libro](img/cap02/fig-2-95.png){ width="160" style="max-width: none" loading="lazy" }](img/cap02/fig-2-95.png) | i1 = 11.2 A; i2 = 1.6 A; i3 = 9.6 A; i4 = 6.4 A; i5 = 3.2 A | Reducción serie-paralelo; Ohm en cada rama. |
| <span id="p2-32"></span>2.32<br>[![Figura 2.96 del libro](img/cap02/fig-2-96.png){ width="160" style="max-width: none" loading="lazy" }](img/cap02/fig-2-96.png) | i1 = 3.2 A; i2 = 4.8 A; i3 = 2.4 A; i4 = 9.6 A | Los cuatro resistores van del nodo central a la referencia: divisor de corriente. |
| <span id="p2-33"></span>2.33<br>[![Figura 2.97 del libro](img/cap02/fig-2-97.png){ width="160" style="max-width: none" loading="lazy" }](img/cap02/fig-2-97.png) | v = 3 V; i = 6 A | Conductancias: en paralelo se suman; en serie, G1G2/(G1 + G2). |
| <span id="p2-34"></span>2.34<br>[![Figura 2.98 del libro](img/cap02/fig-2-98.png){ width="160" style="max-width: none" loading="lazy" }](img/cap02/fig-2-98.png) | Req = 40 Ω; p = 3.6 W | Reducción desde el extremo; p = V²/Req. |
| <span id="p2-35"></span>2.35<br>[![Figura 2.99 del libro](img/cap02/fig-2-99.png){ width="160" style="max-width: none" loading="lazy" }](img/cap02/fig-2-99.png) | Vo = 8 V; Io = 0.2 A | El cable une los puntos medios: (70 ∥ 30) en serie con (20 ∥ 5); LCK. |
| <span id="p2-36"></span>2.36<br>[![Figura 2.100 del libro](img/cap02/fig-2-100.png){ width="160" style="max-width: none" loading="lazy" }](img/cap02/fig-2-100.png) | i = 0.5 A; Vo = 1.5 V | Reducción serie-paralelo y divisores de tensión. |
| <span id="p2-37"></span>2.37<br>[![Figura 2.101 del libro](img/cap02/fig-2-101.png){ width="160" style="max-width: none" loading="lazy" }](img/cap02/fig-2-101.png) | R = 2.5 Ω | LTK da la corriente: 20 − 10 − 10i + 30 = 0; R = 10 V/i. |
| <span id="p2-38"></span>2.38<br>[![Figura 2.102 del libro](img/cap02/fig-2-102.png){ width="160" style="max-width: none" loading="lazy" }](img/cap02/fig-2-102.png) | Req = 12.5 Ω; io = 3.2 A | Reducción serie-paralelo; io = 40/Req. |
| <span id="p2-39"></span>2.39<br>[![Figura 2.103 del libro](img/cap02/fig-2-103.png){ width="160" style="max-width: none" loading="lazy" }](img/cap02/fig-2-103.png) | a) Req = 0.7273 kΩ; b) Req = 3 kΩ | Se identifican los nodos que unen los conductores y se reduce serie-paralelo. |
| <span id="p2-40"></span>2.40<br>[![Figura 2.104 del libro](img/cap02/fig-2-104.png){ width="160" style="max-width: none" loading="lazy" }](img/cap02/fig-2-104.png) | Req = 5 Ω; I = 2 A | Reducción desde el extremo; I = 10/Req. |
| <span id="p2-41"></span>2.41<br>[![Figura 2.105 del libro](img/cap02/fig-2-105.png){ width="160" style="max-width: none" loading="lazy" }](img/cap02/fig-2-105.png) | R = 16 Ω | Req = 30 + 60 ∥ (R + 10 + 4) = 50, despejando R. |
| <span id="p2-42"></span>2.42<br>[![Figura 2.106 del libro](img/cap02/fig-2-106.png){ width="160" style="max-width: none" loading="lazy" }](img/cap02/fig-2-106.png) | a) Rab = 4 Ω; b) Rab = 5.818 Ω | Reducción serie-paralelo. *Nota: En b los dos tramos verticales del centro, apenas desplazados en el dibujo, se toman como un mismo nodo, al que llegan 4 Ω, 3 Ω, 8 Ω, 5 Ω, 10 Ω y 4 Ω.* |
| <span id="p2-43"></span>2.43<br>[![Figura 2.107 del libro](img/cap02/fig-2-107.png){ width="160" style="max-width: none" loading="lazy" }](img/cap02/fig-2-107.png) | a) Rab = 12 Ω; b) Rab = 16 Ω | Reducción serie-paralelo. |
| <span id="p2-44"></span>2.44<br>[![Figura 2.108 del libro](img/cap02/fig-2-108.png){ width="160" style="max-width: none" loading="lazy" }](img/cap02/fig-2-108.png) | Rab = 4 Ω | El conductor superior pone en paralelo los 20 Ω. |
| <span id="p2-45"></span>2.45<br>[![Figura 2.109 del libro](img/cap02/fig-2-109.png){ width="160" style="max-width: none" loading="lazy" }](img/cap02/fig-2-109.png) | a) Rab = 59.8 Ω; b) Rab = 32.5 Ω | Reducción serie-paralelo, identificando el nodo C del conductor derecho. |
| <span id="p2-46"></span>2.46<br>[![Figura 2.110 del libro](img/cap02/fig-2-110.png){ width="160" style="max-width: none" loading="lazy" }](img/cap02/fig-2-110.png) | I = 2 A | Reducción a una sola resistencia en serie (24 Ω); I = 48/Req. |
| <span id="p2-47"></span>2.47<br>[![Figura 2.111 del libro](img/cap02/fig-2-111.png){ width="160" style="max-width: none" loading="lazy" }](img/cap02/fig-2-111.png) | Rab = 24 Ω | El conductor c–f pone en paralelo 5 ∥ 20 y 6 ∥ 3; luego todo en serie. |

## Sección 2.7

| Problema | Respuesta | Método |
|---|---|---|
| <span id="p2-48"></span>2.48<br>[![Figura 2.112 del libro](img/cap02/fig-2-112.png){ width="160" style="max-width: none" loading="lazy" }](img/cap02/fig-2-112.png) | a) Ra (b–c) = 30 Ω; a) Rb (c–a) = 30 Ω; a) Rc (a–b) = 30 Ω; b) Ra (b–c) = 103.3 Ω; b) Rb (c–a) = 155 Ω; b) Rc (a–b) = 62 Ω | Ra = (R1R2 + R2R3 + R3R1)/R1 y análogas (cada lado de la delta, opuesto a su brazo). |
| <span id="p2-49"></span>2.49<br>[![Figura 2.113 del libro](img/cap02/fig-2-113.png){ width="160" style="max-width: none" loading="lazy" }](img/cap02/fig-2-113.png) | a) R1 (a) = 4 Ω; a) R2 (b) = 4 Ω; a) R3 (c) = 4 Ω; b) R1 (a) = 18 Ω; b) R2 (b) = 6 Ω; b) R3 (c) = 3 Ω | R1 = RbRc/(Ra + Rb + Rc) y análogas: producto de los lados que llegan al terminal sobre la suma. |
| <span id="p2-50"></span>2.50<br>[![Figura 2.114 del libro](img/cap02/fig-2-114.png){ width="160" style="max-width: none" loading="lazy" }](img/cap02/fig-2-114.png) | R = 888.9 Ω | Puente equilibrado: Req = 2R ∥ 2R = R; p = I²Req. |
| <span id="p2-51"></span>2.51<br>[![Figura 2.115 del libro](img/cap02/fig-2-115.png){ width="160" style="max-width: none" loading="lazy" }](img/cap02/fig-2-115.png) | a) Rab = 9.231 Ω; b) Rab = 36.25 Ω | a: puente equilibrado (el 10 Ω central no conduce). b: delta A–M–C a estrella y serie-paralelo. |
| <span id="p2-52"></span>2.52<br>[![Figura 2.116 del libro](img/cap02/fig-2-116.png){ width="160" style="max-width: none" loading="lazy" }](img/cap02/fig-2-116.png) | Req = 3.073 Ω | Análisis nodal inyectando 1 A entre los terminales. |
| <span id="p2-53"></span>2.53<br>[![Figura 2.117 del libro](img/cap02/fig-2-117.png){ width="160" style="max-width: none" loading="lazy" }](img/cap02/fig-2-117.png) | a) Rab = 142.3 Ω; b) Rab = 33.33 Ω | a: delta A–P–Q a estrella y serie-paralelo. b: análisis nodal inyectando 1 A. |
| <span id="p2-54"></span>2.54<br>[![Figura 2.118 del libro](img/cap02/fig-2-118.png){ width="160" style="max-width: none" loading="lazy" }](img/cap02/fig-2-118.png) | a) Rab = 130 Ω; b) Rcd = 140 Ω | Con el otro par abierto, el 60 Ω (o el 50 Ω) no conduce: serie-paralelo. |
| <span id="p2-55"></span>2.55<br>[![Figura 2.119 del libro](img/cap02/fig-2-119.png){ width="160" style="max-width: none" loading="lazy" }](img/cap02/fig-2-119.png) | Io = 0.9974 A | Delta T–L–R a estrella, reducción serie-paralelo e Io = 24/Req. |
| <span id="p2-56"></span>2.56<br>[![Figura 2.120 del libro](img/cap02/fig-2-120.png){ width="160" style="max-width: none" loading="lazy" }](img/cap02/fig-2-120.png) | V = 42.18 V | Delta A–B–C a estrella y divisor de tensión. |
| <span id="p2-57"></span>2.57<br>[![Figura 2.121 del libro](img/cap02/fig-2-121.png){ width="160" style="max-width: none" loading="lazy" }](img/cap02/fig-2-121.png) | Req = 12.21 Ω; I = 1.638 A | Análisis nodal inyectando 1 A entre A y la referencia; I = 20/Req. |

## Sección 2.8

| Problema | Respuesta | Método |
|---|---|---|
| <span id="p2-58"></span>2.58<br>[![Figura 2.122 del libro](img/cap02/fig-2-122.png){ width="160" style="max-width: none" loading="lazy" }](img/cap02/fig-2-122.png) | Vs = 210 V | LCK en el paralelo con la lámpara a 120 V; LTK en la malla. |
| <span id="p2-59"></span>2.59<br>[![Figura 2.123 del libro](img/cap02/fig-2-123.png){ width="160" style="max-width: none" loading="lazy" }](img/cap02/fig-2-123.png) | I = 1.2 A | Conservación de la potencia: la fuente entrega 120 W = 100 V·I. *Nota: Se toman 30, 40 y 50 W como las potencias que las lámparas absorben en este circuito.* |
| <span id="p2-60"></span>2.60 | I 30 W = 4.8 A; I 40 W = 3.6 A; I 50 W = 2.88 A | R = p/I² con la corriente del 2.59; en paralelo cada una recibe 100 V: I = 100/R. *Nota: Se conservan las resistencias deducidas en el 2.59. Si 30, 40 y 50 W fueran en cambio los valores nominales a 100 V, las corrientes serían p/100: 0.3, 0.4 y 0.5 A.* |
| <span id="p2-61"></span>2.61<br>[![Figura 2.124 del libro](img/cap02/fig-2-124.png){ width="160" style="max-width: none" loading="lazy" }](img/cap02/fig-2-124.png) | lámparas = R1 y R3; I = 1.255 A; costo = 1.35 USD | Seis pares posibles: I = √(70/(Rx ∥ Ry)) debe quedar entre 1.14 y 1.26 A; gana el más barato. *Nota: La fuente se toma como de potencia fija, 70 W. También cumplen R2 y R3, dos R2 o dos R3, pero cuestan más; la elección incluye la lámpara de tamaño no estándar.* |
| <span id="p2-62"></span>2.62<br>[![Figura 2.125 del libro](img/cap02/fig-2-125.png){ width="160" style="max-width: none" loading="lazy" }](img/cap02/fig-2-125.png) | p = 1100 W; W = 4015 kWh; costo anual = 240.9 USD | p = Σ v·i; W = p·t; costo = W·tarifa de 6 centavos por kWh. |
| <span id="p2-63"></span>2.63 | R derivación = 0.04002 Ω; p derivación = 0.9996 W | En paralelo con el medidor: misma tensión (0.2 V); la derivación lleva el resto de la corriente. |
| <span id="p2-64"></span>2.64<br>[![Figura 2.126 del libro](img/cap02/fig-2-126.png){ width="160" style="max-width: none" loading="lazy" }](img/cap02/fig-2-126.png) | R = 11 Ω; Rx = 99 Ω | Con Rx = 0 circula la corriente máxima; con Rx al máximo, la mínima. |
| <span id="p2-65"></span>2.65 | Rn = 4000 Ω | Rn = Vfe/Ife − Rm. |
| <span id="p2-66"></span>2.66 | a) Rn = 800 kΩ; b) p = 2 mW | Ife = 1/(20 kΩ/V) = 50 μA; Rn = 50/Ife − Rm; p = Ife²·Rn. |
| <span id="p2-67"></span>2.67<br>[![Figura 2.127 del libro](img/cap02/fig-2-127.png){ width="160" style="max-width: none" loading="lazy" }](img/cap02/fig-2-127.png) | a) Vo = 4 V; b) Vo' = 2.857 V; c) error 6 kΩ = 28.57 %; d) error 36 kΩ = 6.25 % | Divisor de corriente; el voltímetro queda en paralelo con 4 kΩ. |
| <span id="p2-68"></span>2.68<br>[![Figura 2.128 del libro](img/cap02/fig-2-128.png){ width="160" style="max-width: none" loading="lazy" }](img/cap02/fig-2-128.png) | a) I = 0.1 A; b) I' = 0.09756 A; c) error = 2.439 % | Reducción serie-paralelo con y sin el 1 Ω del amperímetro. |
| <span id="p2-69"></span>2.69<br>[![Figura 2.129 del libro](img/cap02/fig-2-129.png){ width="160" style="max-width: none" loading="lazy" }](img/cap02/fig-2-129.png) | a) Vo sin medidor = 1.29 V; a) Vo con medidor = 1.278 V; b) Vo sin medidor = 10 V; b) Vo con medidor = 9.302 V; c) Vo sin medidor = 30.77 V; c) Vo con medidor = 25 V | Divisor de tensión; el medidor pone 100 kΩ en paralelo con R2. |
| <span id="p2-70"></span>2.70<br>[![Figura 2.130 del libro](img/cap02/fig-2-130.png){ width="160" style="max-width: none" loading="lazy" }](img/cap02/fig-2-130.png) | a) va = 15 V; a) vb = 10 V; a) vab = 5 V; b) va = 0 V; b) vb = −5 V; b) vo = −15 V; b) vab = 5 V | Divisores de tensión; al mover la tierra se resta va a todas las tensiones de nodo. |
| <span id="p2-71"></span>2.71<br>[![Figura 2.131 del libro](img/cap02/fig-2-131.png){ width="160" style="max-width: none" loading="lazy" }](img/cap02/fig-2-131.png) | RL = 10 Ω | Ley de Ohm en la malla: RL = Vs/iL − R1. |
| <span id="p2-72"></span>2.72<br>[![Figura 2.132 del libro](img/cap02/fig-2-132.png){ width="160" style="max-width: none" loading="lazy" }](img/cap02/fig-2-132.png) | Vo = 5 V | Puente simétrico (sin corriente en el 2 Ω); divisor. |
| <span id="p2-73"></span>2.73<br>[![Figura 2.133 del libro](img/cap02/fig-2-133.png){ width="160" style="max-width: none" loading="lazy" }](img/cap02/fig-2-133.png) | Rx = 45 Ω | Divisor de corriente: I/2 en cada rama si R = 20 + Rx. |
| <span id="p2-74"></span>2.74<br>[![Figura 2.134 del libro](img/cap02/fig-2-134.png){ width="160" style="max-width: none" loading="lazy" }](img/cap02/fig-2-134.png) | R1 = 4 Ω; R2 = 0.8 Ω; R3 = 1.17 Ω | Alta: sólo R3; media: R2 + R3; baja: R1 + R2 + R3. R total = 6 V/I menos fusible y motor. |
| <span id="p2-75"></span>2.75<br>[![Figura 2.135 del libro](img/cap02/fig-2-135.png){ width="160" style="max-width: none" loading="lazy" }](img/cap02/fig-2-135.png) | Rab = 2 Ω | Cada puente es simétrico (1 Ω): su rama central no conduce y vale 2 ∥ 2 = 1 Ω, nivel por nivel. |

## Mayor extensión

| Problema | Respuesta | Método |
|---|---|---|
| <span id="p2-76"></span>2.76<br>[![Figura 2.136 del libro](img/cap02/fig-2-136.png){ width="160" style="max-width: none" loading="lazy" }](img/cap02/fig-2-136.png) | Rab = 2 Ω | Puentes simétricos anidados: cada uno vale 1 Ω visto desde su entrada; Rab = 1 + 1. |
| <span id="p2-77"></span>2.77 | a) 5 Ω = 20 ∥ 20 ∥ 20 ∥ 20 (4 resistores); b) 311.8 Ω = 300 + 1.8 + 20 ∥ 20 (4 resistores); c) 40 kΩ = 24k + 24k ∥ (24k + 24k) (4 resistores); d) 52.32 kΩ = 56k ∥ 56k + 24k + 300 + 20 (5 resistores) | Búsqueda exhaustiva de combinaciones serie-paralelo con 1, 2, … resistores; la primera exacta. *Nota: Hay otras combinaciones con el mismo número mínimo de resistores; ninguna usa menos.* |
| <span id="p2-78"></span>2.78<br>[![Figura 2.137 del libro](img/cap02/fig-2-137.png){ width="160" style="max-width: none" loading="lazy" }](img/cap02/fig-2-137.png) | vo/vs = $\dfrac{1-\alpha}{2-\alpha}$ | El cursor unido a tierra anula αR; divisor de tensión entre R y (1 − α)R. |
| <span id="p2-79"></span>2.79<br>[![Figura 2.138 del libro](img/cap02/fig-2-138.png){ width="160" style="max-width: none" loading="lazy" }](img/cap02/fig-2-138.png) | Rx = 75 Ω | i = p/v = 40 mA; Rx toma los 3 V restantes. |
| <span id="p2-80"></span>2.80<br>[![Figura 2.139 del libro](img/cap02/fig-2-139.png){ width="160" style="max-width: none" loading="lazy" }](img/cap02/fig-2-139.png) | p 4 Ω = 30 W | Con la misma tensión de salida, p = v²/R: v² = 120 V². *Nota: Se modela el amplificador como una fuente de tensión ideal (sin resistencia interna).* |
| <span id="p2-81"></span>2.81<br>[![Figura 2.140 del libro](img/cap02/fig-2-140.png){ width="160" style="max-width: none" loading="lazy" }](img/cap02/fig-2-140.png) | R1 = 38 kΩ; R2 = 3.333 kΩ | Rp = R2 ∥ 5k = 0.05·Req = 2 kΩ; R1 = Req − Rp. |
| <span id="p2-82"></span>2.82<br>[![Figura 2.141 del libro](img/cap02/fig-2-141.png){ width="160" style="max-width: none" loading="lazy" }](img/cap02/fig-2-141.png) | a) R12 = 88.33 Ω; b) R13 = 108.3 Ω; c) R14 = 100 Ω | Los terminales libres no conducen: serie-paralelo entre los dos elegidos. *Nota: El rectángulo del dibujo es el contorno del encapsulado (la muesca lo indica), no un conductor.* |
| <span id="p2-83"></span>2.83<br>[![Figura 2.142 del libro](img/cap02/fig-2-142.png){ width="160" style="max-width: none" loading="lazy" }](img/cap02/fig-2-142.png) | R1 = 500 Ω; R2 = 360 Ω; I fusible = 49.79 mA; V dispositivo 1 = 8.963 V; V dispositivo 2 = 23.9 V | Divisor R1–R2 diseñado sin la caída del fusible; luego se verifica con ella por análisis nodal. *Nota: Es un diseño posible entre muchos: cualquier corriente de R2 hasta 35 mA respeta el fusible. Los 2 Ω del fusible bajan las tensiones a unos 23.9 V y 8.96 V, menos de 0.5 % de error.* |
