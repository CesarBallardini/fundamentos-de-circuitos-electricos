*Planteo.*
Las cuatro formas de onda de la figura 7.104 se escriben con escalones y rampas.
a) $v_1$ vale 1 entre $-1$ y 0 y $-1$ entre 0 y 1; b) $v_2$ salta a 2 en $t = 2$ y baja en línea recta hasta 0 en $t = 4$; c) $v_3$ vale 2 entre 2 y 4 y 4 entre 4 y 6; d) $v_4$ salta a $-1$ en $t = 1$, baja en línea recta hasta $-2$ en $t = 2$ y allí vuelve a 0.

*Ecuaciones.*
Cada salto de altura $h$ en $t_0$ es $h\,u(t - t_0)$, y cada cambio de pendiente $m$ en $t_0$ es $m\,r(t - t_0)$.

*Solución.*
a) Saltos de $+1$ en $-1$, de $-2$ en 0 y de $+1$ en 1:

$$
v_1(t) = u(t+1) - 2u(t) + u(t-1)
$$

b) Salto de $+2$ en $t = 2$ con un cambio de pendiente a $-1$, y vuelta a pendiente 0 en $t = 4$, donde la señal ya llegó a 0:

$$
v_2(t) = 2u(t-2) - r(t-2) + r(t-4)
$$

c) Saltos de $+2$ en 2, de $+2$ en 4 y de $-4$ en 6:

$$
v_3(t) = 2u(t-2) + 2u(t-4) - 4u(t-6)
$$

d) Salto de $-1$ y pendiente $-1$ desde $t = 1$; en $t = 2$ la pendiente vuelve a 0 y la señal salta de $-2$ a 0:

$$
v_4(t) = -u(t-1) - r(t-1) + r(t-2) + 2u(t-2)
$$

*Verificación.*
Por otro camino, b) es la recta $4 - t$ dentro de la ventana de 2 a 4, $(4 - t)[u(t-2) - u(t-4)]$, y d) es la recta $-t$ dentro de la ventana de 1 a 2, $-t[u(t-1) - u(t-2)]$.
En $t = 3$ las dos formas de b) dan $2 - 1 = 1 = 4 - 3$, y en $t = 5$, $2 - 3 + 1 = 0$.
En $t = 1.5$ las dos formas de d) dan $-1 - 0.5 = -1.5$, y en $t = 3$, $-1 - 2 + 1 + 2 = 0$.
En a), en $t = 0.5$: $1 - 2 = -1$; en c), en $t = 5$: $2 + 2 = 4$ y en $t = 7$: $2 + 2 - 4 = 0$.
