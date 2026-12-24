*Planteo.*
En la figura 10.137, el amplificador es un no inversor de ganancia $1 + R_2/R_1$ ($R_1$ de la entrada inversora a la referencia, $R_2$ hasta la salida), con la entrada no inversora en el nodo $\mathbf{V}_2$.
La red de realimentación: de $\mathbf{V}_o$ sale un inductor $L$ hasta el nodo $M$, del que baja un resistor $R$; de $M$ sale otro resistor $R$ hasta $\mathbf{V}_2$, del que baja otro inductor $L$.
Se pide a) demostrar la expresión de $\mathbf{V}_2/\mathbf{V}_o$, b) la frecuencia de oscilación $f_o$ y c) la relación entre $R_1$ y $R_2$ para que haya oscilación.

*Ecuaciones.*
Con $x = j\omega L$ y la entrada no inversora sin corriente, el nodo $M$ ve hacia la referencia $R$ en paralelo con la rama $R + x$:

$$
\mathbf{Z}_M = R \parallel (R + x) = \frac{R(R + x)}{2R + x},
\qquad
\frac{\mathbf{V}_M}{\mathbf{V}_o} = \frac{\mathbf{Z}_M}{x + \mathbf{Z}_M},
\qquad
\frac{\mathbf{V}_2}{\mathbf{V}_M} = \frac{x}{R + x}
$$

*Solución.*
a) $\mathbf{V}_M/\mathbf{V}_o = R(R + x)/[x(2R + x) + R(R + x)] = R(R + x)/(R^2 + 3Rx + x^2)$, y al multiplicar por el segundo divisor

$$
\frac{\mathbf{V}_2}{\mathbf{V}_o} = \frac{Rx}{R^2 + 3Rx + x^2} = \frac{1}{3 + R/x + x/R}
$$

Con $R/x = -jR/(\omega L)$ y $x/R = j\omega L/R$:

$$
\frac{\mathbf{V}_2}{\mathbf{V}_o} = \frac{1}{3 + j(\omega L/R - R/\omega L)}
$$

b) La transferencia es real cuando $\omega L/R = R/\omega L$, es decir, $\omega_o = R/L$:

$$
f_o = \frac{R}{2\pi L}
$$

c) En $f_o$, $\mathbf{V}_2/\mathbf{V}_o = 1/3$, así que el amplificador debe tener ganancia 3: $1 + R_2/R_1 = 3$, es decir, $R_2 = 2R_1$.
Ese valor mantiene la oscilación; un $R_2$ algo mayor la hace arrancar.

*Verificación.*
Casos límite: con $\omega \to 0$ los inductores son cortocircuitos y $\mathbf{V}_2 \to 0$; con $\omega \to \infty$ son circuitos abiertos y tampoco llega señal; la expresión tiende a 0 en los dos extremos.
Con valores de prueba (datos supuestos) $R = 1\,\text{k}\Omega$ y $L = 1\,\text{mH}$, el análisis nodal en $M$ y en $\mathbf{V}_2$ con $\mathbf{V}_o = 1\,\text{V}$ da $\mathbf{V}_2 = 0.333333\,\text{V}$ en $\omega = 10^6\,\text{rad/s}$ ($f_o = 159.155\,\text{kHz}$) y $0.266667 - j0.133333\,\text{V}$ en $2 \times 10^6\,\text{rad/s}$, lo mismo que la fórmula.
