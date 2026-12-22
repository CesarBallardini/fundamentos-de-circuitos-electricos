*Planteo.*
La fuente de 12 V (con el $+$ arriba) alimenta, a través del resistor de 6 Ω, el nodo $B$, del que baja el resistor de 3 Ω; la fuente de 19 V (con el $+$ arriba) alimenta, a través del de 4 Ω, el nodo $C$, del que baja el de 12 Ω.
Entre $B$ y $C$ están el resistor de 5 Ω, con $v_o$ y el $+$ en $B$, y por arriba la fuente de 2 A, que lleva su corriente de $C$ a $B$.
Por superposición se suman los aportes de las tres fuentes; $v_o = v_B - v_C$.

*Ecuaciones.*
Fuente de 12 V sola: a la derecha de $B$ quedan $5 + 12 \parallel 4 = 5 + 3 = 8\,\Omega$, en paralelo con el de 3 Ω: $24/11\,\Omega$, y dos divisores de tensión dan

$$
v_B' = 12 \cdot \frac{24/11}{6 + 24/11} = 3.2\,\text{V},
\qquad
v_C' = 3.2 \cdot \frac{3}{8} = 1.2\,\text{V}
$$

Fuente de 19 V sola: a la izquierda de $C$ quedan $5 + 6 \parallel 3 = 7\,\Omega$, en paralelo con el de 12 Ω: $84/19\,\Omega$:

$$
v_C'' = 19 \cdot \frac{84/19}{4 + 84/19} = 9.975\,\text{V},
\qquad
v_B'' = 9.975 \cdot \frac{2}{7} = 2.85\,\text{V}
$$

Fuente de 2 A sola: LCK en $B$ (entran 2 A) y en $C$ (salen 2 A), con las fuentes de tensión en cortocircuito:

$$
\begin{bmatrix} 1/6 + 1/3 + 1/5 & -1/5 \\ -1/5 & 1/12 + 1/4 + 1/5 \end{bmatrix}
\begin{bmatrix} v_B''' \\ v_C''' \end{bmatrix}
=
\begin{bmatrix} 2 \\ -2 \end{bmatrix}
$$

*Solución.*
Los aportes son $v_o' = 3.2 - 1.2 = 2\,\text{V}$ y $v_o'' = 2.85 - 9.975 = -7.125\,\text{V}$.
El sistema de la fuente de 2 A, con diagonal 0.7 y 0.5333 S, da $v_B''' = 2\,\text{V}$ y $v_C''' = -3\,\text{V}$, así que $v_o''' = 5\,\text{V}$.
La suma es

$$
v_o = 2 - 7.125 + 5 = -0.125\,\text{V}
$$

*Verificación.*
Por análisis nodal con las tres fuentes, la matriz es la misma y el lado derecho suma las inyecciones de las fuentes de tensión a través de sus resistores, $2 + 12/6 = 4\,\text{A}$ en $B$ y $-2 + 19/4 = 2.75\,\text{A}$ en $C$.
La solución es $v_B = 8.05\,\text{V}$ y $v_C = 8.175\,\text{V}$, y $v_o = 8.05 - 8.175 = -0.125\,\text{V}$, como la suma de los aportes.
