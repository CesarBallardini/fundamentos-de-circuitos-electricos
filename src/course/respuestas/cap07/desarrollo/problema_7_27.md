*Planteo.*
La forma de onda de la figura 7.105 es una escalera: vale 0 antes de $t = -1$, 5 V entre $-1$ y 0, 15 V entre 0 y 1, $-10$ V entre 1 y 2 y 5 V desde $t = 2$ en adelante.
Se pide escribirla con escalones.

*Ecuaciones.*
Cada salto de la escalera, de altura $h$ en $t_0$, es un término $h\,u(t - t_0)$.

*Solución.*
Los saltos son $+5$ en $t = -1$, $15 - 5 = +10$ en $t = 0$, $-10 - 15 = -25$ en $t = 1$ y $5 - (-10) = +15$ en $t = 2$:

$$
v(t) = 5u(t+1) + 10u(t) - 25u(t-1) + 15u(t-2)\ \text{V}
$$

*Verificación.*
En $t = -0.5$: 5; en $t = 0.5$: $5 + 10 = 15$; en $t = 1.5$: $15 - 25 = -10$; en $t = 3$: $-10 + 15 = 5$.
La suma de los saltos, $5 + 10 - 25 + 15 = 5$, es el valor final de la escalera.
