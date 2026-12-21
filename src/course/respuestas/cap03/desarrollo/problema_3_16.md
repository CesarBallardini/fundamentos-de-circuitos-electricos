*Planteo.*
Los valores de los resistores son conductancias, en siemens; la referencia es la línea inferior.
La fuente de 2 A inyecta corriente en $v_1$, del que bajan 1 S; la conductancia de 2 S une $v_1$ con $v_3$ por arriba.
La fuente dependiente $2v_o$ une $v_1$ (terminal $+$) con $v_2$ (terminal $-$); de $v_2$ bajan 4 S, cuya tensión es $v_o = v_2$, y la conductancia de 8 S une $v_2$ con $v_3$.
La fuente de 13 V (terminal $+$ arriba) fija $v_3 = 13\,\text{V}$.
La fuente dependiente forma un supernodo $v_1$–$v_2$ con $v_1 - v_2 = 2v_o = 2v_2$, es decir $v_1 = 3v_2$.

*Ecuaciones.*
LCK en el supernodo, con las corrientes que salen ($i = Gv$):

$$
1 \cdot v_1 + 2(v_1 - v_3) + 4v_2 + 8(v_2 - v_3) = 2,
\qquad
v_1 = 3v_2,
\qquad
v_3 = 13
$$

*Solución.*
La LCK queda $3v_1 + 12v_2 = 2 + 10 \cdot 13 = 132$; con $v_1 = 3v_2$ resulta $21v_2 = 132$:

$$
v_1 = \frac{132}{7} = 18.86\,\text{V},
\qquad
v_2 = \frac{132}{21} = 6.286\,\text{V},
\qquad
v_3 = 13\,\text{V}
$$

*Verificación.*
LCK en $v_1$ sola: entran 2 A y salen $18.857\,\text{A}$ por 1 S y $2(18.857 - 13) = 11.714\,\text{A}$ por 2 S, así que por la fuente dependiente pasan $2 - 30.571 = -28.571\,\text{A}$, es decir 28.571 A de $v_2$ a $v_1$.
De $v_2$ salen esos 28.571 A por la fuente dependiente y $4 \cdot 6.2857 = 25.143\,\text{A}$ por 4 S, y llegan $8(13 - 6.2857) = 53.714\,\text{A}$ por 8 S: $28.571 + 25.143 = 53.714$, y la LCK se cumple.
Por la fuente de 13 V suben $53.714 - 11.714 = 42\,\text{A}$: los que salen de $v_3$ por 8 S menos los que llegan por 2 S.
Balance de potencia: la fuente de 2 A entrega $2 \cdot 18.857 = 37.71\,\text{W}$, la de 13 V, $13 \cdot 42 = 546\,\text{W}$, y la dependiente, recorrida de $-$ a $+$, entrega $12.571 \cdot 28.571 = 359.2\,\text{W}$: en total, 942.9 W.
Las conductancias absorben $18.857^2 + 2 \cdot 5.857^2 + 4 \cdot 6.2857^2 + 8 \cdot 6.7143^2 = 355.6 + 68.61 + 158.0 + 360.7 = 942.9\,\text{W}$.
