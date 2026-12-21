*Planteo.*
Con la línea inferior como referencia, de $v_1$ baja el resistor de 8 Ω y de $v_2$, el de 4 Ω; la fuente de 3 A inyecta corriente en $v_2$.
Entre los dos nodos hay una rama serie: el resistor de 2 Ω junto a $v_1$ y la fuente de 2 V, con el terminal $+$ del lado de $v_1$.
La rama serie no fija la tensión entre $v_1$ y $v_2$, porque incluye un resistor: su corriente de $v_1$ a $v_2$ es $(v_1 - 2 - v_2)/2$, ya que la fuente baja 2 V en ese sentido.

*Ecuaciones.*
LCK en los dos nodos, con las corrientes que salen de cada uno:

$$
\begin{aligned}
\text{nodo } v_1\text{:}\quad & \frac{v_1}{8} + \frac{v_1 - v_2 - 2}{2} = 0 \\
\text{nodo } v_2\text{:}\quad & \frac{v_2}{4} - \frac{v_1 - v_2 - 2}{2} = 3
\end{aligned}
$$

*Solución.*
La primera ecuación, multiplicada por 8, queda $5v_1 - 4v_2 = 8$.
La suma de las dos ecuaciones elimina la rama serie: $v_1/8 + v_2/4 = 3$, es decir $v_1 + 2v_2 = 24$.
Con $v_1 = 24 - 2v_2$, la primera da $120 - 14v_2 = 8$, así que $v_2 = 8$ y

$$
v_1 = 8\,\text{V},
\qquad
v_2 = 8\,\text{V}
$$

*Verificación.*
La rama serie lleva $(8 - 8 - 2)/2 = -1\,\text{A}$: circula 1 A de $v_2$ a $v_1$, que baja por el resistor de 8 Ω ($8/8 = 1\,\text{A}$).
En $v_2$ entran los 3 A de la fuente y salen $8/4 = 2\,\text{A}$ por el resistor de 4 Ω y 1 A por la rama serie.
Balance de potencia: la fuente de 3 A entrega $3 \cdot 8 = 24\,\text{W}$ y la de 2 V, recorrida de $-$ a $+$ por 1 A, entrega $2\,\text{W}$; los resistores absorben $8^2/8 + 2 \cdot 1^2 + 8^2/4 = 8 + 2 + 16 = 26\,\text{W}$.
