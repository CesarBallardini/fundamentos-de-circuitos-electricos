*Planteo.*
Es el circuito del problema 3.5, resuelto ahora por lazos.
La ventana izquierda tiene la rama de la fuente de 30 V (terminal $+$ arriba) con el resistor de 2 kΩ, y la rama central, de la fuente de 20 V (terminal $+$ arriba) con el resistor de 5 kΩ; la ventana derecha, la rama central y el resistor de 4 kΩ, sobre el que se mide $v_o$ ($+$ arriba).
Las corrientes de lazo $i_1$ (izquierda) e $i_2$ (derecha) giran en sentido horario: $i_1$ sube por la rama izquierda y baja por la central, e $i_2$ sube por la central y baja por el resistor de 4 kΩ.

*Ecuaciones.*
LTK en cada lazo, con las caídas en el sentido del lazo, en kΩ y mA:

$$
\begin{aligned}
\text{lazo 1:}\quad & 2 i_1 - 30 + 20 + 5 (i_1 - i_2) = 0 \\
\text{lazo 2:}\quad & 5 (i_2 - i_1) - 20 + 4 i_2 = 0
\end{aligned}
$$

es decir

$$
\begin{bmatrix} 7 & -5 \\ -5 & 9 \end{bmatrix}
\begin{bmatrix} i_1 \\ i_2 \end{bmatrix}
=
\begin{bmatrix} 10 \\ 20 \end{bmatrix}
$$

*Solución.*
El determinante es $7 \cdot 9 - 5^2 = 38$, y por Cramer

$$
i_1 = \frac{10 \cdot 9 + 5 \cdot 20}{38} = \frac{190}{38} = 5\,\text{mA},
\qquad
i_2 = \frac{7 \cdot 20 + 5 \cdot 10}{38} = \frac{190}{38} = 5\,\text{mA}
$$

$i_2$ baja por el resistor de 4 kΩ, así que

$$
v_o = 4\,\text{k}\Omega \cdot 5\,\text{mA} = 20\,\text{V}
$$

*Verificación.*
El problema 3.5 obtiene el mismo $v_o = 20\,\text{V}$ por análisis nodal.
La rama central lleva $i_1 - i_2 = 0$, como allí, donde el nodo superior queda a la tensión de la fuente de 20 V.
Balance de potencia: la fuente de 30 V entrega $30 \cdot 5 = 150\,\text{mW}$ y la de 20 V, sin corriente, nada; los resistores de 2 kΩ y 4 kΩ absorben $2 \cdot 5^2 + 4 \cdot 5^2 = 50 + 100 = 150\,\text{mW}$.
