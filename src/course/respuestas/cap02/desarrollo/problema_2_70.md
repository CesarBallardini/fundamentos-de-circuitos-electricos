*Planteo.*
La fuente de 25 V tiene el terminal $-$ en el nodo $o$, puesto a tierra, y el $+$ en el vértice superior del puente.
La rama de la izquierda tiene 8 kΩ arriba y 12 kΩ abajo, con el nodo $a$ en el medio; la de la derecha, 15 kΩ arriba y 10 kΩ abajo, con el nodo $b$ en el medio; $a$ y $b$ no están unidos.
Se piden $v_a$, $v_b$ y $v_{ab}$ con la tierra en $o$, y luego con la tierra en $a$ (incluida la tensión del nodo $o$).

*Ecuaciones.*
Cada rama, con 25 V en sus extremos, es un divisor de tensión:

$$
v_a = 25 \cdot \frac{12}{8 + 12},
\qquad
v_b = 25 \cdot \frac{10}{15 + 10},
\qquad
v_{ab} = v_a - v_b
$$

Al mover la tierra a $a$, cada tensión de nodo pierde $v_a$ (la de antes); las diferencias entre nodos no cambian.

*Solución.*
a) Con la tierra en $o$:

$$
v_a = 15\,\text{V},
\qquad
v_b = 10\,\text{V},
\qquad
v_{ab} = 5\,\text{V}
$$

b) Con la tierra en $a$: $v_a = 0$, $v_b = 10 - 15 = -5\,\text{V}$, $v_o = 0 - 15 = -15\,\text{V}$ y $v_{ab} = 0 - (-5) = 5\,\text{V}$.

*Verificación.*
Por la ley de Ohm: la rama izquierda lleva $25/20\,\text{k}\Omega = 1.25\,\text{mA}$ y el de 8 kΩ cae 10 V, así que $v_a = 25 - 10 = 15\,\text{V}$; la derecha lleva $25/25\,\text{k}\Omega = 1\,\text{mA}$ y el de 15 kΩ cae 15 V, así que $v_b = 10\,\text{V}$.
En b), el vértice superior queda a $25 - 15 = 10\,\text{V}$ y la diferencia entre él y $o$ sigue siendo $10 - (-15) = 25\,\text{V}$, la tensión de la fuente.
