*Planteo.*
En la figura 7.99, el resistor de 10 Ω está a la izquierda; desde su terminal superior, el inductor de 6 H lleva $i$ hacia la derecha hasta el nodo $b$, del que bajan la fuente de corriente dependiente $0.5i$ (flecha hacia abajo) y el resistor de 40 Ω.
Se pide $i(t)$ para $t > 0$ con $i(0) = 2\,\text{A}$.
La línea inferior es la referencia.

*Ecuaciones.*
LCK en $b$: la corriente $i$ que llega se reparte entre la fuente y el resistor de 40 Ω,

$$
i = 0.5i + \frac{v_b}{40}
\quad\Rightarrow\quad
v_b = 20i
$$

La corriente $i$ vuelve por el resistor de 10 Ω de abajo hacia arriba, así que su terminal superior queda a $-10i$.
La tensión del inductor, de izquierda a derecha, da

$$
6\,\frac{di}{dt} = -10i - v_b = -30i
$$

*Solución.*
El inductor ve una resistencia equivalente de $10 + 20 = 30\,\Omega$:

$$
\tau = \frac{6}{30} = 0.2\,\text{s},
\qquad
i(t) = 2e^{-5t}\,\text{A}, \quad t > 0
$$

*Verificación.*
Balance de energía: el inductor guarda al principio $\tfrac{1}{2} \cdot 6 \cdot 2^2 = 12\,\text{J}$.
El resistor de 10 Ω absorbe $10i^2$, el de 40 Ω $v_b^2/40 = 10i^2$ y la fuente dependiente $v_b \cdot 0.5i = 10i^2$ (la corriente entra por su terminal de mayor tensión); en total $30i^2$, y $\int_0^\infty 30 \cdot 4e^{-10t}\,dt = 12\,\text{J}$.
