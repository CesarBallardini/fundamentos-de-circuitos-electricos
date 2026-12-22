*Planteo.*
La fuente de 60 V (con el $+$ arriba) entrega $i_x$ por el resistor de 15 Ω hacia el nodo $b$, del que baja el resistor de 50 Ω.
De $b$ salen hacia el nodo $c$ el resistor de 10 Ω (por arriba) y la fuente dependiente $0.5i_x$, con la flecha hacia $c$; de $c$ baja el resistor de 40 Ω.
La fuente dependiente con el resistor de 10 Ω en paralelo pasa a una fuente de tensión en serie; la variable de control $i_x$ queda en una rama que no se transforma.

*Ecuaciones.*
La fuente $0.5i_x$ con 10 Ω en paralelo equivale a una fuente de $0.5i_x \cdot 10 = 5i_x$ en serie con 10 Ω, con el $+$ hacia $c$; sumado el resistor de 40 Ω, queda una rama de $b$ a tierra con 50 Ω y la fuente $5i_x$, por la que bajan $(v_b + 5i_x)/50$.
LCK en $b$ y ley de Ohm en el resistor de 15 Ω:

$$
i_x = \frac{v_b}{50} + \frac{v_b + 5i_x}{50},
\qquad
i_x = \frac{60 - v_b}{15}
$$

*Solución.*
La primera ecuación da $45\, i_x = 2 v_b$; con $v_b = 60 - 15i_x$, $45\, i_x = 120 - 30\, i_x$ y $75\, i_x = 120$:

$$
i_x = 1.6\,\text{A}
$$

y $v_b = 60 - 24 = 36\,\text{V}$.

*Verificación.*
En el circuito original, la fuente dependiente vale $0.5 \cdot 1.6 = 0.8\,\text{A}$ y la LCK en $c$, $(36 - v_c)/10 + 0.8 = v_c/40$, da $v_c = 4.4/0.125 = 35.2\,\text{V}$.
LCK en $b$: salen $36/50 + (36 - 35.2)/10 + 0.8 = 0.72 + 0.08 + 0.8 = 1.6\,\text{A} = i_x$.
Balance de potencia: la fuente de 60 V entrega $60 \cdot 1.6 = 96\,\text{W}$; la dependiente, que lleva 0.8 A de 36 V a 35.2 V, absorbe 0.64 W, y los resistores $15 \cdot 1.6^2 + 36^2/50 + 10 \cdot 0.08^2 + 35.2^2/40 = 38.4 + 25.92 + 0.064 + 30.976 = 95.36\,\text{W}$.
