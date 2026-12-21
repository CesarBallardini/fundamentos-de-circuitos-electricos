*Planteo.*
Se llama $C$ al nodo central, $P$ y $Q$ a los nodos de la circunferencia a la izquierda y a la derecha, y $B$ al de abajo.
Los arcos de 30 Ω unen $P$ con $Q$ (arriba), $P$ con $B$ y $Q$ con $B$; los resistores de 10 Ω unen $P$ y $Q$ con el centro, y la fuente de 120 V va de $B$ a $C$, con el terminal $+$ en $C$.
Los lazos $i_1$ (izquierda), $i_2$ (arriba) e $i_3$ (derecha) giran en sentido horario.
La fuente de 120 V está en la rama compartida por los lazos 1 y 3: $i_1$ la recorre de $+$ a $-$ (baja) e $i_3$ de $-$ a $+$ (sube).

*Ecuaciones.*
LTK en cada lazo, con las caídas en el sentido del lazo:

$$
\begin{aligned}
\text{lazo 1:}\quad & 30 i_1 + 10 (i_1 - i_2) + 120 = 0 \\
\text{lazo 2:}\quad & 30 i_2 + 10 (i_2 - i_3) + 10 (i_2 - i_1) = 0 \\
\text{lazo 3:}\quad & 30 i_3 + 10 (i_3 - i_2) - 120 = 0
\end{aligned}
$$

es decir

$$
\begin{bmatrix} 40 & -10 & 0 \\ -10 & 50 & -10 \\ 0 & -10 & 40 \end{bmatrix}
\begin{bmatrix} i_1 \\ i_2 \\ i_3 \end{bmatrix}
=
\begin{bmatrix} -120 \\ 0 \\ 120 \end{bmatrix}
$$

*Solución.*
El circuito es simétrico respecto del eje vertical y la fuente empuja $i_1$ e $i_3$ en sentidos opuestos, así que se prueba $i_3 = -i_1$.
El lazo 2 da entonces $50 i_2 = 10(i_1 + i_3) = 0$, es decir $i_2 = 0$, y el lazo 1 queda $40 i_1 = -120$:

$$
i_1 = -3\,\text{A},
\qquad
i_2 = 0,
\qquad
i_3 = 3\,\text{A}
$$

Los tres valores cumplen las tres ecuaciones: $-120 + 120 = 0$, $-30 + 30 = 0$ y $120 - 120 = 0$.

*Verificación.*
Por análisis nodal, con $B$ como referencia, $v_C = 120\,\text{V}$ y, por la simetría, $v_P = v_Q$; la LCK en $P$ da

$$
\frac{v_P}{30} + \frac{v_P - v_Q}{30} + \frac{v_P - 120}{10} = 0
\quad\Rightarrow\quad
4 v_P = 360,
\quad v_P = 90\,\text{V}
$$

Por el arco de 30 Ω de la izquierda bajan $90/30 = 3\,\text{A}$ de $P$ a $B$: es $-i_1$, porque $i_1$ sube por ese arco; por el arco superior no circula corriente, como indica $i_2 = 0$.
Balance de potencia: por la fuente suben $i_3 - i_1 = 6\,\text{A}$ y entrega $120 \cdot 6 = 720\,\text{W}$; los dos arcos laterales absorben $2 \cdot 30 \cdot 3^2 = 540\,\text{W}$ y los dos resistores de 10 Ω, $2 \cdot 10 \cdot 3^2 = 180\,\text{W}$: en total, 720 W.
