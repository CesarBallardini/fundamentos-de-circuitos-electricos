# Respuestas del capítulo 3: Métodos de análisis

Respuestas de todos los problemas de fin de capítulo, calculadas con las soluciones de
`src/cap03/soluciones_cap03.py` y verificadas por sus pruebas.
No provienen del apéndice de respuestas del libro.
Las magnitudes van en unidades del SI.

## Secciones 3.2 y 3.3

| Problema | Respuesta | Método |
|---|---|---|
| 3.1 | Ix = 3 mA | LCK en el único nodo libre: (v − 9)/1k + v/2k + (v − 6)/4k = 0. |
| 3.2 | v1 = 0 V; v2 = 12 V | LCK en v1 y v2; sistema 2×2. |
| 3.3 | I1 = 4 A; I2 = 2 A; I3 = 1.333 A; I4 = 0.6667 A; vo = 40 V | LCK en vo: 10 − 2 = vo(1/10 + 1/20 + 1/30 + 1/60); luego ley de Ohm. |
| 3.4 | I1 = 4 A; I2 = 2 A; I3 = 1 A; I4 = 2 A | Los dos nodos sólo se acoplan por la fuente de 2 A: LCK en cada uno por separado. |
| 3.5 | vo = 20 V | LCK en el nodo superior: (vo − 30)/2k + (vo − 20)/5k + vo/4k = 0. |
| 3.6 | vo = 8.727 V; I1 = −0.8182 A; I2 = 1.455 A; I3 = −0.6364 A | Supernodo vo–R con vo − vR = 10: (vo − 12)/4 + vo/6 + (vo − 10)/2 = 0. |
| 3.7 | Vx = 5.714 V | LCK: 2 = Vx/10 + Vx/20 + 0.2Vx. |
| 3.8 | vo = 1.111 V | LCK en A y B con vC = 4vo; sistema 2×2. |
| 3.9 | Ib = 79.34 mA | Supernodo A–B con vA − vB = 60Ib e Ib = (24 − vA)/250. |
| 3.10 | Io = −4 A | LCK en L, M y R con Io = vL/8; sistema 3×3. |
| 3.11 | vo = 18.86 V; p 1 Ω = 293.9 W; p 2 Ω = 177.8 W; p 4 Ω = 238 W | LCK en Vo con vT = −12 V: (vo − 36)/1 + vo/2 + (vo + 12)/4 = 0; p = v²/R. |
| 3.12 | Vo = −8.333 V | LCK en A y B con Ix = vA/2; sistema 2×2. |
| 3.13 | v1 = 8 V; v2 = 8 V | LCK en v1 y v2; la corriente de la rama serie es (v1 − v2 − 2)/2. |
| 3.14 | vo = 20 V | LCK en A y B; sistema 2×2. |
| 3.15 | io = 29.45 A; p 6 S = 144.6 W; p 5 S = 129.6 W; p 3 S = 12 W | Supernodo L–M y LCK en R; p = Gv². |
| 3.16 | v1 = 18.86 V; v2 = 6.286 V; v3 = 13 V | v3 = 13 V; supernodo v1–v2 con v1 = 3v2. |
| 3.17 | i1 = 1.731 A | LCK en T y B con io = (60 − vT)/4. *Nota: El enunciado pide i1 y la figura sólo marca io; se toma i1 = io.* |
| 3.18 | v1 = 10 V; v2 = 20 V; v3 = 20 V | Supernodo 1–3 y LCK en el nodo 2. |
| 3.19 | v1 = 10 V; v2 = 4.933 V; v3 = 12.27 V | LCK en v1, v2 y v3; sistema 3×3. |
| 3.20 | v1 = −3 V; v2 = 4.5 V; v3 = −15 V | Un solo supernodo con los tres nodos: v1/4 + v2/1 + v3/4 = 0, v1 − v3 = 12, v1 − v2 = 2(v3/4). |
| 3.21 | v1 = 1 V; v2 = 3 V | Toda la corriente de la fuente llega a v2: v2 = 3 V; con vX = v2 − 3vo, LCK en v1. |
| 3.22 | v1 = −10.91 V; v2 = −100.4 V | LCK en v1 y v2 con vY = −5vo y vo = 12 − v1. |
| 3.23 | vo = 22.34 V | LCK en A y en el supernodo B–C con vB − vC = 2Vo. |
| 3.24 | Vo = 6.857 V | LCK en A, M y B (el nodo C queda fijado por los 2 A); sistema 3×3. |
| 3.25 | v1 = 25.52 V; v2 = 22.05 V; v3 = 14.84 V; v4 = 15.06 V | LCK en los cuatro nodos; G·v = i de 4×4. |
| 3.26 | v1 = −7.192 V; v2 = −2.779 V; v3 = 2.886 V | LCK en v1, v2 y v3 con io = (v1 − v3)/10; sistema 3×3. |
| 3.27 | v1 = 0.8977 V; v2 = 0.375 V; v3 = 1.352 V | LCK en v1, v2 y v3 con io = 4v2; sistema 3×3. |
| 3.28 | va = −5.278 V; vb = 10.28 V; vc = 0.6944 V; vd = −21.87 V | LCK en a, b, c y d (cada fuente en serie con su resistor); sistema 4×4. |
| 3.29 | V1 = −0.7708 V; V2 = 1.209 V; V3 = 2.309 V; V4 = 0.7076 V | LCK en los cuatro nodos; G·v = i de 4×4. |
| 3.30 | vo = 480 V; Io = 3 A | LTK en el lazo 40 Ω–120 V: Io = 120/40; LCK en vo: vo = 80·2Io. *Nota: Los dos conductores verticales cruzan las líneas horizontales de n1 y de vo sin punto ni salto. El libro dibuja un salto en los cruces sin unión (figura 3.77), así que por su convención serían uniones; pero entonces n1 y vo quedarían en cortocircuito con tierra (vo = 0) e Io seguiría valiendo 3 A. Se toman como cruces sin conexión, la única lectura en que vo no se anula.* |
| 3.31 | v1 = 4.97 V; v2 = 4.848 V; v3 = −0.1212 V | Supernodo v1–v2 con v2 − v1 = 4Io = v3 y LCK en v3; vo = v1 − v3. |
| 3.32 | v1 = 2 V; v2 = 12 V; v3 = −8 V | Las tres fuentes de tensión fijan los nodos: v2 = 12, v1 = v2 − 10, v3 = v2 − 20. |

## Secciones 3.4 y 3.5

| Problema | Respuesta | Método |
|---|---|---|
| 3.33 | a) plano = sí; a) lazos = 4; a) lazos del redibujo = {1 Ω, 5 Ω, 3 Ω}, {4 Ω, 6 Ω, 5 Ω}, {2 Ω, 3 Ω, 6 Ω}, {4 Ω, 2 A}; a) contorno exterior = {1 Ω, 2 A, 2 Ω}; b) plano = sí; b) lazos = 3; b) lazos del redibujo = {3 Ω, 5 Ω, 12 V}, {2 Ω, 1 Ω, 5 Ω}, {4 Ω, 12 V, 1 Ω}; b) contorno exterior = {3 Ω, 2 Ω, 4 Ω} | Los dos tienen 4 nodos (el a, un K4 con una rama doble; el b, un K4): basta llevar una rama fuera del contorno para quitar el cruce. *Nota: Todo grafo de 4 nodos es plano. El redibujo se da por sus lazos, cada uno con los elementos de su contorno.* |
| 3.34 | a) plano = sí; a) lazos = 4; a) lazos del redibujo = {1 Ω, 7 Ω, 2 Ω}, {10 V, 5 Ω, 7 Ω}, {4 Ω, 3 Ω, 5 Ω}, {6 Ω, 2 Ω, 3 Ω}; a) contorno exterior = {1 Ω, 10 V, 4 Ω, 6 Ω}; b) plano = sí; b) lazos = 5; b) lazos del redibujo = {8 Ω, 4 Ω, 5 Ω}, {4 A, 7 Ω, 4 Ω}, {1 Ω, 5 Ω, 7 Ω}, {8 Ω, 3 Ω, 6 Ω}, {4 A, 2 Ω, 3 Ω}; b) contorno exterior = {1 Ω, 6 Ω, 2 Ω} | a) es una rueda: B al centro y A–E–C–D en el contorno. b) es un K5 sin la rama M–D: triángulo A–B–C con M adentro y D afuera. *Nota: Con 5 nodos, sólo el K5 completo no es plano, y ninguno de los dos lo es. En b) la línea del 4 Ω toca el lateral derecho sin salto y se toma como unión; si fuera un cruce, el circuito también es plano.* |
| 3.35 | vo = 20 V | LTK en los dos lazos: 7k i1 − 5k i2 = 10, −5k i1 + 9k i2 = 20; vo = 4k i2. |
| 3.36 | vo = 8.727 V; I1 = −0.8182 A; I2 = 1.455 A; I3 = −0.6364 A | LTK: 10 i1 − 6 i2 = 12, −6 i1 + 8 i2 = −10; vo = 6(i1 − i2). |
| 3.37 | vo = 1.111 V | LTK con vo = −2 i1: 6 i1 − i2 = −3, −9 i1 + 6 i2 = 3. |
| 3.38 | Io = −1.45 A | Superlazo i1–i2 con i2 − i1 = 4; i3 = −2 por la fuente de 2 A; LTK en i4; Io = i3 − i4. |
| 3.39 | i1 = 0.8 A; i2 = −0.9 A | LTK con Ix = i1 − i2: 8 i1 − 4 i2 = 10, −6 i1 + 8 i2 = −12. |
| 3.40 | io = 4.286 mA | LTK en los tres lazos; io = i1. *Nota: El puente está equilibrado (6/4 = 6/4): el 2 kΩ no conduce e io = 30/(2k + 10k ∥ 10k).* |
| 3.41 | i = 1.188 A | LTK en los tres lazos; i = i3 − i2. |
| 3.42 | i1 = 0.48 A; i2 = 0.4 A; i3 = 0.44 A | LTK en los tres lazos; sistema 3×3. |
| 3.43 | vab = 53.33 V; io = 1.778 A | LTK en los tres lazos; io = i3 y vab = 30 io. |
| 3.44 | io = −1.733 A | Superlazo i2–i3 con i3 − i2 = 3 y LTK en i1; io = i2 − i1. |
| 3.45 | i = 8.561 A | Superlazo i1–i2 con i2 − i1 = 4 y LTK en i3 e i4; i = i3. |
| 3.46 | i1 = 1.217 A; i2 = 0.1739 A | LTK con vo = 3 i1: 11 i1 − 8 i2 = 12, −2 i1 + 14 i2 = 0. |
| 3.47 | v1 = 10 V; v2 = 4.933 V; v3 = 12.27 V | Las dos fuentes de corriente fijan iA = 5 e iB = 3; LTK en iC, iD, iE; tensiones por ley de Ohm. |
| 3.48 | i 10 kΩ = 0.2957 mA | LTK en los cuatro lazos (en kΩ y mA); la corriente que baja es i2 − i3. |
| 3.49 | vo = 33.78 V; io = 10.67 A | Superlazo de los dos lazos inferiores con i2 − i1 = 2io e io = −i1; LTK en el lazo superior. |
| 3.50 | io = 1.731 A | Superlazo i2–i3 con i3 − i2 = 3io y LTK en i1; io = i1. |
| 3.51 | vo = 20 V | i1 = 5 A; LTK en los dos lazos inferiores; vo = 4(i2 − i3). |
| 3.52 | i1 = 3.5 A; i2 = −0.5 A; i3 = 2.5 A | Superlazo i2–i3 con i3 − i2 = 3 y vo = 2(i1 − i2); LTK en i1. |
| 3.53 | I1 = 1.62 mA; I2 = −1.02 mA; I3 = −2.461 mA; I4 = −3 mA; I5 = −2.423 mA | I4 = −3 mA por la fuente del borde; LTK en los otros cuatro lazos (en kΩ y mA). |
| 3.54 | i1 = 5.25 mA; i2 = 8.5 mA; i3 = 10.25 mA | LTK en los tres lazos (en kΩ y mA). |
| 3.55 | I1 = −1 A; I2 = 0 A; I3 = 2 A | Supernodo TL–TR (vTL − vTR = 10), vBL = 8 V y LCK en X: vTR = 4 V, vX = 8 V. *Nota: Las diagonales se cruzan sin salto: se toma el cruce como nodo, al que llegan las cuatro ramas con I1, I2, I3 y la fuente de 1 A. Se resolvió por nodos, más corto que por lazos.* |
| 3.56 | v1 = 6 V; v2 = 6 V | LTK en los tres lazos; v1 = 2 i3, v2 = 2 i2. |
| 3.57 | R = 3.231 kΩ; V1 = 28 V; V2 = 72 V | Un solo lazo: V2 = 4k·io, V1 = 100 − V2 y R ∥ 3k = V1/io. |
| 3.58 | i1 = −3 A; i2 = 0 A; i3 = 3 A | LTK en los tres lazos; por simetría i2 = 0 e i3 = −i1. |
| 3.59 | vo = 480 V; Io = 3 A | LTK en el lazo B: 40 Io = 120; el lazo C lleva 2Io y vo = 80·2Io. *Nota: Igual que en el 3.30, los cruces de los conductores verticales se toman sin conexión.* |
| 3.60 | p 1 Ω = 2.041 W; p 4 Ω = 18.37 W; p 8 Ω = 5.878 W; p 2 Ω = 4.939 W | io = −i1 e i3 = 0.5io; LTK en los dos lazos inferiores; p = Ri². |
| 3.61 | io/is = −0.3 | i1 = is; LTK en los otros dos lazos con vo = 30(i1 − i2); io = i3. |
| 3.62 | i1 = 2 mA; i2 = 6 mA; i3 = 2 mA | Un superlazo con los tres lazos: 4 i1 + 8 i2 + 2 i3 = 60, i2 − i1 = 4, i2 − i3 = 2 i1. |
| 3.63 | vx = −4 V; ix = 2.105 A | LCK en N: −vx/2 = 3 + vx/4, vx = −4 V; LCK en T con ix = (50 − vT)/10. |
| 3.64 | vo = 1.176 V; io = 0.1961 A | LCK en A y en el supernodo B–M, con io = (vA − vM)/10 y vo = vA − vB. |
| 3.65 | i1 = 2.17 A; i2 = 1.991 A; i3 = 1.812 A; i4 = 2.094 A; i5 = 2.249 A | LTK en los cinco lazos; sistema 5×5. |
| 3.66 | ecuaciones = 30i1 − 4i2 − 6i3 − 2i4 = −12, −4i1 + 30i2 − 2i4 − 6i5 = −16, −6i1 + 18i3 − 4i4 = 30, −2i1 − 2i2 − 4i3 + 12i4 − 4i5 = 0, −6i2 − 4i4 + 18i5 = −32; i1 = −0.2779 A; i2 = −1.049 A; i3 = 1.468 A; i4 = −0.4761 A; i5 = −2.233 A | LTK en los cinco lazos (Ω y V); se resuelve el sistema 5×5. |

## Sección 3.6

| Problema | Respuesta | Método |
|---|---|---|
| 3.67 | ecuaciones = 0.35v1 − 0.25v2 = 3Vo − 2, −0.25v1 + 0.95v2 − 0.5v3 = 0, −0.5v2 + 0.5v3 = 6, con Vo = v2 − v3; Vo = −12 V | G por inspección (diagonal: suma de conductancias; fuera: menos la conductancia común); la fuente dependiente se escribe como fuente y luego se reemplaza Vo. |
| 3.68 | Vo = 32.36 V | Nodal por inspección en A y B (la rama 25 Ω–24 V como fuente de Norton). |
| 3.69 | ecuaciones = 1.75v1 − 0.25v2 − v3 = 20, −0.25v1 + v2 − 0.25v3 = 5, −v1 − 0.25v2 + 1.25v3 = 5 (conductancias en mS, corrientes en mA); v1 = 36.43 V; v2 = 23.57 V; v3 = 37.86 V | G por inspección y vector de fuentes de corriente que entran a cada nodo. |
| 3.70 | ecuaciones = 3V1 = 4 + 4ix, 5V2 = −2 − 4ix, con ix = 2V1; V1 = −0.8 V; V2 = 0.88 V | G diagonal por inspección (no hay conductancia entre V1 y V2); se reemplaza ix. |
| 3.71 | ecuaciones = 9i1 − 4i2 − 5i3 = 10, −4i1 + 7i2 − i3 = −5, −5i1 − i2 + 9i3 = 0; i1 = 2.085 A; i2 = 0.6533 A; i3 = 1.231 A | R por inspección y tensiones de fuente de cada lazo. |
| 3.72 | ecuaciones = 7i1 − 2i2 = 8, −2i1 + 6i2 − 4i3 = 4, −4i2 + 5i3 − i4 = −10, −i3 + 5i4 = −4; i1 = 0.7727 A; i2 = −1.295 A; i3 = −3.33 A; i4 = −1.466 A | R por inspección: en la diagonal, la suma de resistencias del lazo; fuera, menos la compartida. |
| 3.73 | ecuaciones = 9i1 − 3i2 − 4i3 = 6, −3i1 + 8i2 = 4, −4i1 + 6i3 − i4 = 2, −i3 + 2i4 = −3; i1 = 1.584 A; i2 = 1.094 A; i3 = 1.243 A; i4 = −0.8787 A | R por inspección (i2 e i4 no comparten resistor: su borde común es un conductor). |
| 3.74 | lazo 1 = (R1 + R4 + R6)i1 − R4i2 − R6i3 = V1; lazo 2 = −R4i1 + (R2 + R4 + R5)i2 − R5i4 = −V2; lazo 3 = −R6i1 + (R6 + R7 + R8)i3 − R8i4 = V3; lazo 4 = −R5i2 − R8i3 + (R3 + R5 + R8)i4 = V2 − V4 | R por inspección; cada fuente suma si la corriente horaria sale por su borne +. |

## Sección 3.8

| Problema | Respuesta | Método |
|---|---|---|
| 3.75 | i1 = −3 A; i2 = 0 A; i3 = 3 A | Netlist de ngspice (análisis .op); las corrientes de lazo son las de los arcos de 30 Ω. |
| 3.76 | v1 = 0.8977 V; v2 = 0.375 V; v3 = 1.352 V | Netlist de ngspice; la fuente io = 4v2 es una G (fuente de corriente controlada por tensión). |
| 3.77 | V1 = 3.111 V; V2 = 1.444 V | Netlist de ngspice; 2ix = 2(V1/2) es una G de 1 S controlada por V1. |
| 3.78 | v1 = −3 V; v2 = 4.5 V; v3 = −15 V | Netlist de ngspice; 2i = 2(v3/4) es una E de ganancia 0.5 controlada por v3. |
| 3.79 | va = −5.278 V; vb = 10.28 V; vc = 0.6944 V; vd = −21.87 V | Netlist de ngspice (análisis .op). |
| 3.80 | v1 = 116 V; v2 = 36 V; v3 = 20 V; v4 = −5.333 V | Netlist de ngspice; 6Io = 6(−v4/2) es una E de ganancia −3 controlada por v4. |
| 3.81 | v1 = 26.67 V; v2 = 6.667 V; v3 = 173.3 V; v4 = −46.67 V | Netlist de ngspice; 3vx es una E de ganancia 3 controlada por v1 − v4. |
| 3.82 | red = R1 de 1 a 2, R2 de 2 a tierra, R3 de 3 a tierra, R4 de 3 a 4, R5 de 1 a 3; 100 V de 4 a tierra; 4 A que entra a 1; fuente de corriente de 1 a 3 controlada por la corriente del amperímetro de 0 V del nodo 5; fuente de tensión de 3 (+) a 2 (−) controlada por v1 − v3; v1 = $1.15\times 10^{4}$ V; v2 = 4646 V; v3 = 9789 V; v4 = 100 V | Se dibuja un nodo por número y un elemento por línea; las tensiones, por análisis nodal y ngspice. *Nota: El nodo 5 sólo toca la fuente de 0 V: su corriente es nula y la fuente controlada F1 no aporta.* |
| 3.83 | red = fuente de 20 V en el nodo 1; 20 Ω de 1 a 2; del nodo 2 a tierra: 50 Ω, la serie 70 Ω–30 Ω (por el nodo 3) y la fuente de 2 A; v2 = −12.5 V | LCK en el nodo 2 con la serie 70 + 30 Ω; ngspice lo confirma. |

## Sección 3.9

| Problema | Respuesta | Método |
|---|---|---|
| 3.84 | vo = 0.5 V; Io = 0.5 μA | Salida: vo = 50Io·20k = 10⁶ Io; entrada: Io = (vo/100 − 3 mV)/4k; se despeja Io. |
| 3.85 | RL = 9 Ω | p = V²RL/(9 + RL)² es máxima cuando dp/dRL = 0, es decir RL = 9 Ω. *Nota: La condición RL = Rth (máxima transferencia de potencia) se demuestra en el capítulo 4.* |
| 3.86 | vo = −74.72 mV | LTK de entrada: 30 mV = 1k I + 2k·401 I; vo = −400 I·5k. |
| 3.87 | vo/vs = −8 | Dos divisores: v1 = vs·500/2500; vo = −60v1·400/600. |
| 3.88 | vo/vs = −80 | LCK en A y en la salida, con Io = (vA − vo/1000)/2k y vo = −40Io·10k. |
| 3.89 | IB = 30 μA; VCE = 12 V | LTK base–emisor: IB = (3 + 0.7 − VBE)/100k; LTK colector–emisor: VCE = 15 − 1k·βIB. |
| 3.90 | vs = 5.23 V | IE = vo/500, IB = IE/(1 + β); LTK de entrada. |
| 3.91 | IB = 0.6105 μA; VCE = 8.34 V; vo = 0.04908 V | Thevenin de la base (0.75 V, 1.5 kΩ); LTK de entrada con IE = 201 IB; LTK colector–emisor. *Nota: La pila de 3 V no tiene polaridad marcada: se toma su borne + arriba, como la de 9 V.* |
| 3.92 | IB = 12.3 μA; VC = 5.791 V | LTK 12 V → 5 kΩ → 10 kΩ → base–emisor → 4 kΩ, con 101 IB en el 5 kΩ y en el 4 kΩ. |

## Mayor extensión

| Problema | Respuesta | Método |
|---|---|---|
| 3.93 | i1 = 1.333 A; i2 = 1.333 A; i3 = 2.667 A | Nodos A y B: (vA − 24)/4 + vA/2 + (vA + 2vB)/2 + (vA − vB) = 0 y (vB − vA) + vB/8 + vB/4 − (vA + 2vB)/2 = 0. *Nota: Se toma el ejercicio 3.11 como el ejemplo 3.11, que el libro resuelve con PSpice; el problema 3.11 ya se resolvió a mano más arriba.* |
