*Planteo.*
Se piden cuatro señales definidas por tramos escritas con funciones singulares: a) $v$ vale 0 antes de $t = 0$ y $-5$ después; b) $i$ vale $-10$ entre 1 y 3, $10$ entre 3 y 5 y 0 fuera de ese intervalo; c) $x$ sube de 0 a 1 entre 1 y 2, vale 1 entre 2 y 3 y baja a 0 entre 3 y 4; d) $y$ vale 2 antes de 0, $-5$ entre 0 y 1 y 0 después.

*Ecuaciones.*
Cada salto de altura $h$ en $t_0$ es un escalón $h\,u(t - t_0)$, y cada cambio de pendiente $m$ en $t_0$ es una rampa $m\,r(t - t_0)$.
Un valor que sólo existe antes de un instante se escribe con el escalón reflejado: $u(-t)$ vale 1 para $t < 0$ y 0 después.

*Solución.*
a) Un salto de $-5$ en $t = 0$:

$$
v(t) = -5u(t)
$$

b) Saltos de $-10$ en $t = 1$, de $+20$ en $t = 3$ y de $-10$ en $t = 5$:

$$
i(t) = -10u(t-1) + 20u(t-3) - 10u(t-5)
$$

c) La pendiente pasa a $+1$ en $t = 1$, a 0 en $t = 2$, a $-1$ en $t = 3$ y otra vez a 0 en $t = 4$; los cambios son $+1$, $-1$, $-1$ y $+1$:

$$
x(t) = r(t-1) - r(t-2) - r(t-3) + r(t-4)
$$

d) El valor 2 antes de 0 es $2u(-t)$; en $t = 0$ empieza el $-5$ y en $t = 1$ se anula con un salto de $+5$:

$$
y(t) = 2u(-t) - 5u(t) + 5u(t-1)
$$

Como $u(-t) = 1 - u(t)$ (salvo en $t = 0$), d) también se escribe $2 - 7u(t) + 5u(t-1)$.

*Verificación.*
Se evalúa cada expresión en un punto de cada tramo.
b) En $t = 2$, $-10$; en $t = 4$, $-10 + 20 = 10$; en $t = 6$, $-10 + 20 - 10 = 0$.
c) En $t = 1.5$, $0.5$; en $t = 2.5$, $1.5 - 0.5 = 1$; en $t = 3.5$, $2.5 - 1.5 - 0.5 = 0.5 = 4 - 3.5$; en $t = 5$, $4 - 3 - 2 + 1 = 0$.
d) En $t = -1$, 2; en $t = 0.5$, $-5$; en $t = 2$, $-5 + 5 = 0$.
