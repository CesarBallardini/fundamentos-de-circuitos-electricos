*Planteo.*
La fuente de 10 V (con el $+$ arriba) alimenta, a través del resistor de 2 Ω, el nodo $b$, al que la fuente de 2 A inyecta su corriente desde abajo.
De $b$ salen hacia el nodo $c$ el resistor de 1 Ω (por arriba) y la fuente dependiente $0.5V_o$, con la flecha hacia $c$; de $c$ baja el resistor de 4 Ω, sobre el que está $V_o$ con el $+$ arriba, así que $v_c = V_o$.
Por superposición se suman los aportes de las dos fuentes independientes; la dependiente queda encendida en los dos casos.

*Ecuaciones.*
LCK en $c$ (entran la corriente del resistor de 1 Ω y la de la fuente dependiente):

$$
(v_b - V_o) + 0.5V_o = \frac{V_o}{4}
\quad\Rightarrow\quad
v_b = 0.75\,V_o
$$

LCK en $b$, con $V_s$ e $I_s$ las fuentes independientes encendidas en cada caso:

$$
\frac{v_b - V_s}{2} + (v_b - V_o) + 0.5V_o = I_s
\quad\Rightarrow\quad
0.625\,V_o = I_s + \frac{V_s}{2}
$$

*Solución.*
Fuente de 10 V sola: $0.625\,V_o' = 5$, $V_o' = 8\,\text{V}$.
Fuente de 2 A sola: $0.625\,V_o'' = 2$, $V_o'' = 3.2\,\text{V}$.
La suma es

$$
V_o = 8 + 3.2 = 11.2\,\text{V}
$$

*Verificación.*
Con las dos fuentes, $v_b = 0.75 \cdot 11.2 = 8.4\,\text{V}$ y la fuente dependiente lleva $0.5 \cdot 11.2 = 5.6\,\text{A}$; la LCK en $b$ da $(8.4 - 10)/2 + (8.4 - 11.2) + 5.6 = -0.8 - 2.8 + 5.6 = 2\,\text{A}$.
Balance de potencia: la fuente de 10 V entrega $10 \cdot 0.8 = 8\,\text{W}$, la de 2 A $8.4 \cdot 2 = 16.8\,\text{W}$ y la dependiente, que lleva sus 5.6 A de $b$ a $c$ subiendo 2.8 V, $5.6 \cdot 2.8 = 15.68\,\text{W}$; en total 40.48 W.
Los resistores absorben $2 \cdot 0.8^2 + 1 \cdot 2.8^2 + 11.2^2/4 = 1.28 + 7.84 + 31.36 = 40.48\,\text{W}$.
