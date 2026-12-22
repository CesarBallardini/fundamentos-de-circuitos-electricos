*Planteo.*
La fuente de 90 V (con el $+$ arriba) alimenta, a través del resistor de 30 Ω, el nodo $b$, del que baja el resistor de 60 Ω.
El resistor de 10 Ω une $b$ con el nodo $c$, y $v_x$ es su tensión, con el $+$ en $b$.
En $c$ entra la fuente de 6 A desde abajo, baja un resistor de 30 Ω y sale el de 20 Ω hacia la fuente de 40 V, con el $+$ arriba.
Por superposición se suman los aportes de las tres fuentes a $v_x = v_b - v_c$.

*Ecuaciones.*
Fuente de 90 V sola: a la derecha de $b$ quedan $10 + 30 \parallel 20 = 22\,\Omega$, en paralelo con el de 60 Ω: $1320/82 = 16.0976\,\Omega$:

$$
v_b' = 90 \cdot \frac{16.0976}{30 + 16.0976},
\qquad
v_x' = v_b' \cdot \frac{10}{22}
$$

Fuente de 6 A sola: $c$ ve a tierra $30 \parallel 20 = 12\,\Omega$ y la rama de $10 + 30 \parallel 60 = 30\,\Omega$, en total $60/7\,\Omega$:

$$
v_c'' = 6 \cdot \frac{60}{7},
\qquad
v_b'' = v_c'' \cdot \frac{20}{30}
$$

Fuente de 40 V sola: $c$ ve a tierra $30 \parallel 30 = 15\,\Omega$, en divisor con el resistor de 20 Ω:

$$
v_c''' = 40 \cdot \frac{15}{20 + 15},
\qquad
v_b''' = v_c''' \cdot \frac{20}{30}
$$

*Solución.*
$v_b' = 220/7 = 31.4286\,\text{V}$ y $v_x' = 100/7 = 14.2857\,\text{V}$.
$v_c'' = 360/7 = 51.4286\,\text{V}$, $v_b'' = 240/7 = 34.2857\,\text{V}$ y $v_x'' = -120/7 = -17.1429\,\text{V}$.
$v_c''' = 120/7 = 17.1429\,\text{V}$, $v_b''' = 80/7 = 11.4286\,\text{V}$ y $v_x''' = -40/7 = -5.7143\,\text{V}$.
La suma es

$$
v_x = \frac{100 - 120 - 40}{7} = -\frac{60}{7} = -8.5714\,\text{V}
$$

*Verificación.*
Por análisis nodal con las tres fuentes, LCK en $b$ y en $c$:

$$
\begin{bmatrix} 1/30 + 1/60 + 1/10 & -1/10 \\ -1/10 & 1/10 + 1/30 + 1/20 \end{bmatrix}
\begin{bmatrix} v_b \\ v_c \end{bmatrix}
=
\begin{bmatrix} 90/30 \\ 6 + 40/20 \end{bmatrix}
$$

La solución es $v_b = 77.1429\,\text{V}$ y $v_c = 85.7143\,\text{V}$, y $v_x = 77.1429 - 85.7143 = -8.5714\,\text{V}$.
