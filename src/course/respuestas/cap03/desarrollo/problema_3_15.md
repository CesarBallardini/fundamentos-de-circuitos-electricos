*Planteo.*
Los valores de los resistores son conductancias, en siemens.
Con la línea inferior como referencia, se llama $L$ al nodo izquierdo, $M$ al central y $R$ al derecho.
De $L$ baja la conductancia de 6 S, con $i_o$ hacia abajo; de $M$, la de 5 S; la de 3 S une $M$ con $R$.
La fuente de 10 V une $L$ (terminal $+$) con $M$ (terminal $-$): $v_L - v_M = 10\,\text{V}$, y los dos nodos forman un supernodo.
La fuente de 2 A lleva corriente de $L$ a $R$ por arriba y la de 4 A inyecta corriente en $R$ desde tierra.

*Ecuaciones.*
LCK en el supernodo y en $R$, con las corrientes que salen ($i = Gv$):

$$
\begin{aligned}
\text{supernodo } L\text{–}M\text{:}\quad & 6v_L + 5v_M + 3(v_M - v_R) + 2 = 0 \\
\text{nodo } R\text{:}\quad & 3(v_R - v_M) = 2 + 4 \\
\text{restricción:}\quad & v_L = v_M + 10
\end{aligned}
$$

*Solución.*
El nodo $R$ da $v_R - v_M = 2\,\text{V}$; en el supernodo, $6(v_M + 10) + 5v_M - 6 + 2 = 0$, es decir $11v_M = -56$:

$$
v_M = -\frac{56}{11} = -5.0909\,\text{V},
\qquad
v_L = \frac{54}{11} = 4.9091\,\text{V},
\qquad
v_R = -3.0909\,\text{V}
$$

$$
i_o = 6v_L = \frac{324}{11} = 29.45\,\text{A}
$$

Las potencias, con $p = Gv^2$:

$$
p_{6\,\text{S}} = 6 \cdot 4.9091^2 = 144.6\,\text{W},
\qquad
p_{5\,\text{S}} = 5 \cdot 5.0909^2 = 129.6\,\text{W},
\qquad
p_{3\,\text{S}} = 3 \cdot 2^2 = 12\,\text{W}
$$

*Verificación.*
Balance de potencia.
Por la fuente de 10 V circulan $i_o + 2 = 31.4545\,\text{A}$ de $M$ a $L$ (de $-$ a $+$), así que entrega $10 \cdot 31.4545 = 314.55\,\text{W}$.
La fuente de 2 A lleva su corriente de 4.9091 V a $-3.0909\,\text{V}$ y absorbe $2 \cdot 8 = 16\,\text{W}$; la de 4 A entrega $4 v_R = -12.36\,\text{W}$, es decir, absorbe 12.36 W.
La potencia neta de las fuentes, $314.55 - 16 - 12.36 = 286.2\,\text{W}$, es la que absorben las conductancias: $144.6 + 129.6 + 12 = 286.2\,\text{W}$.
