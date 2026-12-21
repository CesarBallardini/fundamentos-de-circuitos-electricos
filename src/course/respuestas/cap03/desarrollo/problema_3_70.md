*Planteo.*
Los nodos son $V_1$ y $V_2$, con la línea inferior como referencia; los resistores se dan por su conductancia.
A $V_1$ entra la fuente de 4 A y bajan a tierra las conductancias de 1 S y de 2 S; por la de 2 S baja $i_x$, así que $i_x = 2V_1$.
La fuente dependiente $4i_x$, entre los dos nodos, lleva corriente de $V_2$ hacia $V_1$.
De $V_2$ bajan la conductancia de 5 S y la fuente de 2 A, que saca corriente del nodo.
Entre $V_1$ y $V_2$ no hay ningún resistor, así que la matriz de conductancias es diagonal.

*Ecuaciones.*
Por inspección, con la fuente dependiente escrita como una fuente más:

$$
\begin{bmatrix} 3 & 0 \\ 0 & 5 \end{bmatrix}
\begin{bmatrix} V_1 \\ V_2 \end{bmatrix}
=
\begin{bmatrix} 4 + 4 i_x \\ -2 - 4 i_x \end{bmatrix},
\qquad
i_x = 2 V_1
$$

*Solución.*
La primera ecuación queda $3V_1 = 4 + 8V_1$, es decir $-5V_1 = 4$:

$$
V_1 = -0.8\,\text{V}
$$

Con $i_x = -1.6\,\text{A}$, la segunda da $5V_2 = -2 + 6.4 = 4.4$:

$$
V_2 = 0.88\,\text{V}
$$

*Verificación.*
La fuente dependiente vale $4i_x = -6.4\,\text{A}$: en realidad lleva 6.4 A de $V_1$ hacia $V_2$.
LCK en $V_2$: llegan 6.4 A y salen $5 \cdot 0.88 = 4.4\,\text{A}$ por la conductancia y 2 A por la fuente.
Balance de potencia: la fuente de 4 A entrega $4 \cdot (-0.8) = -3.2\,\text{W}$, la de 2 A entrega $-2 \cdot 0.88 = -1.76\,\text{W}$ y la dependiente, que lleva 6.4 A de $-0.8\,\text{V}$ a $0.88\,\text{V}$, entrega $6.4 \cdot 1.68 = 10.752\,\text{W}$: en total, 5.792 W.
Las conductancias absorben $G V^2$: $1 \cdot 0.64 + 2 \cdot 0.64 + 5 \cdot 0.7744 = 0.64 + 1.28 + 3.872 = 5.792\,\text{W}$.
