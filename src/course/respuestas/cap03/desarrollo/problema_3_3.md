*Planteo.*
Todos los elementos están en paralelo entre el nodo superior $v_o$ y la línea inferior, que se toma como referencia.
La fuente de 10 A inyecta corriente en $v_o$, la fuente de 2 A la extrae, y los resistores de 10, 20, 30 y 60 Ω llevan $I_1$, $I_2$, $I_3$ e $I_4$ hacia abajo.
Con una sola incógnita, $v_o$, basta una ecuación de LCK.

*Ecuaciones.*
Las corrientes que entran por las fuentes igualan a las que salen por los resistores:

$$
10 - 2 = \frac{v_o}{10} + \frac{v_o}{20} + \frac{v_o}{30} + \frac{v_o}{60}
$$

*Solución.*
La suma de conductancias es $(6 + 3 + 2 + 1)/60 = 12/60 = 0.2\,\text{S}$, así que

$$
v_o = \frac{8}{0.2} = 40\,\text{V}
$$

y por la ley de Ohm

$$
I_1 = \frac{40}{10} = 4\,\text{A},
\qquad
I_2 = \frac{40}{20} = 2\,\text{A},
\qquad
I_3 = \frac{40}{30} = 1.333\,\text{A},
\qquad
I_4 = \frac{40}{60} = 0.6667\,\text{A}
$$

*Verificación.*
Las cuatro corrientes suman $4 + 2 + 1.333 + 0.6667 = 8\,\text{A}$, la corriente neta que entregan las fuentes.
Balance de potencia: la fuente de 10 A entrega $10 \cdot 40 = 400\,\text{W}$ y la de 2 A absorbe $2 \cdot 40 = 80\,\text{W}$; los resistores absorben $40^2(1/10 + 1/20 + 1/30 + 1/60) = 1600 \cdot 0.2 = 320\,\text{W}$, y $80 + 320 = 400\,\text{W}$.
