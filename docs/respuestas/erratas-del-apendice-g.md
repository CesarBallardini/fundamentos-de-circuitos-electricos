# Erratas del apéndice G

Cada capítulo se resuelve primero sin mirar el apéndice G del libro, «Respuestas a los problemas con número impar».
Después, cada respuesta propia se compara con la impresa. Cuando no coinciden, se rehace el planteo desde el
enunciado y la figura; el apéndice nunca cambia una solución, sólo un error propio hallado así la corrige. Esta
página reúne lo que la comparación encontró en el apéndice, para los 19 capítulos. Las diferencias de redondeo
(unas pocas unidades en la última cifra impresa) no figuran.

Cada número de problema lleva a su respuesta.

## Respuestas impresas con error

### Capítulo 1

| Problema | Qué imprime el apéndice G | Lo que corresponde al enunciado |
|:--|:--|:--|
| [1.3](cap01-conceptos-basicos.md#p1-3) | En d), q = −e^(−30t)[0.16 cos 40t + 0.12 sen 40t] C. | q = 0.16 − e^(−30t)(0.16 cos 40t + 0.12 sen 40t) C: lo impreso vale −0.16 C en t = 0 y el enunciado fija q(0) = 0; falta la constante de integración. |
| [1.13](cap01-conceptos-basicos.md#p1-13) | 164.5 mW y 78.34 mJ. | Con la tensión del enunciado (10 sen 4πt V), 597.6 mW y 45.23 mJ; lo impreso corresponde a v = 2 cos 4πt V. |
| [1.15](cap01-conceptos-basicos.md#p1-15) | En a), 1.297 C. | 1.473 C, la carga entre 0 y 2 s que pide el enunciado; lo impreso es la carga entre 0 y 1 s. |
| [1.17](cap01-conceptos-basicos.md#p1-17) | 70 W. | 115 W, con p1 = −250 W del enunciado; lo impreso resulta de p1 = −205 W, con los dígitos permutados. |

### Capítulo 2

| Problema | Qué imprime el apéndice G | Lo que corresponde al enunciado |
|:--|:--|:--|
| [2.63](cap02-leyes-basicas.md#p2-63) | 0.4 Ω, con ≅ 1 W. | 0.04 Ω: 0.2 V entre 4.998 A. La potencia impresa, ≅ 1 W, es la de 0.04 Ω; con 0.4 Ω serían 10 W. |
| [2.75](cap02-leyes-basicas.md#p2-75) | a) 19.9 kΩ y b) 20 kΩ. | Rab = 2 Ω: el problema no tiene incisos y sus resistores son de 1 Ω, así que lo impreso es la respuesta de otro problema. Cada puente es simétrico y vale 1 Ω. |

### Capítulo 3

| Problema | Qué imprime el apéndice G | Lo que corresponde al enunciado |
|:--|:--|:--|
| [3.27](cap03-metodos-de-analisis.md#p3-27) | 625 mV, 375 mV y 1.625 V. | v1 = 0.8977 V, v2 = 375 mV y v3 = 1.352 V, con la fuente dependiente io de la figura 3.76 (io = 4v2, la corriente del resistor de 4 S); lo impreso es la solución con una fuente de 3io. |
| [3.53](cap03-metodos-de-analisis.md#p3-53) | I4 = 3 mA. | −3 mA: la fuente de 3 mA del borde apunta hacia arriba y el lazo I4 es horario. Las otras cuatro corrientes impresas son las que resultan con −3 mA. |
| [3.59](cap03-metodos-de-analisis.md#p3-59) | vo = −1.344 kV e Io = −5.6 A. | vo = 480 V e Io = 3 A: en la figura 3.79 los dos conductores verticales bajan hasta tierra y se cruzan sin unión. Lo impreso supone esos conductores unidos a n1 y a vo y sin llegar a tierra. |
| [3.79](cap03-metodos-de-analisis.md#p3-79) | vd = −26.88 V. | −21.875 V: con los propios va, vb y vc impresos, la LCK en d sólo se cumple con ese valor. |
| [3.91](cap03-metodos-de-analisis.md#p3-91) | VCE = 8.641 V. | 8.340 V (8.341 V con los IB y vo impresos, que son correctos): un dígito cambiado. |

### Capítulo 5

| Problema | Qué imprime el apéndice G | Lo que corresponde al enunciado |
|:--|:--|:--|
| [5.5](cap05-amplificadores-operacionales.md#p5-5) | 0.9999990. | 0.9999900 con A = 10⁵; el valor impreso corresponde a A = 10⁶. |

### Capítulo 6

| Problema | Qué imprime el apéndice G | Lo que corresponde al enunciado |
|:--|:--|:--|
| [6.65](cap06-capacitores-e-inductores.md#p6-65) | En b), 80 J. | 0.5 mJ: 80 J es toda la energía almacenada en los reactores, no la que recibe la caja (∫v·i dt, con v de milivolts). Las corrientes que el mismo apéndice da en c) llevan a 0.5 mJ. |
| [6.69](cap06-capacitores-e-inductores.md#p6-69) | La figura G.8 rotula los ejes en V y s. | Los números de la figura son correctos, pero en µV y ms. |

### Capítulo 7

| Problema | Qué imprime el apéndice G | Lo que corresponde al enunciado |
|:--|:--|:--|
| [7.25](cap07-circuitos-de-primer-orden.md#p7-25) | La figura G.14 b) vuelve a 0 en t = 8. | Para t > 8 la señal vale 3 + 4 − 8 = −1; la figura no dibuja ese nivel, aunque marca −1 en el eje. |
| [7.45](cap07-circuitos-de-primer-orden.md#p7-45) | (4 − 3e^(−14.286t)) u(t) V. | Con los 40 Ω de la figura 7.112, vo = 0.01198 + 0.988e^(−33.2t) V; lo impreso corresponde a 40 kΩ (τ = 70 ms). |
| [7.67](cap07-circuitos-de-primer-orden.md#p7-67) | 5e^(−100t/3) u(t) A. | El número es correcto, pero vo es una tensión: 5e^(−100t/3) u(t) V. |
| [7.73](cap07-circuitos-de-primer-orden.md#p7-73) | −6e^(−5t) u(t) A. | El número es correcto, pero vo es una tensión: −6e^(−5t) u(t) V. |

### Capítulo 8

| Problema | Qué imprime el apéndice G | Lo que corresponde al enunciado |
|:--|:--|:--|
| [8.33](cap08-circuitos-de-segundo-orden.md#p8-33) | [20 + 0.001125e^(−4.95t) − 10.001e^(−0.05t)] V. | 20 − 10.21e^(−0.05051t) + 0.2052e^(−4.949t) V: al abrir, iL = 2 A sale del capacitor y dv/dt(0+) = −0.5 V/s; lo impreso usa +0.5 V/s. |
| [8.39](cap08-circuitos-de-segundo-orden.md#p8-39) | [30 + (0.021e^(−47.33t) − 6.021e^(−0.167t))] V. | −6 + 6.021e^(−0.1672t) − 0.02105e^(−47.83t) V: el valor final es 24 − 30 = −6 V, la raíz rápida es −47.83 y v(0) = 0 porque las fuentes entran en t = 0; lo impreso da v(0) = 24 V. |
| [8.43](cap08-circuitos-de-segundo-orden.md#p8-43) | C = 2.392 mF. | 2.075 mF, con ω0² = ωd² + α² = 964; lo impreso usa ωd² − α² = 836. |
| [8.53](cap08-circuitos-de-segundo-orden.md#p8-53) | 0.125 como coeficiente de di/dt. | 1.25 = 1/(RC) = 1/(80 · 0.01): la coma está desplazada. Los otros dos coeficientes son correctos. |
| [8.59](cap08-circuitos-de-segundo-orden.md#p8-59) | −32te^(−t) V. | −32te^(−2t) V: α = R/2L = 2 s⁻¹, igual a ω0 (amortiguamiento crítico). |
| [8.71](cap08-circuitos-de-segundo-orden.md#p8-71) | La figura G.19: −60 V en t = 0, unos −7 V en 1 s y 12 V en 4 s. | Con la fuente de 13 A hacia arriba (figura 8.116), v(0+) = 60 V y v tiende a 30 V: v = 30 + 20.67e^(−0.2387t) + 9.335e^(−10.47t) V. La curva impresa es la del circuito con esa fuente invertida. |
| [8.77](cap08-circuitos-de-segundo-orden.md#p8-77) | La figura G.22 dibuja la fuente de 5 V con el − en el nodo 4. | El + va en el nodo 4: la fuente de 5 A circula en sentido horario en su malla y, por la regla del ejemplo 8.15, el dual lleva v4 = +5 V. |
| [8.83](cap08-circuitos-de-segundo-orden.md#p8-83) | La ecuación sin término en v. | Falta v/(LC): d²v/dt² + (R/L) dv/dt + v/(LC) + (R/LC) iD + (1/C) diD/dt = vs/(LC). |

### Capítulo 9

| Problema | Qué imprime el apéndice G | Lo que corresponde al enunciado |
|:--|:--|:--|
| [9.21](cap09-senoides-y-fasores.md#p9-21) | a) f(t) = 8.324 cos(30t + 34.86°); c) h(t) = 1.2748 cos(40t − 168.69°), sin término constante. | a) 8.324 cos(2t + 34.86°): las senoides del enunciado son de 2t. c) 1.25 + 1.275 cos(40t − 168.7°): la integral parte de 0, así que h(0) = 0 exige la constante 1.25; sin ella, h(0) = −1.25. |
| [9.23](cap09-senoides-y-fasores.md#p9-23) | a) 43.49 cos(ωt − 6.59°) V. | 43.59 cos(ωt − 6.59°) V: 50∠30° + 30∠−90° = 43.30 − j5. Un dígito cambiado; el ángulo es correcto. |

### Capítulo 10

| Problema | Qué imprime el apéndice G | Lo que corresponde al enunciado |
|:--|:--|:--|
| [10.11](cap10-analisis-senoidal-en-estado-estable.md#p10-11) | 199.5∠86.89° mA. | 269.1∠−47.73° mA, de dos soluciones nodales independientes de la figura 10.60; ninguna variante de signos o de valores de la figura da lo impreso. |
| [10.41](cap10-analisis-senoidal-en-estado-estable.md#p10-41) | El término 3.578 sen(4t + 25.56°). | 3.578 sen(4t + 26.57°): en ω = 4 la ganancia es 0.8944∠26.57°. Un dígito cambiado; la amplitud es correcta. |
| [10.55](cap10-analisis-senoidal-en-estado-estable.md#p10-55) | En a), ZN = ZTh = 22.63∠−63.43° Ω. | 22.36∠−63.43° Ω (10 − j20 Ω): dígitos traspuestos. Los VTh e IN impresos son correctos y confirman 22.36. |
| [10.81](cap10-analisis-senoidal-en-estado-estable.md#p10-81) | 11.27∠128.1° V. | 28.25∠18.74° V; lo impreso se obtiene con la fuente de corriente invertida y los signos de −j2 Ω y j4 Ω intercambiados. |
| [10.83](cap10-analisis-senoidal-en-estado-estable.md#p10-83) | 6.611 cos(1000t − 159.2°) V. | 6.638 cos(1000t + 20.0°) V, de dos soluciones nodales independientes de la figura 10.125; ninguna variante simple de signos da lo impreso. |
| [10.87](cap10-analisis-senoidal-en-estado-estable.md#p10-87) | 15.91∠169.6° V, 5.172∠−138.6° V y 2.27∠−152.4° V. | 15.91∠−10.43° V, 5.174∠41.42° V y 2.272∠27.61° V: lo impreso tiene las tres tensiones con el signo opuesto, como si las dos fuentes estuvieran invertidas. |

### Capítulo 11

| Problema | Qué imprime el apéndice G | Lo que corresponde al enunciado |
|:--|:--|:--|
| [11.47](cap11-analisis-de-potencia-de-ca.md#p11-47) | En b), potencia reactiva = 226.3 VAR. | −226.3 VAR (capacitiva): la S que imprime el mismo inciso, 226.3 − j226.3 VA, ya lo indica; falta el signo. |
| [11.67](cap11-analisis-de-potencia-de-ca.md#p11-67) | 2.904 mW. | 3.000 mW: el inversor tiene Zent = 8 + j6 Ω y Zf = 10 Ω ∥ (−j5 Ω) = 2 − j4 Ω, así que ∣Vo∣ = 0.2683 V y P = ½∣Vo∣²/12 Ω. |
| [11.69](cap11-analisis-de-potencia-de-ca.md#p11-69) | En b), 295.1 W. | 590.2 W: la figura rotula la fuente 120 V rms, y lo impreso es la mitad, como si la tensión fuera de pico. |
| [11.75](cap11-analisis-de-potencia-de-ca.md#p11-75) | En c), «no es necesaria ninguna corrección». | Nada: el enunciado de esta edición sólo pide a) y b); el inciso c) es de otra edición. |
| [11.79](cap11-analisis-de-potencia-de-ca.md#p11-79) | 50 mW. | −50 mW: con las marcas ± del wattímetro de la figura 11.94, la potencia va hacia la izquierda, desde la fuente dependiente; falta el signo. |
| [11.91](cap11-analisis-de-potencia-de-ca.md#p11-91) | fp = 0.9775. | 0.8182 = 2700/(220 · 15). Los 104 µF impresos corresponden a Q = 1897 VAR, es decir, a ese mismo fp de 0.8182. |

### Capítulo 12

| Problema | Qué imprime el apéndice G | Lo que corresponde al enunciado |
|:--|:--|:--|
| [12.13](cap12-circuitos-trifasicos.md#p12-13) | 3744 W. | 3755 W: con ZY = 3 − j2 Ω por fase, IL = 20.43 A (como imprime el apéndice) y P = 3·IL²·3 Ω; ni la IL redondeada da lo impreso. |
| [12.27](cap12-circuitos-trifasicos.md#p12-27) | 91.79 V. | 159.0 V: se pide la tensión de línea en la carga, y 91.79 V es la de fase (línea-neutro); falta el factor √3. |
| [12.31](cap12-circuitos-trifasicos.md#p12-31) | En b), 18.04 A. | 54.13 A: cada fase de la delta lleva Ip = 31.25 A e IL = √3·Ip; lo impreso divide por √3 en lugar de multiplicar. |
| [12.35](cap12-circuitos-trifasicos.md#p12-35) | En a), 14.61 − j5.953 A. | ∣IL∣ = 9.109 A: lo impreso divide la tensión de línea por la impedancia por fase, en lugar de la de fase. La S que imprime b) corresponde a 9.109 A. |
| [12.45](cap12-circuitos-trifasicos.md#p12-45) | 2.109∠24.83° kV. | 3.363 kV de línea en el generador: lo impreso suma la caída en la línea a los 440 V, tomados como tensión de fase, y mezcla tensión de línea y de fase. |
| [12.63](cap12-circuitos-trifasicos.md#p12-63) | 18.67∠158.9° A y 12.38∠144.1° A. | 18.67∠−21.10° A y 12.38∠−35.95° A: los módulos coinciden, pero lo impreso tiene 180° de más, como si las fuentes de la figura 12.69 estuvieran invertidas. |
| [12.65](cap12-circuitos-trifasicos.md#p12-65) | 11.02∠12° A, 11.02∠−108° A y 11.02∠132° A. | 11.40∠8.67° A, 11.40∠−111.33° A y 11.40∠128.67° A, por fase y por mallas; lo impreso no se obtiene ni omitiendo la impedancia de la fuente o la de la línea. |
| [12.71](cap12-circuitos-trifasicos.md#p12-71) | En b), 8335 VA. | 7451 VA: S = 7398.4 − j883.2 VA. Lo impreso tampoco es la suma de los ∣S∣ de las fases (8550 VA); la suma de las lecturas de a) sí da P. |
| [12.83](cap12-circuitos-trifasicos.md#p12-83) | 183.42 A. | 238.3 A: el motor toma 94.23 kW con fp 0.707 y, con el calefactor, ∣S∣ = 198.1 kVA a 480 V. |

### Capítulo 13

| Problema | Qué imprime el apéndice G | Lo que corresponde al enunciado |
|:--|:--|:--|
| [13.11](cap13-circuitos-magneticamente-acoplados.md#p13-11) | 461.9 cos(600t − 80.26°) mA. | 1.074 cos(600t − 65.98°) A, de dos soluciones independientes; ninguna de 24 combinaciones de signos de los puntos, de las fuentes y de la fase de vs da lo impreso. |
| [13.13](cap13-circuitos-magneticamente-acoplados.md#p13-13) | 4.308 + j6.538 Ω. | 4.308 + j4.538 Ω: Z = 4 + j5 + 4/(4 + j6); el dígito de las unidades de la parte imaginaria está cambiado. |
| [13.15](cap13-circuitos-magneticamente-acoplados.md#p13-15) | IN = 1.404∠9.44° A. | 0.6871∠6.37° A, que también se obtiene de VTh/ZN; lo impreso no resulta de ninguna lectura de los puntos. ZN = 1 + j19.5 Ω es correcta. |
| [13.23](cap13-circuitos-magneticamente-acoplados.md#p13-23) | 5.068 cos(10t + 52.54°) A, 2.719 cos(10t − 100.89°) A y 15.02 J. | 3.082 cos(10t + 40.73°) A, 2.367 cos(10t − 99.46°) A y 0.995 J. Las corrientes impresas tampoco dan 15.02 J, sino unos 1.45 J. |
| [13.27](cap13-circuitos-magneticamente-acoplados.md#p13-27) | 174.05 mW. | 11.61 W: el nodo del resistor de 50 Ω queda en 34.07 V de pico, y P = ½·34.07²/50. |
| [13.29](cap13-circuitos-magneticamente-acoplados.md#p13-29) | 130.5 mJ. | 131.75 mJ en t = 1.5 s (131.81 mJ con k redondeado a 0.984); lo impreso requiere un error de fase de unos 2.6°. El k = 0.984 es correcto. |
| [13.47](cap13-circuitos-magneticamente-acoplados.md#p13-47) | 3.934 cos(3t + 59.93°) V. | 2.656 cos(3t + 5.48°) V, de dos soluciones nodales independientes. |
| [13.63](cap13-circuitos-magneticamente-acoplados.md#p13-63) | I3 = 0.6325∠161.6° A. | 0.6325∠−161.57° A (I3 = −0.6 − j0.2 A): falta el signo menos del ángulo, y ningún sentido de la malla da lo impreso. |
| [13.69](cap13-circuitos-magneticamente-acoplados.md#p13-69) | (1.2 − j2) kΩ y 5.333 W. | 300 − j500 Ω con N2 = 600 vueltas, como dice el enunciado (lo impreso corresponde a N2 = 200), y 48 W, que no depende de las vueltas; 5.333 W = 40²/300 resulta de dividir la fuente en lugar de reflejar la impedancia. |
| [13.73](cap13-circuitos-magneticamente-acoplados.md#p13-73) | En b), 8.66∠156.87° A y 5∠−83.13° A; en c), 1.8 kW. | I2 = 15∠−83.13° A, Ic = 25.98∠−173.13° A y 16.2 kW, con fuentes de 450 V de fase. Lo impreso aplica dos veces la relación 3:1 (1.8 = 16.2/9) y no respeta el desfase de 30° de la conexión Δ-Y. |
| [13.79](cap13-circuitos-magneticamente-acoplados.md#p13-79) | I3 = 1.336∠−54.92° A. | 1.336∠125.09° A, en el sentido de la flecha de la figura; lo impreso es la corriente opuesta. I1 e I2 son correctas. |
| [13.81](cap13-circuitos-magneticamente-acoplados.md#p13-81) | 104.5∠13.96° mA, 29.54∠−143.8° mA y 208.8∠24.4° mA. | 27.61∠−87.37° mA, 7.738∠101.02° mA y 13.79∠−73.03° mA, a 100 Hz; con 120 V sobre impedancias de varios kΩ, I1 no puede llegar a 104.5 mA. Ninguna lectura de los puntos ni ω = 100 rad/s da lo impreso. |
| [13.83](cap13-circuitos-magneticamente-acoplados.md#p13-83) | 1.08∠33.91° A y 15.14∠−34.21° V. | Ix = 0.6141∠37.77° A y Vx = 7.132∠28.01° V, reflejando el segundo transformador (16 + j8 Ω). |

### Capítulo 14

| Problema | Qué imprime el apéndice G | Lo que corresponde al enunciado |
|:--|:--|:--|
| [14.27](cap14-respuestas-en-frecuencia.md#p14-27) | R = 1 Ω, L = 0.1 H y C = 25 mF. | Con R = 1 Ω y L = 0.1 H, C = 6.25 mF, para resonar en 40 rad/s; el diseño impreso resuena en 20 rad/s. |
| [14.31](cap14-respuestas-en-frecuencia.md#p14-31) | 8.796 ×10⁶ rad/s. | 0.5 rad/s = ω0/Q, cualquiera sea el diseño; lo impreso (2π·1.4 MHz) no se deduce del enunciado ni es la respuesta del 14.32. |
| [14.33](cap14-respuestas-en-frecuencia.md#p14-33) | 14.21 µH y 56.84 pF. | Es la respuesta del 14.34, correcta para ese problema. El 14.33 pide el ancho de banda y las frecuencias de media potencia: 50 krad/s, 5.975 ×10⁶ rad/s y 6.025 ×10⁶ rad/s. |
| [14.35](cap14-respuestas-en-frecuencia.md#p14-35) | 40 Ω, 2.5 µH, 10 µF, 2.5 krad/s, 198.75 krad/s y 202.25 krad/s. | Es la respuesta del 14.36, y en ella ω2 = ω1 + B = 201.25 krad/s, no 202.25: un dígito cambiado. El 14.35 pide ω0 = 1443 rad/s, B = 3.333 rad/s y Q = 433.0. |
| [14.37](cap14-respuestas-en-frecuencia.md#p14-37) | 1/√(LC − R²C²). | Es la respuesta del 14.38, correcta para ese problema. El 14.37 repite el 14.25 con los elementos en paralelo: ω0 = 5 krad/s, con ∣Z∣ = 2 kΩ en la resonancia. |
| [14.39](cap14-respuestas-en-frecuencia.md#p14-39) | 19.89 nF, 164.45 µH, 552.9 krad/s, 25.13 krad/s y 22. | Es la respuesta del 14.40, y en ella ω0 es la media aritmética de las frecuencias de corte; la resonancia exacta, √(ω1ω2), da 552.78 krad/s y L = 164.50 µH. El 14.39 pide la resonancia del circuito tanque: 4841 rad/s (770.5 Hz). |
| [14.41](cap14-respuestas-en-frecuencia.md#p14-41) | 1.5811 rad/s, 0.1976 y 8 rad/s; 5 krad/s, 20 y 250 rad/s. | Es la respuesta del 14.42, correcta para ese problema. El 14.41 pide ω0 = 1826 rad/s, Q = 912.9 y B = 2 rad/s, y en b) C = 20 µF. |
| [14.43](cap14-respuestas-en-frecuencia.md#p14-43) | 2.357 krad/s y 1 Ω. | Es la respuesta del 14.44, correcta para ese problema. El 14.43 pide las resonancias de los dos circuitos de la figura 14.82: √(1/(LC) − R²/L²) y 1/√(LC). |
| [14.45](cap14-respuestas-en-frecuencia.md#p14-45) | jω/(2(1 + jω)²) y 0.25. | Es la respuesta del 14.46, correcta para ese problema. El 14.45 pide ω0 = 1414 rad/s, B = 1.067 rad/s y Q = 1326. |
| [14.59](cap14-respuestas-en-frecuencia.md#p14-59) | B = 2.408 krad/s. | 2.4 krad/s = R/L, con los 2.4 Ω del equivalente de Thevenin; las frecuencias de media potencia, calculadas numéricamente, dan el mismo valor. |
| [14.73](cap14-respuestas-en-frecuencia.md#p14-73) | 9.6 MΩ, 32 µH y 0.375 pF. | 15 Ω, 50 µH y 0.24 F: se piden los valores que, escalados, dan 12 kΩ, 40 µH y 300 nF; lo impreso escala en sentido contrario. |
| [14.77](cap14-respuestas-en-frecuencia.md#p14-77) | En c), 8 mH y 7.81 pF. | 0.8 mH y 78.1 pF, con Km = 40 y Kf = 10⁵: cada valor impreso está desplazado en un factor 10. |
| [14.87](cap14-respuestas-en-frecuencia.md#p14-87) | f0 = 1.2 Hz. | 0.819 Hz: H(s) = s³/(s³ + 6s² + 5s + 1) vale 1/√2 en 5.147 rad/s, y en 1.2 Hz ya vale 0.827; la propia figura G.34 cruza 0.707 antes de 1 Hz. |

### Capítulo 15

| Problema | Qué imprime el apéndice G | Lo que corresponde al enunciado |
|:--|:--|:--|
| [15.9](cap15-introduccion-a-la-transformada-de-laplace.md#p15-9) | En a), e⁻²ˢ/s² − 2e⁻²ˢ/s². | e⁻²ˢ/s² − 2e⁻²ˢ/s: (t − 4)u(t − 2) = (t − 2)u(t − 2) − 2u(t − 2), y el escalón se transforma con 1/s, no 1/s². |
| [15.17](cap15-introduccion-a-la-transformada-de-laplace.md#p15-17) | (2 − e⁻ˢ + e⁻²ˢ)/s. | (2 − e⁻ˢ − e⁻²ˢ)/s: la figura 15.29 da f = 2u(t) − u(t − 1) − u(t − 2); el último escalón tiene el signo cambiado. |
| [15.23](cap15-introduccion-a-la-transformada-de-laplace.md#p15-23) | En b), el numerador 2(1 − e⁻²ˢ) − 4se⁻²ˢ(s + s²). | 2(1 − e⁻²ˢ) − 4e⁻²ˢ(s + s²), sobre s³(1 − e⁻²ˢ): el segundo término tiene un factor s de más. |
| [15.41](cap15-introduccion-a-la-transformada-de-laplace.md#p15-41) | El tramo 16 − 8t para 2 < t < 6. | 32 − 8t: con 16 − 8t la convolución saltaría en t = 2 y en t = 6, y una integración numérica da 32 − 8t. Los demás tramos son correctos. |
| [15.49](cap15-introduccion-a-la-transformada-de-laplace.md#p15-49) | En b), una expresión con un paréntesis sin cerrar. | ½(t cos t + sen t) u(t), que coincide con la integral numérica; ningún cierre del paréntesis da esa función. |

### Capítulo 16

| Problema | Qué imprime el apéndice G | Lo que corresponde al enunciado |
|:--|:--|:--|
| [16.3](cap16-aplicaciones-de-la-transformada-de-laplace.md#p16-3) | i(t) = 8/3 + (52/3)e^(−15t), en A. | Los mismos números, pero en mA: la fuente is = 4u(t) + 2δ(t) está en mA. |
| [16.5](cap16-aplicaciones-de-la-transformada-de-laplace.md#p16-5) | io(t) = e^(−2t) − (2/√7) sen(√7t/2) A. | e^(−2t) − (2/√7)e^(−t/2) sen(√7t/2) A: los polos complejos de Io(s) son −1/2 ± j√7/2, y al seno le falta la exponencial. |
| [16.15](cap16-aplicaciones-de-la-transformada-de-laplace.md#p16-15) | Vx(s) = −5s(s² + 20)/(s(s + 2)(s² + 0.5s + 40)). | −5(s² + 20)/((s + 2)(s² + 0.5s − 40)): el análisis nodal da − 40 en el último factor, y la red tiene un polo en s = +6.079 (es inestable). |
| [16.21](cap16-aplicaciones-de-la-transformada-de-laplace.md#p16-21) | vo(t) = (20/3)[1 − e^(−t) cos 0.7071t − 1.414e^(−t) sen 0.7071t] V, de segundo orden. | 20 − 19.6e^(−0.3395t) − e^(−0.08025t)(0.4043 cos 1.714t + 3.899 sen 1.714t) V: la red tiene dos capacitores y una bobina, así que la respuesta es de tercer orden, y en continua los 10 A pasan por los 2 Ω (vo(∞) = 20 V). |
| [16.23](cap16-aplicaciones-de-la-transformada-de-laplace.md#p16-23) | i(t) = (6 − 6e^(−4t) cos 2t − 11.37e^(−4t) sen 2t) A. | 4 − e^(−4t)(6 cos 2t + 11.37 sen 2t) A: en régimen la bobina pone en corto la fuente de 4 A, y con la constante 6 resulta i(0) = 0 en lugar de −2 A. v(t) coincide. |
| [16.27](cap16-aplicaciones-de-la-transformada-de-laplace.md#p16-27) | I1(s) = 20(s + 1)/((s + 3)(3s² + 4s + 1)) e I2(s) = 10(s + 1)/((s + 3)(3s² + 4s + 1)). | I1(s) = 20(s + 1)/((s + 3)(3s² + 8s + 1)) e I2(s) = −10(s − 1)/((s + 3)(3s² + 8s + 1)): las dos corrientes entran por los puntos de la figura 16.61, así que el término mutuo suma; lo impreso corresponde al mutuo restando. |
| [16.41](cap16-aplicaciones-de-la-transformada-de-laplace.md#p16-41) | iL(t) = (2 + (8/3)e^(−t) − (14/3)e^(−4t)) A. | (8/3)e^(−t) − (14/3)e^(−4t) A, sin la constante: la fuente 2e^(−t) se extingue, así que iL(∞) = 0, y con el 2 no se cumple iL(0) = −2 A. |
| [16.49](cap16-aplicaciones-de-la-transformada-de-laplace.md#p16-49) | A = [0, 1; −6, −5], B = [1; −3], C = [1, 0], D = 0. | Con esa A y esa C se requiere B = [1; −4]: la B impresa da H(s) = (s + 2)/(s² + 5s + 6), que corresponde a z′ + 2z en el segundo miembro, no a z′ + z. Este sitio da otra realización válida, B = [0; 1] y C = [1, 1]. |
| [16.57](cap16-aplicaciones-de-la-transformada-de-laplace.md#p16-57) | R1 = 100 Ω, R2 = 12.8 Ω, C2 = 20 µF. | R2 = 12.5 Ω, porque R2C2 = 1/4000 s con C2 = 20 µF. R1 y C2 coinciden. |
| [16.61](cap16-aplicaciones-de-la-transformada-de-laplace.md#p16-61) | Remite a la figura G.37, unos diagramas de Bode. | El 16.61 de esta edición pide la admitancia de entrada de una red, Y(s) = 0.25(s + 1)/(s + 3) S; la figura corresponde a un problema que esta edición no incluye. |
| [16.63](cap16-aplicaciones-de-la-transformada-de-laplace.md) | Remite a la figura G.38, una respuesta al escalón. | El capítulo 16 de esta edición termina en el problema 16.62: la figura corresponde a un problema que el libro no incluye. |
| [16.65](cap16-aplicaciones-de-la-transformada-de-laplace.md) | Remite a la figura G.39, impresa entre las respuestas del capítulo 17. | Como en 16.63: esta edición no tiene problema 16.65. |
| [16.67](cap16-aplicaciones-de-la-transformada-de-laplace.md#p16-60) | a = −100, b = 400, c = 2×10⁴. | Es la respuesta del problema 16.60 (la figura 16.80 conserva el rótulo «problema 16.67») y coincide con la de este sitio; esta edición no tiene problema 16.67. |
| [16.69](cap16-aplicaciones-de-la-transformada-de-laplace.md#p16-62) | «Demostrado». | Es el problema 16.62, el girador (la figura 16.81 conserva el rótulo «problema 16.69»); esta edición no tiene problema 16.69. |

### Capítulo 17

| Problema | Qué imprime el apéndice G | Lo que corresponde al enunciado |
|:--|:--|:--|
| [17.3](cap17-las-series-de-fourier.md#p17-3) | bn = (5/(nπ))[3 − 2 cos nπ − cos(nπ/2)]. | bn = (5/(nπ))[1 + cos(nπ/2) − 2 cos nπ]: la fórmula impresa da b1 = 25/π en lugar de 15/π = 4.775. a0 y an coinciden. |
| [17.9](cap17-las-series-de-fourier.md#p17-9) | a1 = 10 y a2 = 6.362. | a1 = 5 y a2 = 20/(3π) = 2.122, para la media onda de coseno de pico 10 y T = 8 s. a0, a3 y bn coinciden. |
| [17.11](cap17-las-series-de-fourier.md#p17-11) | cn = [1 + j(jnπ/2 − 1) sen(nπ/2) + nπ sen(nπ/2)]/(n²π²). | Con a = nπ/2, cn = [1 − cos a + a sen a + j(a cos a − sen a)]/(n²π²): lo impreso omite los términos con cos a, que sólo se anulan para n impar. Para n = 2 da 1/(4π²) en lugar de (2 − jπ)/(4π²) = 0.09433∠−57.52°. |
| [17.13](cap17-las-series-de-fourier.md#p17-13) | 30/π − (60/π) Σ cos 2kt/(4k² − 1). | La misma serie más el término −5 sen t (b1 = −5): h = 15∣sen t∣ − 5 sen t, y lo impreso es sólo la serie de 15∣sen t∣. |
| [17.15](cap17-las-series-de-fourier.md#p17-15) | En a), la fase −tan⁻¹((n² + 1)/(4π³)); en b), la amplitud √(16/(n² + 1) + 1/n⁶). | En a), −tan⁻¹((n² + 1)/(4n³)), con φ1 = −26.57°; en b), √(16/(n² + 1)² + 1/n⁶), la misma amplitud de a), con A1 = 2.236. |
| [17.19](cap17-las-series-de-fourier.md#p17-19) | Una expresión con coeficientes 10, 5, 2 y 1, que corresponde a otra forma de onda. | Para los triángulos de la figura 17.57 (base 2 s, T = 4 s, altura A sin rótulo), an = 4A(1 − cos(nπ/2)) cos(nπ/2)/(n²π²) y bn = 4A(1 − cos(nπ/2)) sen(nπ/2)/(n²π²). Lo impreso no da esos cocientes entre armónicas para ninguna altura: por ejemplo, el triángulo tiene b2 = 0. |
| [17.25](cap17-las-series-de-fourier.md#p17-25) | Sólo armónicas impares, con a1 = 0.0954 y b1 = 0.5816. | a1 = −0.1803 y b1 = 0.4775, y las armónicas pares no se anulan (a2 = −0.2518, b2 = 0.2387), integrando la figura 17.63. |
| [17.33](cap17-las-series-de-fourier.md#p17-33) | An = 8(4 − 2n²π²)/√((20 − 10n²π²)² − 64n²π²), que da 1.689 V para n = 1. | An = 8/√((10 − 5n²π²)² + 4n²π²), de H(s) = 2s/(5s² + 2s + 10): 0.2008 V para n = 1. |
| [17.35](cap17-las-series-de-fourier.md#p17-35) | vo cd = 3/8 V y A1 = 0.1637 V, con sólo armónicas impares. | vo cd = 2/3 V (valor medio 4/3 y H(0) = 1/2) y A1 = 0.1144 V; la armónica n = 2 no es nula (0.01561 V). |
| [17.37](cap17-las-series-de-fourier.md#p17-37) | Amplitudes 2(1 − cos nπ)/√(1 + n²π²). | El doble, 8/√(1 + n²π²) para n impar (2.427 V para n = 1): la onda de la figura 17.73a va de 3 a −1 A, con bn = 8/(nπ), y lo impreso usa una cuadrada de la mitad de amplitud. Las fases coinciden. |
| [17.39](cap17-las-series-de-fourier.md#p17-39) | cd 1/20 A; In = 1/(n√((804nπ)² + (2n²π² − 1200))). | cd 1/12 A (5 V sobre 20 Ω + 40 Ω). In lleva 802 en lugar de 804 y el segundo término al cuadrado, con lo que Io1 = 0.02288 A. Las fases coinciden. |
| [17.41](cap17-las-series-de-fourier.md#p17-41) | An = 20/(π(4n² − 1)√(16n² − 40n + 29)) y θn = 90° − tan⁻¹(2n − 2.5). | La raíz es √((5 − 4n²)² + 4n²) y la fase, la de 5 − 4n² + j2n; 16n² − 40n + 29 = (4n − 5)² + 4 coincide con ellas sólo en n = 1. Para n = 2, Vo2 = 0.03626 V. La cd 2/π coincide. |
| [17.43](cap17-las-series-de-fourier.md#p17-43) | c) P = 203.1 W. | P = 224.2 W: los dos términos de tensión están en 60π rad/s y se suman como fasores; lo impreso toma el de −45° como si fuera de 120π rad/s. Vrms e Irms coinciden. |
| [17.49](cap17-las-series-de-fourier.md#p17-49) | a) 1.5326, b) 1.7086, c) 3.061 %. | a) √(5/2) = 1.5811; b) 1.5328 con los órdenes 1 a 5, o 1.552 con las cinco primeras armónicas no nulas; c) −3.06 % o −1.835 %: la suma truncada queda siempre por debajo del valor exacto. |
| [17.57](cap17-las-series-de-fourier.md#p17-57) | c−n = 3/(n³ − 2) también para n negativo, que da c−1 = −1. | cn = c−n = 3/(∣n∣³ − 2), porque con bn = 0 los coeficientes son reales y pares: c−1 = −3. c0 y cn con n > 0 coinciden. |
| [17.59](cap17-las-series-de-fourier.md#p17-59) | −Σ 4j e^(−j(2n+1)πt)/((2n+1)π), es decir ck = +4j/(kπ) para k impar. | El signo opuesto, ck = −4j/(kπ) (c1 = 1.273∠−90°): la serie de f que da el enunciado tiene el signo cambiado respecto de la figura 17.83a, y lo impreso lo conserva. |
| [17.61](cap17-las-series-de-fourier.md#p17-61) | a) −3.83 sen t − 1.147 sen 2t − 0.423 sen 3t − 0.171 sen 4t. | +3.064 sen t + 1.147 sen 2t + 0.4226 sen 3t + 0.171 sen 4t: las fases de la figura 17.84 son negativas, así que bn = −An sen φn es positivo, y b1 = 4 sen 50° = 3.064. Los an y Frms = 6.828 coinciden. |
| [17.67](cap17-las-series-de-fourier.md#p17-67) | Tabla de PSpice con cd 0.495 y ψ9 = −90.32°. | cd = 2 (área 12 en T = 6 s) y ψ9 = +90°, como exige la propia fase normalizada impresa (180.3°). La tabla contiene además 6.668 Hz por 0.6668 Hz en n = 4 y 2.043×10⁻¹ por 2.043×10⁻² en la componente normalizada de n = 7. |
| [17.75](cap17-las-series-de-fourier.md#p17-75) | C = 24.59 mF. | C = 78.27 µF: la entrada tiene cd 0.1 V y fundamental 0.1967 V, y para que la cd sea 50 veces la fundamental de salida se requiere √(1 + (ωRC)²) = 98.36 con ω = 628.3 rad/s. |

### Capítulo 18

| Problema | Qué imprime el apéndice G | Lo que corresponde al enunciado |
|:--|:--|:--|
| [18.9](cap18-transformada-de-fourier.md#p18-9) | a) (2/ω) sen 2ω + (4/ω) sen ω. | a) (2/ω)(sen ω + sen 2ω): la figura 18.34a son dos pulsos de altura 1, de anchos 4 y 2; el 4/ω corresponde a un pulso central de altura 3. b) coincide. |
| [18.13](cap18-transformada-de-fourier.md#p18-13) | b) e^(jω)/(ω² − 1); d) 1/ω² − e^(−j4ω)/(jω) − e^(−j4ω)(j4ω + 1)/ω². | b) (π/2j)[δ(ω − π) − δ(ω + π)] − πe^(jω)/(π² − ω²): lo impreso corresponde a sen t, no a sen πt, y le faltan los impulsos. d) [1 − jω − (1 + j3ω)e^(−j4ω)]/ω²: lo impreso omite el término 1/(jω). a) y c) coinciden. |
| [18.15](cap18-transformada-de-fourier.md#p18-15) | b) 2e^(−jω)/(jω); c) 1/3 − jω/2. | b) 4πδ(ω): como está impresa, la integral es definida y vale 2 para todo t; aun leyendo 2u(t − 1), faltaría el impulso 2πδ(ω). c) 1/3 − jω/4, porque δ′(2t) = δ′(t)/4. |
| [18.25](cap18-transformada-de-fourier.md#p18-25) | a) (5/2) sgn(t) − 5e^(−2t)u(t); b) (−5e^(−t) + 6e^(−2t))u(t). | a) −5e^(2t)u(−t); b) 3e^(−2∣t∣). Lo impreso son las inversas de 10/(jω(2 + jω)) y de (jω − 4)/((1 + jω)(2 + jω)), no de las del enunciado; c), que no figura, es 10(e^t − e^(2t))u(−t). |
| [18.27](cap18-transformada-de-fourier.md#p18-27) | c) 2e^(−2t) sen(30t)u(t); d) (1/4)π. | c) 2e^(−20t) sen(30t)u(t), con polos −20 ± j30; d) 1/(4π). a) y b) coinciden. |
| [18.33](cap18-transformada-de-fourier.md#p18-33) | a) 2j sen t/(t² − π²). | 2j sen t/(π² − t²): el denominador tiene el signo invertido. b) coincide. |
| [18.49](cap18-transformada-de-fourier.md#p18-49) | 0.542 cos(t + 13.64°) V. | 0.5423 cos(t − 49.40°) V: la amplitud coincide, pero la fase impresa no se obtiene con ningún signo del acoplamiento. |
| [18.69](cap18-transformada-de-fourier.md#p18-69) | 35.24 %. | (2/π) arctan(1/2) = 29.52 %, con ∣F∣² = 400/(16 + ω²). |

### Capítulo 19

| Problema | Qué imprime el apéndice G | Lo que corresponde al enunciado |
|:--|:--|:--|
| [19.47](cap19-redes-de-dos-puertos.md#p19-47) | ABCD = [0.3235, 1.176; 0.02941, 0.4706]. | No existen: el resistor de 2 Ω (Vx) y la fuente 5Vx están entre los mismos nodos, así que Vx = 0 y la red no transmite (z12 = z21 = 0). Lo impreso es de otro circuito. |
| [19.51](cap19-redes-de-dos-puertos.md#p19-51) | t = [2, 2 + j5; j, −2 + j]. | El opuesto de cada parámetro: a = −2, b = −2 − j5 Ω, c = −j S, d = 2 − j. Con los dos puntos arriba, como en la figura 19.105, el término mutuo suma; lo impreso corresponde al mutuo restando. |
| [19.65](cap19-redes-de-dos-puertos.md#p19-65) | y = [1/3, −1/3; −1/3, 2/3] S. | y = [0.5, −0.5; −0.5, 0.8333] S: lo impreso suma los z de las dos redes como en una conexión en serie, pero esa conexión pone en corto el resistor de 1 Ω de la red de abajo y no cumple la condición de puerto. |
| [19.67](cap19-redes-de-dos-puertos.md#p19-67) | ABCD = [4, 63.29; 0.1576, 4.994]. | B = 63.33 Ω, C = 0.3 S y D = 5, sumando los y de las tres T iguales en paralelo; A = 4 coincide. Lo impreso no cumple AD − BC = 1. |
| [19.71](cap19-redes-de-dos-puertos.md#p19-71) | z = [2, −3.334; 3.334, 20.22] Ω. | z = [6, 10; 10, 44] Ω: con el puerto 2 abierto, z11 = 18 Ω ∥ 9 Ω = 6 Ω, y la red es recíproca (z12 = z21), mientras que lo impreso tiene z12 = −z21. |
| [19.77](cap19-redes-de-dos-puertos.md#p19-77) | h11 = 0.9488∠−161.6° Ω y h22 = 0.9488∠−161.6° S. | h11 = 0.9487∠18.43° Ω y h22 = 0.9487∠18.43° S (0.9 + j0.3 los dos): lo impreso tiene la fase desplazada 180°, con parte real negativa en una red pasiva. h12 y h21 coinciden. |
| [19.79](cap19-redes-de-dos-puertos.md#p19-79) | z11 = 4.669∠−136.7°, z12 = z21 = 2.53∠−108.4° y z22 = 1.789∠−153.4° Ω. | z11 = 4.669∠43.26°, z12 = z21 = 2.53∠71.57° y z22 = 1.789∠26.57° Ω: los cuatro ángulos impresos están desplazados 180° (son −z). |
| [19.81](cap19-redes-de-dos-puertos.md#p19-81) | y = [1.5, −0.5; 3.5, 1.5] S. | y = [1.5, 0.5; −3.5, −1.5] S: y12, y21 y y22 tienen el signo cambiado; la fuente 2Vx de la figura 19.85 lleva corriente del puerto 2 al nodo central. |
| [19.83](cap19-redes-de-dos-puertos.md#p19-83) | La misma matriz que en 19.47. | No existen, como en 19.47: Vx = 5Vx anula Vx y la red no transmite. |
| [19.85](cap19-redes-de-dos-puertos.md#p19-85) | ABCD = [1.581∠71.59°, −j; j, 5.661×10⁻⁴]. | ABCD = [1 + j, 0.5 + j0.5; 1 + j, 1] a ω = 1 rad/s; lo impreso da AD − BC = −1, imposible en una red recíproca. |
| [19.87](cap19-redes-de-dos-puertos.md#p19-87) | t = [−j1765, −j1765; j888.2, j888.2]. | t = [0.6 + j1.3, 2.2 + j2.1; −0.2 + j0.9, 0.6 + j1.3] a ω = 1 rad/s; lo impreso es singular (ad − bc = 0), y una red recíproca tiene ad − bc = 1. |
| [19.89](cap19-redes-de-dos-puertos.md#p19-89) | Av = −1613 y 64.15 dB. | Av = −1442.3 y 63.18 dB, de Av = −hfe·RL/(hie + Δh·RL) con Δh = 0.02352. |
| [19.91](cap19-redes-de-dos-puertos.md#p19-91) | a) −25.64 para el transistor y −9.615 para el circuito; b) 74.07; d) 51.28 kΩ. | a) −156.25 y −57.75; b) 76.34 en módulo (−76.34 con la flecha de Io de la figura 19.130); d) 61.54 kΩ. Lo impreso corresponde a otros datos; c), Zent = 1.2 kΩ, coincide. |
| [19.93](cap19-redes-de-dos-puertos.md#p19-93) | Ai = 144.5, Zent = 31.17 Ω y Zsal = −6.148 MΩ. | Ai = 144.2, Zent = 30.90 kΩ (lo impreso, además, en Ω y no en kΩ) y Zsal = −6.036 MΩ: lo impreso omite el resistor de emisor en Ai. Av = −17.74 coincide. |

## Respuestas impresas que siguen otra lectura del enunciado

### Capítulo 4

| Problema | Respuesta impresa y su lectura | Respuesta de este sitio |
|:--|:--|:--|
| [4.87](cap04-teoremas-de-circuitos.md#p4-87) | Is = 10 mA y Rs = 8 kΩ, con el resistor de 2 kΩ en paralelo, como dice el enunciado. Esos valores dan lecturas de 9.9751 mA y 9.8765 mA; el enunciado imprime la segunda truncada (9.876 mA), y con ella Rs resulta negativa (véase [Erratas probables de los enunciados](erratas-de-enunciados.md#capitulos-1-a-7)). | El resistor en serie con el amperímetro, que da Is = 9.976 mA y Rs = 199.5 kΩ. |

### Capítulo 5

| Problema | Respuesta impresa y su lectura | Respuesta de este sitio |
|:--|:--|:--|
| [5.7](cap05-amplificadores-operacionales.md#p5-7) | vd = −100 nV, con la definición del capítulo vd = v2 − v1. | +100 nV con la polaridad de la figura; la respuesta da también el valor con vd = v2 − v1. |
| [5.49](cap05-amplificadores-operacionales.md#p5-49) | R1 = R3 = 10 kΩ y R2 = R4 = 20 kΩ: la resistencia de entrada es R1. | R1 + R2 = 10 kΩ, la que ve cada fuente en modo común; la respuesta da también el diseño con R1 = 10 kΩ. |
| [5.79](cap05-amplificadores-operacionales.md#p5-79) | −14.61 V, la salida saturada de una simulación con alimentación de ±15 V. | −5 V, el punto de equilibrio del modelo ideal, que es inestable porque la realimentación es positiva; la nota explica la saturación. |
| [5.81](cap05-amplificadores-operacionales.md#p5-81) | 343.4 mV y 24.51 µA, con el macromodelo del LM324 de PSpice. | 350.0 mV y 25.00 µA, con un modelo lineal del LM324 (A = 10⁵), porque ngspice no incluye el macromodelo. |

### Capítulo 6

| Problema | Respuesta impresa y su lectura | Respuesta de este sitio |
|:--|:--|:--|
| [6.67](cap06-capacitores-e-inductores.md#p6-67) | 100 cos 50t mV, sin término constante: el capacitor parte de vo(0) = 100 mV. | El enunciado no da vo(0); con vo(0) = 0, −100(1 − cos 50t) mV. La respuesta da las dos. |

### Capítulo 11

| Problema | Respuesta impresa y su lectura | Respuesta de este sitio |
|:--|:--|:--|
| [11.51](cap11-analisis-de-potencia-de-ca.md#p11-51) | P = 15.56 W, Q = 1.466 VAR y ∣S∣ = 15.63 VA, con el fasor de la fuente, 16∠45° V, de pico. | Eficaz, como en el libro desde la sección 11.4: 31.12 W, 2.936 VAR y 31.26 VA; la respuesta da también la lectura de pico (15.56 W, 1.468 VAR y 15.63 VA). |
| [11.53](cap11-analisis-de-potencia-de-ca.md#p11-53) | I = 93.97∠29.8° A, con la tensión 120∠30° V de pico. | 47.00∠29.80° A, con la tensión eficaz; la respuesta da también 94.00∠29.80° A, de pico. El fp es el mismo. |
| [11.57](cap11-analisis-de-potencia-de-ca.md#p11-57) | 25.23 − j16.82 VA, con la fuente de 24∠0° V de pico. | 50.45 − j33.64 VA, con la fuente eficaz; la respuesta da también la lectura de pico. |
| [11.59](cap11-analisis-de-potencia-de-ca.md#p11-59) | 169.65 VAR y −707.3 VAR, con las fuentes 240∠0° V y 4∠0° A de pico. | 339.2 VAR y −1413 VAR, con fasores eficaces; la respuesta da también la lectura de pico, 169.6 VAR y −706.6 VAR. |
| [11.61](cap11-analisis-de-potencia-de-ca.md#p11-61) | Io = 132.4∠92.4° A, con la tensión 100∠90° V de pico. | 66.20∠92.40° A, con la tensión eficaz; la respuesta da también 132.4∠92.40° A, de pico. La potencia total, 6.62∠−2.4° kVA, es la misma en las dos lecturas. |
| [11.63](cap11-analisis-de-potencia-de-ca.md#p11-63) | Io = 443.3∠−28.13° A, con la tensión 220∠0° V de pico. | 221.6∠−28.13° A, con la tensión eficaz; la respuesta da también 443.3∠−28.13° A, de pico. |

### Capítulo 12

| Problema | Respuesta impresa y su lectura | Respuesta de este sitio |
|:--|:--|:--|
| [12.53](cap12-circuitos-trifasicos.md#p12-53) | 2.69∠4.71° A, 3.454∠−116.33° A, 3.096∠111.78° A y 2.205 kW, con la rama de la fase a, rotulada 100 Ω, como resistor. | Esa rama está dibujada como bobina: con j100 Ω, 3.417∠−66.36° A, 1.417∠−123.55° A, 4.351∠97.76° A y 1635 W; la respuesta da también la lectura como resistor. |

### Capítulo 13

| Problema | Respuesta impresa y su lectura | Respuesta de este sitio |
|:--|:--|:--|
| [13.21](cap13-circuitos-magneticamente-acoplados.md#p13-21) | 4.89 W, con la fuente 36∠30° V de pico. | 9.781 W, con el fasor eficaz, como en el libro desde la sección 11.4; la respuesta da también 4.891 W, de pico. Las corrientes no cambian. |
| [13.77](cap13-circuitos-magneticamente-acoplados.md#p13-77) | n = 1/110 y 7.576 mA, con los 13.2 kV que rotula la figura aplicados al primario. | n = 120/7621 = 0.01575 y 13.12 mA: el texto da 13.2 kV de línea, y el primario, entre un conductor y tierra, recibe 13.2 kV/√3. La respuesta da también la lectura de la figura. |
| [13.87](cap13-circuitos-magneticamente-acoplados.md#p13-87) | 0.5, la relación N1/N2. | n = N2/N1 = 2, la definición del capítulo, con la antena en el primario; la respuesta da también la relación inversa, 0.5. |

### Capítulo 17

| Problema | Respuesta impresa y su lectura | Respuesta de este sitio |
|:--|:--|:--|
| [17.1](cap17-las-series-de-fourier.md#p17-1) | En f), «no periódico»: una constante no tiene período fundamental. | Periódica con cualquier T, porque cumple f(t + T) = f(t) para todo T; la respuesta da también la otra lectura. |
