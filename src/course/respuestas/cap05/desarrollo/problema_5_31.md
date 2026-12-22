*Planteo.*
En la figura 5.69 la fuente de 4 mA inyecta su corriente en el nodo $A$, que tiene 3 kΩ a tierra, 6 kΩ hasta el nodo $B$ y 12 kΩ, por arriba, hasta la salida.
El nodo $B$ tiene 6 kΩ a tierra, con $i_x$ hacia abajo, y es la entrada no inversora de un seguidor de tensión.
El cable de la fuente cruza la bajada del resistor de 3 kΩ sin puente, y el cruce se toma como un nodo (como en 5.14).
Se pide $i_x$ con el amplificador ideal.

*Ecuaciones.*
La entrada no inversora no toma corriente, así que los dos resistores de 6 kΩ forman un divisor, y el seguidor copia esa tensión:

$$
v_B = \frac{v_A}{2},
\qquad
v_o = v_B
$$

LCK en $A$, en miliamperes con tensiones en voltios y resistencias en kilohmios:

$$
4 = \frac{v_A}{3} + \frac{v_A - v_B}{6} + \frac{v_A - v_o}{12}
$$

*Solución.*
Con $v_B = v_o = v_A/2$:

$$
4 = v_A\left(\frac{1}{3} + \frac{1}{12} + \frac{1}{24}\right) = \frac{11}{24}\,v_A
\quad\Rightarrow\quad
v_A = \frac{96}{11} = 8.727273\,\text{V}
$$

$$
v_B = 4.363636\,\text{V},
\qquad
i_x = \frac{4.363636}{6\,\text{k}\Omega} = 0.727273\,\text{mA}
$$

*Verificación.*
Balance de potencia: la fuente entrega $4 \cdot 8.727273 = 34.9091\,\text{mW}$.
Por el resistor de 12 kΩ la corriente va de $A$ a la salida, $(8.727273 - 4.363636)/12 = 0.363636\,\text{mA}$, así que el amplificador la recibe y absorbe $4.363636 \cdot 0.363636 = 1.5868\,\text{mW}$.
Los resistores absorben 25.3884 (3 kΩ), 3.1736 (6 kΩ entre $A$ y $B$), 3.1736 (6 kΩ de $B$) y 1.5868 mW (12 kΩ), en total 33.3223 mW, igual a $34.9091 - 1.5868$.
