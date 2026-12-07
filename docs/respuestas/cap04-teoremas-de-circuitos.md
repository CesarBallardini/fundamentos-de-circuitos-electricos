# Respuestas del capítulo 4: Teoremas de circuitos

Respuestas de todos los problemas de fin de capítulo, calculadas con las soluciones de
`src/cap04/soluciones_cap04.py` y verificadas por sus pruebas.
No provienen del apéndice de respuestas del libro.
Las magnitudes van en unidades del SI.

## Sección 4.2

| Problema | Respuesta | Método |
|---|---|---|
| 4.1 | io con 1 V = 0.1 A; io con 10 V = 1 A | Reducción serie-paralelo con 1 V (Req = 1 + 8∥8 = 5 Ω) y linealidad: io crece con la fuente. |
| 4.2 | vo con 1 A = 0.5 V; vo con 1 µA = 0.5 µV | Divisores de corriente en la escalera con 1 A; por linealidad, 1 µA da una tensión un millón de veces menor. |
| 4.3 | a) vo = 0.5 V; a) io = 0.5 A; b) vo = 5 V; b) io = 5 A; c) vo = 5 V; c) io = 0.5 A | Análisis nodal en b y d con vs = 1 V; luego linealidad y escalado de las resistencias. |
| 4.4 | io = 1.5 A | Se supone io = 1 A: hace falta una fuente de 6 A; por linealidad io = 9/6. |
| 4.5 | vo = 4.5 V | Con vo = 1 V la fuente debería valer 3.333 V; por linealidad vo = 15/3.333. |
| 4.6 | experimento 2: Vs = 48 V; experimento 3: Vo = 0.3333 V; experimento 4: Vs = −6 V | Linealidad: Vo = k·Vs con k = 4/12 = 1/3. *Nota: El encabezado de la tabla repite Vs en la columna de salida; se lee como Vo.* |
| 4.7 | Vo = 0.8889 V | Con Vo = 1 V la fuente debería valer 4.5 V; por linealidad Vo = 4/4.5. |

## Sección 4.3

| Problema | Respuesta | Método |
|---|---|---|
| 4.8 | Vo = 4.154 V; Vo por 9 V = 2.077 V; Vo por 3 V = 2.077 V | Superposición: cada fuente sola ve un divisor de tensión hacia el nodo Vo. |
| 4.9 | vo = 7 V; vo por 6 A = 4 V; vo por 18 V = 3 V | Superposición: divisor de corriente para la fuente de 6 A y divisor de tensión para la de 18 V. |
| 4.10 | Vab = 6 V; Vab por 4 V = 1 V; Vab por 2 A = 5 V | Superposición con la fuente dependiente activa; en cada caso, LTK en la única malla: Vab = vx − 3Vab. |
| 4.11 | io = 1.8 A; io por 6 A = 1.6 A; io por 30 V = 0.2 A; vo = 18 V; vo por 6 A = 16 V; vo por 30 V = 2 V | Superposición con la fuente dependiente activa: análisis nodal en L y M para cada fuente. |
| 4.12 | vo = −0.125 V; vo por 12 V = 2 V; vo por 19 V = −7.125 V; vo por 2 A = 5 V | Superposición: análisis nodal en B y C con una fuente por vez. |
| 4.13 | vo = 8.696 V; vo por 2 A = 4.348 V; vo por 4 A = 6.957 V; vo por 12 V = −2.609 V | Superposición: las fuentes de corriente reparten su corriente entre 10 Ω y 8 Ω + 5 Ω; la de 12 V ve el divisor 5/(5 + 8 + 10). |
| 4.14 | vo = 8 V; vo por 20 V = 10 V; vo por 2 A = −3 V; vo por 1 A = 1 V | Superposición: análisis nodal en M y R con una fuente por vez. |
| 4.15 | i = 1.875 A; i por 20 V = 2.5 A; i por 2 A = 0.375 A; i por 16 V = −1 A; p 3 Ω = 10.55 W | Superposición para i; la potencia se calcula con la corriente total (p = 3i²), porque no se superpone. |
| 4.16 | io = 0.1111 A; io por 12 V = 1.333 A; io por 4 A = −0.6667 A; io por 2 A = −0.5556 A | Superposición: análisis nodal en b, c y d con una fuente por vez. |
| 4.17 | vx = −8.571 V; vx por 90 V = 14.29 V; vx por 6 A = −17.14 V; vx por 40 V = −5.714 V | Superposición: análisis nodal en b y c con una fuente por vez. |
| 4.18 | Vo = 11.2 V; Vo por 10 V = 8 V; Vo por 2 A = 3.2 V | Superposición con la fuente dependiente activa: análisis nodal en b y c para cada fuente. |
| 4.19 | vx = −26.67 V; vx por 6 A = −16 V; vx por 4 A = −10.67 V | Superposición con la fuente dependiente activa: LCK en el nodo superior, con vBR = 4ix. |

## Sección 4.4

| Problema | Respuesta | Método |
|---|---|---|
| 4.20 | Vs = 22.86 V; R = 5.714 Ω | Fuentes de corriente en paralelo: 4 A con 10∥20∥40 Ω; de nuevo a fuente de tensión. |
| 4.21 | vo = 8 V; io = 0.6667 A | 12 V con 6 Ω pasa a 2 A ∥ 6 Ω; 4 A en 6∥3 = 2 Ω dan vo; io vuelve al circuito original. |
| 4.22 | i = 0.5556 A | Rama izquierda: −10 V con 10 Ω → −1 A ∥ 10 Ω; rama derecha: 2 A ∥ 10 Ω; 1 A sobre 10∥10∥4. |
| 4.23 | i 8 Ω = 1 A; p 8 Ω = 8 W | 3 A ∥ 10 Ω → 30 V con 10 Ω (18 Ω con el de 8 Ω); 15 V con 3 Ω → 5 A ∥ 3 Ω; LCK en M. |
| 4.24 | Vx = 2.979 V; v 10 Ω vertical = 63.3 V | 40 V con 8 Ω → 5 A ∥ 8 Ω; 3 A ∥ 10 Ω (rama b–c) → 30 V con 10 Ω; LCK en b y c con Vx = 40 − vb. *Nota: El enunciado pide «la tensión» sin nombrarla; se da Vx, la única rotulada, y la tensión del 10 Ω vertical.* |
| 4.25 | vo = −6.6 V | Las tres fuentes de corriente con su resistor en paralelo pasan a fuentes de tensión en serie; queda un lazo de 20 Ω. |
| 4.26 | io = 0.6364 A | 6 A ∥ 2 Ω → 12 V con 2 Ω; 3 A ∥ 5 Ω → 15 V con 5 Ω; LTK en el lazo que queda con la de 20 V. |
| 4.27 | vx = −48 V | Izquierda: 40 V con 8 Ω; derecha: 10 A ∥ 20 Ω → 200 V con 20 Ω; lazo único de 40 Ω. |
| 4.28 | Io = 2 A | La fuente dependiente con el 3 Ω pasa a una fuente de tensión Vo = 4Io en serie que se opone a la caída del 3 Ω; LTK en el lazo. |
| 4.29 | vo = 3 V | La fuente de 3 mA está en serie con el 1 kΩ (las otras ramas van de T a R): vo = 3 mA · 1 kΩ. |
| 4.30 | ix = 0.2548 A | 0.7ix ∥ 10 Ω → fuente 7ix en serie con 10 Ω, y con el 60 Ω, 70 Ω; LCK en b con ix = (12 − vb)/24. |
| 4.31 | vx = 3.652 V | Las dos fuentes de tensión con su resistor en serie pasan a fuentes de corriente; LCK en el nodo central con vb = 12 − vx. |
| 4.32 | ix = 1.6 A | 0.5ix ∥ 10 Ω → fuente 5ix en serie con 10 Ω y el 40 Ω; LCK en b con ix = (60 − vb)/15. |

## Secciones 4.5 y 4.6

| Problema | Respuesta | Método |
|---|---|---|
| 4.33 | a) RTh = 8 Ω; a) VTh = 16 V; b) RTh = 20 Ω; b) VTh = 50 V | a) divisor de tensión y 10∥40; b) LCK en el terminal 1 y 30∥60. |
| 4.34 | VTh = 92 V; RTh = 28 Ω | VTh: tensión de circuito abierto (análisis nodal); RTh: fuentes apagadas, reducción serie-paralelo. |
| 4.35 | VTh = −0.25 V; RTh = 5 Ω; vo = −0.125 V | Thevenin entre los extremos del 5 Ω (RTh = 6∥3 + 12∥4) y divisor de tensión con el 5 Ω. |
| 4.36 | VTh = 10 V; RTh = 8 Ω; i = 0.5 A | Thevenin visto por el 12 Ω: VTh = 40 − 30 V, RTh = 10∥40; i = VTh/(RTh + 12). |
| 4.37 | IN = 0.6667 A; RN = 10 Ω | IN: corriente de cortocircuito (el 12 Ω queda en corto); RN = 12∥(20 + 40). |
| 4.38 | VTh = 19.2 V; RTh = 5 Ω; Vo = 12.8 V | Thevenin visto por el 10 Ω: RTh = 1 + 5∥20; Vo por divisor de tensión. *Nota: El enunciado nombra un RL que la figura no tiene; se toma como carga el 10 Ω, sobre el que está Vo.* |
| 4.39 | VTh = −49.2 V; RTh = 20 Ω | VTh por análisis nodal en L y M; RTh = 16 + 5∥20 (la fuente de 3 A se abre). |
| 4.40 | VTh = 60 V; RTh = 2.857 kΩ | VTh de circuito abierto; RTh con una fuente de prueba de 1 A (hay fuentes dependientes). |
| 4.41 | VTh = −8 V; RTh = 4 Ω; IN = −2 A; RN = 4 Ω | VTh: tensión de circuito abierto (análisis nodal); RTh: fuentes apagadas, reducción serie-paralelo. |
| 4.42 | VTh = 10 V; RTh = 10 Ω | VTh = va − vb por análisis nodal; RTh con las fuentes apagadas, por análisis nodal con 1 A. |
| 4.43 | VTh = 0 V; RTh = 10 Ω; ix = 0 A | Sin el 6 Ω: va = 10 V (divisor) y vb = 10 V (2 A · 5 Ω), RTh = 10∥10 + 5; ix = −VTh/(RTh + 6). |
| 4.44 | a) VTh = 4 V; a) RTh = 3.857 Ω; b) VTh = 15 V; b) RTh = 3.214 Ω | Análisis nodal a circuito abierto; RTh con las fuentes apagadas: 1 + 4∥(5 + 3 + 2) y 5∥(4 + 5). |
| 4.45 | IN = 2 A; RN = 3 Ω | IN: divisor de corriente entre los dos 6 Ω con a-b en corto; RN = 4∥(6 + 6). |
| 4.46 | IN = 2 A; RN = 10 Ω | IN: divisor de corriente entre los dos 10 Ω con a-b en corto; RN = 20∥(10 + 10). *Nota: El pie de la figura 4.101 también menciona este problema; se usa la figura 4.113, que cita el enunciado.* |
| 4.47 | VTh = 1.19 V; RTh = 0.4762 Ω; IN = 2.5 A; RN = 0.4762 Ω | LCK en a; la fuente 2Vx en paralelo equivale a una conductancia de 2 S, así que RTh = 12∥60∥0.5 Ω. |
| 4.48 | IN = 3 A; RN = −4 Ω | VTh de circuito abierto; RTh con una fuente de prueba de 1 A (hay fuentes dependientes). |
| 4.49 | IN = 3.286 A; RN = 28 Ω | IN = VTh/RTh con el equivalente de Thevenin del problema 4.34 (transformación de fuente). |
| 4.50 | IN = −0.4 A; RN = 10 Ω; i = 2.4 A | Norton de la izquierda (RN = 4 + 6); con la fuente de 4 A y el 5 Ω, LCK en a. |
| 4.51 | a) IN = 7 A; a) RN = 2 Ω; b) IN = 12.67 A; b) RN = 1.5 Ω | Corrientes de cortocircuito por análisis nodal; RN = 4∥(6∥3 + 2) y 2∥(4 + 6∥3). |
| 4.52 | VTh = −80 V; RTh = 2 kΩ | Io = 6 V/3 kΩ; la fuente 20Io circula por el 2 kΩ: VTh = −20Io·2 kΩ; RTh = 2 kΩ. |
| 4.53 | IN = 1 A; RN = 3 Ω | VTh de circuito abierto; RTh con una fuente de prueba de 1 A (hay fuentes dependientes). |
| 4.54 | VTh = 2 V; RTh = −16.67 Ω | VTh de circuito abierto; RTh con una fuente de prueba de 1 A (hay fuentes dependientes). |
| 4.55 | IN = −20 mA; RN = 100 kΩ | VTh de circuito abierto; RTh con una fuente de prueba de 1 A (hay fuentes dependientes). |
| 4.56 | IN = −0.3 mA; RN = 20 kΩ; Vo = −0.2857 V | Norton visto por el 1 kΩ: RN = 10 + 2 + 12∥24 kΩ; Vo = IN·(RN∥1 kΩ). *Nota: El pie de la figura 4.83 también menciona este problema; se usa la figura 4.122, que cita el enunciado.* |
| 4.57 | VTh = 166.7 V; RTh = 10 Ω; IN = 16.67 A; RN = 10 Ω | VTh de circuito abierto; RTh con una fuente de prueba de 1 A (hay fuentes dependientes). |
| 4.58 | RTh = $\infty$ | Fuente de prueba en el terminal de carga con vs apagada: la corriente es nula, RTh infinita. *Nota: La carga ve una fuente de corriente ideal (sólo tiene equivalente de Norton, de conductancia nula).* |
| 4.59 | VTh = 40 V; RTh = 22.5 Ω; IN = 1.778 A; RN = 22.5 Ω | Las dos ramas de 60 Ω se reparten los 8 A; VTh = va − vb; con la fuente abierta, RTh = (10 + 20)∥(50 + 40). |
| 4.60 | VTh = 10 V; RTh = 3.333 Ω; IN = 3 A; RN = 3.333 Ω | VTh por análisis nodal (supernodo con las dos fuentes de tensión); RTh = (4 + 6)∥5. |
| 4.61 | VTh = 9.6 V; RTh = 1.2 Ω; IN = 8 A; RN = 1.2 Ω | Análisis nodal en T, a y M; RTh con las fuentes en corto, por análisis nodal con 1 A. |
| 4.62 | VTh = 0 V; RTh = 31.72 Ω | Sin fuentes independientes VTh = 0; RTh con una fuente de prueba de 1 A en a. |
| 4.63 | IN = 0 A; RN = −3.333 Ω | Sin fuentes independientes IN = 0; RN con una fuente de prueba: vo = 2/3 de la tensión aplicada. *Nota: RN es negativa: la fuente dependiente entrega más corriente de la que absorben los resistores.* |
| 4.64 | VTh = 0 V; RTh = −1 Ω | Sin fuentes independientes VTh = 0; con 1 A en a, LCK en m da vm = −2 V y RTh = vm/1 A + 1 Ω. *Nota: RTh es negativa por la fuente dependiente.* |
| 4.65 | VTh = 24 V; RTh = 5 Ω; relación = $V_o = 24 - 5I_o$ (Vo en V, Io en A) | Equivalente de Thevenin visto por la carga: divisor 32·12/16 y RTh = 2 + 4∥12. |

## Sección 4.8

| Problema | Respuesta | Método |
|---|---|---|
| 4.66 | VTh = 2 V; R = 1.6 Ω; p máx = 0.625 W | Thevenin entre los extremos de R: RTh = 2∥(3 + 5); R = RTh y p = VTh²/(4RTh). |
| 4.67 | a) R = 25 Ω; b) p máx = 7.84 W | Thevenin entre T y B: dos divisores de tensión (VTh = 8 − 36 V) y RTh = 80∥20 + 10∥90. |
| 4.68 | R = 0 Ω; p máx 10 Ω = 1.6 W | i del 10 Ω en función de R: i = (80 − 8R)/(30R + 200); su módulo es máximo en R = 0. *Nota: R es la resistencia interna de la fuente, no la carga: la potencia en la carga es máxima con la menor resistencia de fuente posible.* |
| 4.69 | VTh = −243.6 V; RTh = −1.364 kΩ; R = ∣RTh∣ = 1.364 kΩ; p formal VTh²/(4∣RTh∣) = 10.88 W | VTh por análisis nodal en m y n; RTh con una fuente de prueba de 1 A (la fuente dependiente realimenta a través del 22 kΩ). *Nota: Con los datos impresos RTh resulta negativa: la potencia VTh²R/(R + RTh)² crece sin límite cerca de R = ∣RTh∣, así que no hay un máximo finito; se da el valor formal de la fórmula con ∣RTh∣.* |
| 4.70 | VTh = 3 V; R = 104.8 Ω; p máx = 0.02148 W | A circuito abierto Vx = 0 y la fuente dependiente se anula; RTh con una fuente de prueba de 1 A. |
| 4.71 | VTh = −192 V; R = 8 kΩ; p máx = 1.152 W | vo = 2 V por divisor; la fuente −240 V con 10 kΩ y 40 kΩ: VTh por divisor, RTh = 10∥40 kΩ. |
| 4.72 | a) VTh = 40 V; a) RTh = 12 Ω; b) i con 8 Ω = 2 A; c) RL = 12 Ω; d) p máx = 33.33 W | VTh = 4 A·2 Ω + 2 A·6 Ω + 20 V (la corriente de 4 A no circula por el 4 Ω ni el 6 Ω a circuito abierto); RTh = 2 + 4 + 6. |
| 4.73 | VTh = 30 V; R = 10.83 Ω; p máx = 20.77 W | Thevenin entre L y N: dos divisores (40 V y 10 V) y RTh = 10∥20 + 25∥5. |
| 4.74 | RL = $\dfrac{R_1R_2}{R_1+R_2}+\dfrac{R_3R_4}{R_3+R_4}$; VTh = $v_s\left(\dfrac{R_2}{R_1+R_2}-\dfrac{R_4}{R_3+R_4}\right)$; p máx = $\dfrac{V_{Th}^2}{4R_L}$ | Thevenin entre L y N: diferencia de dos divisores de tensión; con vs en corto, R1∥R2 en serie con R3∥R4. |
| 4.75 | R = 1 kΩ | Millman: VTh = 2 V y RTh = R/3; VTh²/(4R/3) = 3 mW. |

## Sección 4.9

| Problema | Respuesta | Método |
|---|---|---|
| 4.76 | VTh = 92 V; RTh = 28 Ω | Análisis nodal en Python y simulación en ngspice (VTh = voc, RTh = voc/isc). *Nota: El libro pide PSpice; se usa ngspice: la prueba simula la netlist problema-4-76.cir a circuito abierto y en corto.* |
| 4.77 | a) VTh = 4 V; a) RTh = 3.857 Ω; b) VTh = 15 V; b) RTh = 3.214 Ω | Análisis nodal en Python y simulación en ngspice (VTh = voc, RTh = voc/isc). *Nota: El libro pide PSpice; se usa ngspice: la prueba simula la netlist problema-4-77.cir a circuito abierto y en corto.* |
| 4.78 | VTh = −80 V; RTh = 2 kΩ | Análisis nodal en Python y simulación en ngspice (VTh = voc, RTh = voc/isc). *Nota: El libro pide PSpice; se usa ngspice: la prueba simula la netlist problema-4-78.cir a circuito abierto y en corto.* |
| 4.79 | VTh = 166.7 V; RTh = 10 Ω | Análisis nodal en Python y simulación en ngspice (VTh = voc, RTh = voc/isc). *Nota: El libro pide PSpice; se usa ngspice: la prueba simula la netlist problema-4-79.cir a circuito abierto y en corto.* |
| 4.80 | VTh = 40 V; RTh = 22.5 Ω | Análisis nodal en Python y simulación en ngspice (VTh = voc, RTh = voc/isc). *Nota: El libro pide PSpice; se usa ngspice: la prueba simula la netlist problema-4-80.cir a circuito abierto y en corto.* |
| 4.81 | VTh = 10 V; RTh = 3.333 Ω | Análisis nodal en Python y simulación en ngspice (VTh = voc, RTh = voc/isc). *Nota: El libro pide PSpice; se usa ngspice: la prueba simula la netlist problema-4-81.cir a circuito abierto y en corto.* |

## Sección 4.10

| Problema | Respuesta | Método |
|---|---|---|
| 4.82 | p = 42.6 W | RTh = voc/isc = 0.6 Ω; i = 12/(0.6 + 2) y p = 2i². |
| 4.83 | VTh = 12 V; RTh = 8 Ω | VTh = voc y RTh = voc/isc. |
| 4.84 | VTh = 12 V; RTh = 0.4444 Ω | i = 10.8/4; la caída interna 1.2 V es RTh·i. |
| 4.85 | a) VTh = 24 V; a) RTh = 30 kΩ; b) Vab con 20 kΩ = 9.6 V | VTh = v + (v/R)·RTh en cada medición: sistema lineal 2×2; luego divisor de tensión. |
| 4.86 | VTh = 18 V; RTh = 10 Ω; a) i con 4 Ω = 1.286 A; b) p máx = 8.1 W | V = VTh − RTh·i con las filas de 8 Ω y 14 Ω; luego i = VTh/(RTh + R) y p = VTh²/(4RTh). *Nota: La tabla da 8 V para R = 2 Ω, pero con 1.5 A la tensión debe ser 3 V (V = iR); la corriente de esa fila coincide con el equivalente (18/12 = 1.5 A).* |
| 4.87 | a) Is = 9.976 mA; a) Rs = 199.5 kΩ; b) lectura con 4 kΩ = 9.779 mA | Divisor de corriente Is·Rs/(Rs + Rm) con Rm = 20 Ω y 2020 Ω; luego Rm = 4020 Ω. *Nota: Se toma el resistor agregado en serie con el amperímetro; en paralelo, los datos llevan a una Rs negativa.* |
| 4.88 | VTh = 72 V; RTh = 44 kΩ; a) Io con 500 Ω = 1.548 mA; b) Io con 0 Ω = 1.565 mA | Thevenin visto por la rama a-b sin el 2 kΩ; Io = VTh/(RTh + 2 kΩ + Ri). *Nota: Se toma el amperímetro en serie con el 2 kΩ, que es la rama de Io.* |
| 4.89 | a) lectura = 100 µA; b) lectura = 100 µA | Análisis nodal con el amperímetro como cortocircuito; en b) la fuente va en la diagonal L–N. *Nota: Las dos lecturas coinciden, como anticipa el teorema de reciprocidad.* |
| 4.90 | R del cursor = 21.3 Ω; fracción del recorrido = 0.213 | Equilibrio del puente: R1/R2 = R3/Rx; la escala del potenciómetro es lineal. |
| 4.91 | a) R1 = 1000 Ω; a) R3 = 200 Ω; b) R1 = 1000 Ω; b) R3 = 2000 Ω | Equilibrio: Rx = Rp·R3/R1; R3/R1 = 10/50 en a) y 100/50 en b). *Nota: Sirve cualquier par con esa razón; se eligió R1 = 1 kΩ.* |
| 4.92 | equilibrado = sí; VTh con 18 kΩ = −20.62 V; R = 6.398 kΩ; p máx = 16.62 mW | Equilibrio: 3k·10k = 6k·5k. Con 18 kΩ, Thevenin entre a y b (el 2 kΩ de la fuente entra en RTh). |

## Mayor extensión

| Problema | Respuesta | Método |
|---|---|---|
| 4.93 | ix = $\dfrac{v_s}{R_s + (1+\beta)R_o}$ | Transformación de la fuente dependiente y LTK en el único lazo. |
| 4.94 | a) Rs = 700 Ω; a) Rp = 114.3 Ω; b) i con 50 Ω = 10 mA | Divisor de tensión y resistencia de salida; en b) Thevenin de 1.5 V y 100 Ω con la carga. |
| 4.95 | VTh = 5.333 V; RTh = 66.67 kΩ | Resistencia del voltímetro = sensibilidad × escala; sistema lineal 2×2 en VTh y RTh. |
| 4.96 | VTh = 5.143 V; RTh = 37.14 Ω; a) R = 20 Ω; b) R = 0 Ω; b) i máx = 0.1385 A | Thevenin entre 3 y 2; a) divisor Vo = VTh·R/(R + RTh) = 1.8 V; b) la corriente VTh/(R + RTh) es máxima con R = 0. |
| 4.97 | VTh = 4.8 V; RTh = 2.4 kΩ | Divisor de tensión entre B y E; RTh = 6∥4 kΩ con la fuente de 12 V en corto. |
| 4.98 | i 40 Ω = 0.1984 A; p 40 Ω = 1.575 W | Análisis nodal en los vértices del galvanómetro (T y B). *Nota: La figura no marca la polaridad de la batería; se da el módulo de la corriente.* |
