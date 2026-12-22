*Planteo.*
En la figura 6.49, el nodo izquierdo une el resistor de 30 Ω, el capacitor $C_1$ (con $v_1$, $+$ arriba) y el resistor de 10 Ω; el nodo central une el de 10 Ω, el de 50 Ω y la rama de 20 Ω con la fuente de 60 V ($+$ arriba) hacia la línea inferior; el de 50 Ω llega al capacitor $C_2$ (con $v_2$, $+$ arriba).
Se piden $v_1$ y $v_2$ en cd.

*Ecuaciones.*
En cd la tensión de cada capacitor es constante, $i = C\,dv/dt = 0$, y los capacitores son circuitos abiertos.
Por el resistor de 50 Ω no circula corriente, así que $v_2$ es la tensión del nodo central, y queda una sola malla: fuente de 60 V, 20 Ω, 10 Ω y 30 Ω, recorrida por la corriente $i$:

$$
60 = (20 + 10 + 30)\,i
$$

*Solución.*

$$
i = \frac{60}{60} = 1\,\text{A},
\qquad
v_1 = 30 \cdot 1 = 30\,\text{V},
\qquad
v_2 = 60 - 20 \cdot 1 = 40\,\text{V}
$$

*Verificación.*
Por el otro camino, el nodo central está 10 Ω · 1 A por encima del izquierdo: $30 + 10 = 40\,\text{V}$, igual que $v_2$.
Balance de potencia: la fuente entrega $60 \cdot 1 = 60\,\text{W}$ y los resistores absorben $(20 + 10 + 30) \cdot 1^2 = 60\,\text{W}$.
