*Planteo.*
La fuente de 20 A inyecta corriente desde el conductor inferior en el nodo central superior.
A la izquierda, los resistores de 10 Ω ($i_4$) y 40 Ω ($i_3$) en paralelo van del nodo central a un conductor que baja al inferior; a la derecha, los de 20 Ω ($i_2$) y 30 Ω ($i_1$) van del nodo central a otro conductor que también baja al inferior.
Los cuatro resistores quedan, entonces, entre el nodo central y el conductor inferior, en paralelo con la fuente, y las cuatro corrientes salen del nodo central.
Se llama $v$ a la tensión del nodo central respecto del conductor inferior.

*Ecuaciones.*
La conductancia equivalente es la suma de las cuatro, y cada corriente es $v/R$ (divisor de corriente):

$$
G = \frac{1}{10} + \frac{1}{40} + \frac{1}{20} + \frac{1}{30},
\qquad
v = \frac{20}{G}
$$

*Solución.*
$G = 0.208333\,\text{S}$, es decir $R_\text{eq} = 4.8\,\Omega$, y $v = 20 \cdot 4.8 = 96\,\text{V}$:

$$
i_1 = \frac{96}{30} = 3.2\,\text{A},
\qquad
i_2 = \frac{96}{20} = 4.8\,\text{A},
\qquad
i_3 = \frac{96}{40} = 2.4\,\text{A},
\qquad
i_4 = \frac{96}{10} = 9.6\,\text{A}
$$

*Verificación.*
LCK en el nodo central: $3.2 + 4.8 + 2.4 + 9.6 = 20\,\text{A}$, la corriente de la fuente.
Balance de potencia: la fuente entrega $96 \cdot 20 = 1920\,\text{W}$, y los resistores absorben $96^2 \cdot G = 9216 \cdot 0.208333 = 1920\,\text{W}$.
