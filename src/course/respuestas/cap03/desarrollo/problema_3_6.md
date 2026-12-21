*Planteo.*
Con la línea inferior como referencia, se llama $L$ al nodo superior izquierdo, fijado en 12 V por la fuente de la izquierda (terminal $+$ arriba), y $R$ al nodo superior derecho.
El resistor de 4 Ω une $L$ con $v_o$; de $v_o$ baja el resistor de 6 Ω, y de $R$, el de 2 Ω.
La fuente de 10 V une $v_o$ (terminal $+$) con $R$ (terminal $-$), así que $v_o - v_R = 10\,\text{V}$ y los dos nodos forman un supernodo.
$I_1$ baja por la fuente de 12 V, $I_2$ por el resistor de 6 Ω e $I_3$ por el de 2 Ω.

*Ecuaciones.*
LCK en el supernodo, con las corrientes que salen de él, y la restricción de la fuente:

$$
\frac{v_o - 12}{4} + \frac{v_o}{6} + \frac{v_R}{2} = 0,
\qquad
v_R = v_o - 10
$$

*Solución.*
Al reemplazar $v_R$ y multiplicar por 12: $3(v_o - 12) + 2v_o + 6(v_o - 10) = 0$, es decir $11v_o = 96$:

$$
v_o = \frac{96}{11} = 8.727\,\text{V},
\qquad
v_R = v_o - 10 = -1.273\,\text{V}
$$

$I_1$ baja por la fuente, así que es la corriente que llega a $L$ por el resistor de 4 Ω desde $v_o$:

$$
I_1 = \frac{v_o - 12}{4} = -0.8182\,\text{A},
\qquad
I_2 = \frac{v_o}{6} = 1.455\,\text{A},
\qquad
I_3 = \frac{v_R}{2} = -0.6364\,\text{A}
$$

*Verificación.*
Las tres corrientes bajan a la línea inferior, que no tiene otras ramas: su suma, $-9/11 + 16/11 - 7/11$, es cero.
Balance de potencia: la fuente de 12 V entrega $12 \cdot 9/11 = 9.818\,\text{W}$, y la de 10 V, por la que suben $7/11\,\text{A}$ de $R$ a $v_o$ (de $-$ a $+$), entrega $10 \cdot 7/11 = 6.364\,\text{W}$; en total, 16.18 W.
Los resistores absorben $4 (9/11)^2 + 6 (16/11)^2 + 2 (7/11)^2 = 2.678 + 12.69 + 0.8099 = 16.18\,\text{W}$.
