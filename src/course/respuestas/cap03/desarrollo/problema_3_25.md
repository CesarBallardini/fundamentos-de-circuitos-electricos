*Planteo.*
La referencia es la línea inferior y las incógnitas son $v_1$ a $v_4$.
La fuente de 4 A inyecta corriente en $v_1$; el resistor de 1 Ω une $v_1$ con $v_2$ y el de 20 Ω, $v_1$ con $v_4$ por arriba.
De $v_2$ bajan 8 Ω, de $v_3$ bajan 20 Ω y de $v_4$ bajan 30 Ω; los resistores de 10 Ω unen $v_2$ con $v_3$ y $v_4$ con $v_3$.
El circuito sólo tiene resistores y una fuente de corriente, así que la matriz de conductancias se arma por inspección.

*Ecuaciones.*
En la diagonal va la suma de las conductancias de cada nodo y fuera de ella, con signo $-$, la conductancia que une cada par:

$$
\begin{bmatrix}
1 + \frac{1}{20} & -1 & 0 & -\frac{1}{20} \\
-1 & 1 + \frac{1}{8} + \frac{1}{10} & -\frac{1}{10} & 0 \\
0 & -\frac{1}{10} & \frac{1}{10} + \frac{1}{10} + \frac{1}{20} & -\frac{1}{10} \\
-\frac{1}{20} & 0 & -\frac{1}{10} & \frac{1}{20} + \frac{1}{10} + \frac{1}{30}
\end{bmatrix}
\begin{bmatrix} v_1 \\ v_2 \\ v_3 \\ v_4 \end{bmatrix}
=
\begin{bmatrix} 4 \\ 0 \\ 0 \\ 0 \end{bmatrix}
$$

Multiplicada por 120, la matriz queda con coeficientes enteros:

$$
\begin{bmatrix}
126 & -120 & 0 & -6 \\
-120 & 147 & -12 & 0 \\
0 & -12 & 30 & -12 \\
-6 & 0 & -12 & 22
\end{bmatrix}
\begin{bmatrix} v_1 \\ v_2 \\ v_3 \\ v_4 \end{bmatrix}
=
\begin{bmatrix} 480 \\ 0 \\ 0 \\ 0 \end{bmatrix}
$$

*Solución.*
Por eliminación (en la caja de código, con `numpy.linalg.solve`), con denominador común 791:

$$
v_1 = \frac{20190}{791} = 25.52\,\text{V},
\qquad
v_2 = \frac{17440}{791} = 22.05\,\text{V},
\qquad
v_3 = \frac{11740}{791} = 14.84\,\text{V},
\qquad
v_4 = \frac{11910}{791} = 15.06\,\text{V}
$$

*Verificación.*
LCK en $v_3$ con las corrientes que salen: $(14.842 - 22.048)/10 + (14.842 - 15.057)/10 + 14.842/20 = -0.72061 - 0.02149 + 0.74210 = 0$.
Balance de potencia: la fuente de 4 A entrega $4 \cdot 25.525 = 102.10\,\text{W}$, y los siete resistores absorben, con $p = v^2/R$ sobre cada uno, $102.10\,\text{W}$.
