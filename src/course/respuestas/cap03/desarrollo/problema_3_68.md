*Planteo.*
Con la línea inferior como referencia, hay dos nodos con tensión desconocida: $A$, a la izquierda, y $B$, en el centro, con $V_o = v_B$ sobre el resistor de 20 Ω.
A $A$ llegan la fuente de 4 A desde tierra y el resistor de 40 Ω a tierra; la fuente de 3 A, por arriba, lleva corriente de $B$ hacia $A$.
El resistor de 10 Ω une $A$ con $B$, y de $B$ sale el resistor de 25 Ω hacia el terminal $+$ de la fuente de 24 V.
La rama de 25 Ω y 24 V se reemplaza por su equivalente de Norton para escribir las ecuaciones por inspección: una conductancia de $1/25\,\text{S}$ a tierra y una fuente de $24/25 = 0.96\,\text{A}$ que entra a $B$.

*Ecuaciones.*
Por inspección, en S, A y V:

$$
\begin{bmatrix}
1/40 + 1/10 & -1/10 \\
-1/10 & 1/10 + 1/20 + 1/25
\end{bmatrix}
\begin{bmatrix} v_A \\ v_B \end{bmatrix}
=
\begin{bmatrix} 4 + 3 \\ -3 + 0.96 \end{bmatrix},
\qquad\text{es decir}\qquad
\begin{bmatrix} 0.125 & -0.1 \\ -0.1 & 0.19 \end{bmatrix}
\begin{bmatrix} v_A \\ v_B \end{bmatrix}
=
\begin{bmatrix} 7 \\ -2.04 \end{bmatrix}
$$

*Solución.*
El determinante es $0.125 \cdot 0.19 - 0.1^2 = 0.01375$, y por Cramer

$$
v_A = \frac{7 \cdot 0.19 - 0.1 \cdot 2.04}{0.01375} = \frac{1.126}{0.01375} = 81.891\,\text{V},
\qquad
V_o = v_B = \frac{0.125 \cdot (-2.04) + 0.1 \cdot 7}{0.01375} = \frac{0.445}{0.01375} = 32.36\,\text{V}
$$

*Verificación.*
LCK en $B$ con los valores hallados: llegan $(81.891 - 32.364)/10 = 4.9527\,\text{A}$ por el resistor de 10 Ω y salen $3\,\text{A}$ por la fuente, $32.364/20 = 1.6182\,\text{A}$ por el de 20 Ω y $(32.364 - 24)/25 = 0.3345\,\text{A}$ hacia la fuente de 24 V: $3 + 1.6182 + 0.3345 = 4.9527\,\text{A}$.
Balance de potencia: la fuente de 4 A entrega $4 \cdot 81.891 = 327.56\,\text{W}$ y la de 3 A, que lleva su corriente de $v_B$ a $v_A$, $3 \cdot 49.527 = 148.58\,\text{W}$: en total, 476.15 W.
La fuente de 24 V recibe 0.3345 A por su terminal $+$ y absorbe 8.03 W; los resistores absorben $167.65 + 245.30 + 52.37 + 2.80 = 468.12\,\text{W}$ (40, 10, 20 y 25 Ω), y $8.03 + 468.12 = 476.15\,\text{W}$.
