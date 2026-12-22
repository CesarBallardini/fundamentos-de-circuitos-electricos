*Planteo.*
Se pide dibujar $i(t) = r(t) - r(t-1) - u(t-2) - r(t-2) + r(t-3) + u(t-4)$.

*Ecuaciones.*
Cada rampa $\pm r(t - t_0)$ cambia la pendiente en $\pm 1$ a partir de $t_0$, y cada escalón $\pm u(t - t_0)$ produce un salto de $\pm 1$ en $t_0$.
Los instantes de cambio son 0, 1, 2, 3 y 4.

*Solución.*
Tramo por tramo, sumando los términos ya iniciados:

$$
i(t) =
\begin{cases}
0, & t < 0 \\
t, & 0 < t < 1 \\
1, & 1 < t < 2 \\
2 - t, & 2 < t < 3 \\
-1, & 3 < t < 4 \\
0, & t > 4
\end{cases}
$$

Entre 0 y 1 sube con pendiente 1; en 1 la rampa negativa la deja constante en 1; en 2 salta a 0 y empieza a bajar con pendiente $-1$; en 3 queda constante en $-1$, y en 4 sube de un salto a 0.

*Verificación.*
Se evalúa la expresión original en un punto de cada tramo: en $t = 0.5$, 0.5; en $t = 1.5$, $1.5 - 0.5 = 1$; en $t = 2.5$, $2.5 - 1.5 - 1 - 0.5 = -0.5 = 2 - 2.5$; en $t = 3.5$, $3.5 - 2.5 - 1 - 1.5 + 0.5 = -1$; en $t = 5$, $5 - 4 - 1 - 3 + 2 + 1 = 0$.
