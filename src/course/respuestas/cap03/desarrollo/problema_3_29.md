*Planteo.*
Los valores de los resistores son conductancias, en siemens; la referencia es la línea inferior y las incógnitas son $V_1$ a $V_4$.
De $V_1$ bajan 2 S y la fuente de 5 A, que extrae corriente del nodo; de $V_2$ bajan 2 S, y la fuente de 6 A inyecta corriente en $V_3$.
La conductancia de 1 S une $V_1$ con $V_2$ y la de 4 S, $V_2$ con $V_3$; las dos de 1 S de los lados inclinados unen $V_1$ y $V_3$ con $V_4$.
En $V_4$ están además la fuente de 2 A, que inyecta corriente desde tierra, y la conductancia de 3 S a tierra.

*Ecuaciones.*
Sólo hay fuentes de corriente independientes, así que la matriz de conductancias se arma por inspección:

$$
\begin{bmatrix}
4 & -1 & 0 & -1 \\
-1 & 7 & -4 & 0 \\
0 & -4 & 5 & -1 \\
-1 & 0 & -1 & 5
\end{bmatrix}
\begin{bmatrix} V_1 \\ V_2 \\ V_3 \\ V_4 \end{bmatrix}
=
\begin{bmatrix} -5 \\ 0 \\ 6 \\ 2 \end{bmatrix}
$$

En la diagonal, $2 + 1 + 1 = 4$, $2 + 1 + 4 = 7$, $4 + 1 = 5$ y $3 + 1 + 1 = 5$; en el vector, las corrientes que las fuentes inyectan en cada nodo.

*Solución.*
Por eliminación (en la caja de código, con `numpy.linalg.solve`), con denominador común 301:

$$
V_1 = -\frac{232}{301} = -0.7708\,\text{V},
\qquad
V_2 = \frac{364}{301} = 1.209\,\text{V},
\qquad
V_3 = \frac{695}{301} = 2.309\,\text{V},
\qquad
V_4 = \frac{213}{301} = 0.7076\,\text{V}
$$

*Verificación.*
LCK en $V_2$ con las corrientes que salen: $2 \cdot 1.20930 + (1.20930 + 0.77076) + 4(1.20930 - 2.30897) = 2.41860 + 1.98006 - 4.39867 = 0$.
Balance de potencia: la fuente de 5 A lleva su corriente de $V_1$ a tierra y entrega $-5V_1 = 3.8538\,\text{W}$; la de 6 A entrega $6V_3 = 13.854\,\text{W}$ y la de 2 A, $2V_4 = 1.4153\,\text{W}$: en total, 19.123 W.
Las siete conductancias absorben, con $p = Gv^2$ sobre cada una, 19.123 W.
