*Planteo.*
La fuente de 12 V (con el $+$ arriba) entrega $i_x$ por el resistor de 24 Ω hacia el nodo $b$, del que baja el resistor de 30 Ω y sale el de 60 Ω hacia el nodo $c$.
De $c$ baja el resistor de 10 Ω, y la fuente dependiente $0.7i_x$ inyecta su corriente en $c$ desde abajo.
La fuente dependiente con el resistor de 10 Ω en paralelo pasa a una fuente de tensión en serie; la variable de control $i_x$ queda en una rama que no se transforma.

*Ecuaciones.*
La fuente $0.7i_x$ con 10 Ω en paralelo equivale a una fuente de $0.7i_x \cdot 10 = 7i_x$ en serie con 10 Ω, con el $+$ arriba; sumado el resistor de 60 Ω, la rama de $b$ a tierra tiene 70 Ω y la fuente $7i_x$.
LCK en $b$ y la ley de Ohm en el resistor de 24 Ω:

$$
i_x = \frac{v_b}{30} + \frac{v_b - 7i_x}{70},
\qquad
i_x = \frac{12 - v_b}{24}
$$

*Solución.*
Con $v_b = 12 - 24i_x$ en la primera ecuación, multiplicada por 210: $210\, i_x = 7(12 - 24i_x) + 3(12 - 24i_x - 7i_x)$, es decir $210\,i_x = 120 - 261\,i_x$ y $471\, i_x = 120$:

$$
i_x = \frac{40}{157} = 0.25478\,\text{A}
$$

*Verificación.*
Con $i_x = 0.25478\,\text{A}$, $v_b = 12 - 24 \cdot 0.25478 = 5.88535\,\text{V}$ y la fuente dependiente vale $0.7 \cdot 0.25478 = 0.178344\,\text{A}$.
En el circuito original, la LCK en $c$, $(v_c - v_b)/60 + v_c/10 = 0.178344$, da $v_c = 2.36943\,\text{V}$.
LCK en $b$: por el resistor de 30 Ω bajan $5.88535/30 = 0.196178\,\text{A}$ y por el de 60 Ω salen $(5.88535 - 2.36943)/60 = 0.058599\,\text{A}$, que suman $0.25478\,\text{A} = i_x$.
