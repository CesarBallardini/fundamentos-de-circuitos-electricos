*Planteo.*
El circuito tiene cuatro ventanas, con lazos horarios: abajo, de izquierda a derecha, $i_1$ (fuente de 12 V con el terminal $+$ arriba, resistor de 4 kΩ y rama de 1 kΩ con la fuente de 8 V, terminal $+$ arriba), $i_2$ (rama de 1 kΩ y 8 V, resistor de 2 kΩ y resistor de 10 kΩ) e $i_3$ (resistor de 10 kΩ, resistor de 5 kΩ y fuente de 6 V con el terminal $-$ arriba); arriba, $i_4$, entre el resistor de 3 kΩ y la fila de los de 4 kΩ, 2 kΩ y 5 kΩ.
Por el resistor de 10 kΩ $i_2$ baja e $i_3$ sube, así que la corriente pedida, hacia abajo, es $i_2 - i_3$.

*Ecuaciones.*
LTK en cada lazo, en kΩ y mA, con las caídas en el sentido del lazo; $i_3$ baja por la fuente de 6 V de $-$ a $+$:

$$
\begin{aligned}
\text{lazo 1:}\quad & -12 + 4 (i_1 - i_4) + 1 \cdot (i_1 - i_2) + 8 = 0 \\
\text{lazo 2:}\quad & -8 + 1 \cdot (i_2 - i_1) + 2 (i_2 - i_4) + 10 (i_2 - i_3) = 0 \\
\text{lazo 3:}\quad & 10 (i_3 - i_2) + 5 (i_3 - i_4) - 6 = 0 \\
\text{lazo 4:}\quad & 3 i_4 + 5 (i_4 - i_3) + 2 (i_4 - i_2) + 4 (i_4 - i_1) = 0
\end{aligned}
$$

es decir

$$
\begin{bmatrix} 5 & -1 & 0 & -4 \\ -1 & 13 & -10 & -2 \\ 0 & -10 & 15 & -5 \\ -4 & -2 & -5 & 14 \end{bmatrix}
\begin{bmatrix} i_1 \\ i_2 \\ i_3 \\ i_4 \end{bmatrix}
=
\begin{bmatrix} 4 \\ 8 \\ 6 \\ 0 \end{bmatrix}
$$

*Solución.*
La suma de las cuatro ecuaciones es la LTK por el contorno exterior, donde sólo quedan las dos fuentes y el resistor de 3 kΩ: $3 i_4 = 18$, es decir $i_4 = 6\,\text{mA}$.
Con ese valor, los lazos 1 y 3 dan $i_1 = (28 + i_2)/5$ e $i_3 = (36 + 10 i_2)/15$, y el lazo 2, multiplicado por 15:

$$
-3(28 + i_2) + 195 i_2 - 10(36 + 10 i_2) = 300
\quad\Rightarrow\quad
92 i_2 = 744
$$

$$
i_2 = \frac{186}{23} = 8.0870\,\text{mA},
\qquad
i_3 = \frac{896}{115} = 7.7913\,\text{mA},
\qquad
i_1 = \frac{166}{23} = 7.2174\,\text{mA}
$$

$$
i_{10\,\text{k}\Omega} = i_2 - i_3 = \frac{930 - 896}{115} = \frac{34}{115} = 0.2957\,\text{mA}
$$

*Verificación.*
Por análisis nodal, con la línea inferior como referencia: la fuente de 12 V fija en 12 V el nodo izquierdo y la de 6 V fija en $-6\,\text{V}$ el derecho; el resistor de 3 kΩ, entre esos dos nodos, no influye en el resto.
Quedan $v_a$, entre los resistores de 4 kΩ, 2 kΩ y 1 kΩ, y $v_b$, entre los de 2 kΩ, 5 kΩ y 10 kΩ; la rama de 1 kΩ lleva hacia abajo $(v_a - 8)/1$:

$$
\begin{aligned}
& \frac{v_a - 12}{4} + (v_a - 8) + \frac{v_a - v_b}{2} = 0
&&\Rightarrow\quad 1.75\,v_a - 0.5\,v_b = 11 \\
& \frac{v_b - v_a}{2} + \frac{v_b}{10} + \frac{v_b + 6}{5} = 0
&&\Rightarrow\quad -0.5\,v_a + 0.8\,v_b = -1.2
\end{aligned}
$$

El determinante es $1.75 \cdot 0.8 - 0.25 = 1.15$, y $v_b = (1.75 \cdot (-1.2) + 0.5 \cdot 11)/1.15 = 3.4/1.15 = 2.9565\,\text{V}$.
Por el resistor de 10 kΩ bajan $2.9565/10 = 0.2957\,\text{mA}$; además, por el de 3 kΩ circulan $(12 + 6)/3 = 6\,\text{mA} = i_4$.
