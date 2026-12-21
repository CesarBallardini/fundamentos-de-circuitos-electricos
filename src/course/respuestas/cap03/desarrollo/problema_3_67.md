*Planteo.*
Los nodos son $v_1$ (izquierda), $v_2$ (centro) y $v_3$ (derecha), con la línea inferior como referencia.
A $v_1$ llegan la fuente dependiente $3V_o$ desde tierra y el resistor de 10 Ω a tierra; a $v_2$, el resistor de 5 Ω a tierra; a $v_3$ entra la fuente de 4 A desde tierra.
El resistor de 4 Ω une $v_1$ con $v_2$, el de 2 Ω une $v_2$ con $v_3$ (sobre él se mide $V_o = v_2 - v_3$) y la fuente de 2 A lleva corriente de $v_1$ a $v_3$ por arriba.
Por inspección, la matriz de conductancias tiene en la diagonal la suma de las conductancias de cada nodo y fuera de ella menos la conductancia común; el segundo miembro es la corriente de las fuentes que entra a cada nodo.
La fuente dependiente se escribe primero como una fuente más y después se reemplaza $V_o$.

*Ecuaciones.*

$$
\begin{bmatrix}
0.35 & -0.25 & 0 \\
-0.25 & 0.95 & -0.5 \\
0 & -0.5 & 0.5
\end{bmatrix}
\begin{bmatrix} v_1 \\ v_2 \\ v_3 \end{bmatrix}
=
\begin{bmatrix} 3V_o - 2 \\ 0 \\ 6 \end{bmatrix},
\qquad
V_o = v_2 - v_3
$$

con $0.35 = 1/10 + 1/4$ y $0.95 = 1/4 + 1/5 + 1/2$ (en S); al nodo $v_3$ entran $2 + 4 = 6\,\text{A}$.

*Solución.*
La tercera ecuación da $0.5 (v_3 - v_2) = 6$, es decir $v_3 - v_2 = 12\,\text{V}$:

$$
V_o = -12\,\text{V}
$$

Para completar, con $v_3 = v_2 + 12$ y $3V_o = -36\,\text{A}$ las otras dos ecuaciones quedan $0.35 v_1 - 0.25 v_2 = -38$ y $-0.25 v_1 + 0.45 v_2 = 6$; su determinante es $0.095$ y

$$
v_1 = \frac{-38 \cdot 0.45 + 0.25 \cdot 6}{0.095} = -164.21\,\text{V},
\quad
v_2 = \frac{0.35 \cdot 6 - 0.25 \cdot 38}{0.095} = -77.895\,\text{V},
\quad
v_3 = -65.895\,\text{V}
$$

*Verificación.*
Sin matrices: el nodo $v_3$ sólo tiene el resistor de 2 Ω, así que los 6 A de las dos fuentes que llegan a él vuelven por ese resistor hacia $v_2$, y $V_o = v_2 - v_3 = -2 \cdot 6 = -12\,\text{V}$.
Balance de potencia: la fuente dependiente lleva $-36\,\text{A}$ de tierra a $v_1$ y entrega $(-36)(-164.21) = 5911.58\,\text{W}$; la de 2 A entrega $2 (v_3 - v_1) = 196.63\,\text{W}$ y la de 4 A, $4 v_3 = -263.58\,\text{W}$: en total, 5844.63 W.
Los resistores absorben $164.21^2/10 + 86.316^2/4 + 77.895^2/5 + 12^2/2 = 2696.51 + 1862.60 + 1213.52 + 72 = 5844.63\,\text{W}$.
