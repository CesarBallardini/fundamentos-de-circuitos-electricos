*Planteo.*
La fuente de 12 V (con el $+$ arriba) entrega $i_o$ por el resistor de 4 Ω hacia el nodo $b$, del que baja el resistor de 10 Ω.
De $b$ sale el resistor de 3 Ω hacia el nodo $c$, y por arriba la fuente de 4 A lleva su corriente de $c$ a $b$.
De $c$ sale el resistor de 2 Ω hacia el nodo $d$, del que bajan el resistor de 5 Ω y, en paralelo, la fuente de 2 A, que inyecta su corriente en $d$.
Por superposición se suman los aportes de las tres fuentes a $i_o = (12 - v_b)/4$.

*Ecuaciones.*
Fuente de 12 V sola: $b$ ve a tierra $10 \parallel (3 + 2 + 5) = 5\,\Omega$:

$$
i_o' = \frac{12}{4 + 5}
$$

Fuente de 4 A sola: la corriente entra a $b$ y sale de $c$; vuelve por el resistor de 3 Ω o por el camino exterior, $b$ a tierra por $4 \parallel 10 = 20/7\,\Omega$ y tierra a $c$ por $2 + 5 = 7\,\Omega$:

$$
i_{ext} = 4 \cdot \frac{3}{3 + 20/7 + 7},
\qquad
i_o'' = -\frac{(20/7)\, i_{ext}}{4}
$$

Fuente de 2 A sola: entra a $d$, que ve a tierra el resistor de 5 Ω y la rama de $2 + 3 + 20/7 = 55/7\,\Omega$:

$$
i_{rama} = 2 \cdot \frac{5}{5 + 55/7},
\qquad
i_o''' = -\frac{(20/7)\, i_{rama}}{4}
$$

*Solución.*
$i_o' = 4/3 = 1.3333\,\text{A}$.
$i_{ext} = 0.93333\,\text{A}$, $v_b = 2.6667\,\text{V}$ e $i_o'' = -2/3 = -0.66667\,\text{A}$.
$i_{rama} = 7/9 = 0.77778\,\text{A}$, $v_b = 20/9 = 2.2222\,\text{V}$ e $i_o''' = -5/9 = -0.55556\,\text{A}$.
La suma es

$$
i_o = \frac{12 - 6 - 5}{9} = \frac{1}{9} = 0.1111\,\text{A}
$$

*Verificación.*
Por análisis nodal con las tres fuentes, LCK en $b$, $c$ y $d$:

$$
\begin{bmatrix} 0.68333 & -1/3 & 0 \\ -1/3 & 0.83333 & -0.5 \\ 0 & -0.5 & 0.7 \end{bmatrix}
\begin{bmatrix} v_b \\ v_c \\ v_d \end{bmatrix}
=
\begin{bmatrix} 12/4 + 4 \\ -4 \\ 2 \end{bmatrix}
$$

La solución es $v_b = 11.5556\,\text{V}$, $v_c = 2.6889\,\text{V}$ y $v_d = 4.7778\,\text{V}$, así que $i_o = (12 - 11.5556)/4 = 0.1111\,\text{A}$.
