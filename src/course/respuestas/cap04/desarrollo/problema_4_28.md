*Planteo.*
La fuente de 8 V (con el $+$ arriba), el resistor de 1 Ω y el de 4 Ω forman una rama serie por la que circula $I_o$ hacia la derecha; $V_o$ es la tensión del resistor de 4 Ω, con el $+$ a la izquierda, así que $V_o = 4I_o$.
En el nodo de la derecha, $b$, bajan a la línea inferior el resistor de 3 Ω y la fuente dependiente $V_o/3$, con la flecha hacia abajo.
La fuente dependiente con el resistor de 3 Ω en paralelo pasa a una fuente de tensión en serie, y queda un único lazo.

*Ecuaciones.*
La fuente de corriente $V_o/3$ con 3 Ω en paralelo equivale a una fuente de $3 \cdot V_o/3 = V_o$ en serie con 3 Ω; como la corriente original sale de $b$ hacia abajo, la tensión de la rama es

$$
v_b = 3I_o - V_o
$$

LTK en el lazo, con $V_o = 4I_o$:

$$
8 = 1 \cdot I_o + 4I_o + (3I_o - 4I_o)
$$

*Solución.*
$8 = 4I_o$, así que

$$
I_o = 2\,\text{A}
$$

y $V_o = 8\,\text{V}$.

*Verificación.*
En el circuito original, $v_b = 8 - 1 \cdot 2 - 8 = -2\,\text{V}$: por el resistor de 3 Ω suben $2/3\,\text{A}$ y por la fuente dependiente bajan $8/3\,\text{A}$, y la diferencia, $8/3 - 2/3 = 2\,\text{A}$, es la $I_o$ que llega a $b$.
Balance de potencia: la fuente de 8 V entrega $8 \cdot 2 = 16\,\text{W}$ y la dependiente, que lleva $8/3\,\text{A}$ de $-2\,\text{V}$ a 0 V, entrega $2 \cdot 8/3 = 5.333\,\text{W}$; los resistores absorben $1 \cdot 2^2 + 4 \cdot 2^2 + 2^2/3 = 4 + 16 + 1.333 = 21.333\,\text{W}$.
