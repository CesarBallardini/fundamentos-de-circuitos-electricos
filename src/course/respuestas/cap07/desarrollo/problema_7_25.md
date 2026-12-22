*Planteo.*
Se pide la gráfica de dos señales dadas con funciones singulares: a) $i(t) = u(t-2) + u(t+2)$; b) $v(t) = r(t) - r(t-3) + 4u(t-5) - 8u(t-8)$.

*Ecuaciones.*
El escalón $u(t - t_0)$ vale 0 antes de $t_0$ y 1 después; la rampa $r(t - t_0)$ vale 0 antes de $t_0$ y $t - t_0$ después.
La señal se obtiene sumando, en cada intervalo entre instantes de cambio, los términos que ya empezaron.

*Solución.*
a) Los instantes de cambio son $t = -2$ y $t = 2$:

$$
i(t) =
\begin{cases}
0, & t < -2 \\
1, & -2 < t < 2 \\
2, & t > 2
\end{cases}
$$

La gráfica es una escalera con dos saltos de 1.

b) Los instantes de cambio son 0, 3, 5 y 8.
Entre 0 y 3 sólo actúa $r(t)$; desde 3, $r(t) - r(t-3) = 3$; en 5 se suman 4 y en 8 se restan 8:

$$
v(t) =
\begin{cases}
0, & t < 0 \\
t, & 0 < t < 3 \\
3, & 3 < t < 5 \\
7, & 5 < t < 8 \\
-1, & t > 8
\end{cases}
$$

La gráfica es una rampa de pendiente 1 hasta 3, un tramo constante en 3, un salto a 7 y una bajada brusca a $-1$, que se mantiene.

*Verificación.*
Se evalúan las expresiones originales en un punto de cada tramo.
a) En $t = -1$: $0 + 1 = 1$; en $t = 2.5$: $1 + 1 = 2$.
b) En $t = 2.5$: $2.5$; en $t = 4$: $4 - 1 = 3$; en $t = 6$: $6 - 3 + 4 = 7$; en $t = 9$: $9 - 6 + 4 - 8 = -1$.
