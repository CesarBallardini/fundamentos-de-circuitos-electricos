*Planteo.*
Se piden, simplificadas, a) $f(t) = 5\cos(2t + 15^\circ) - 4\operatorname{sen}(2t - 30^\circ)$, b) $g(t) = 8\operatorname{sen} t + 4\cos(t + 50^\circ)$ y c) $h(t) = \int_0^t (10\cos 40\tau + 50\operatorname{sen} 40\tau)\,d\tau$.

*Ecuaciones.*
Las sumas se hacen con fasores, con $\operatorname{sen} x = \cos(x - 90^\circ)$.
Para c), una integral de estado estable divide el fasor por $j\omega$; como la integral parte de $\tau = 0$, se suma además la constante que hace $h(0) = 0$.

*Solución.*
a) $5\angle 15^\circ = 4.82963 + j1.29410$ y $-4\operatorname{sen}(2t - 30^\circ) \leftrightarrow -4\angle -120^\circ = 4\angle 60^\circ = 2 + j3.46410$; la suma es $6.82963 + j4.75820 = 8.32372\angle 34.8649^\circ$:

$$
f(t) = 8.324\cos(2t + 34.86^\circ)
$$

b) $8\operatorname{sen} t \leftrightarrow -j8$ y $4\angle 50^\circ = 2.57115 + j3.06418$; la suma es $2.57115 - j4.93582 = 5.56535\angle -62.4843^\circ$:

$$
g(t) = 5.565\cos(t - 62.48^\circ)
$$

c) El integrando tiene el fasor $10 - j50$; dividido por $j40$ da $-1.25 - j0.25 = 1.27475\angle -168.690^\circ$, es decir, $-1.25\cos 40t + 0.25\operatorname{sen} 40t$.
Esa parte vale $-1.25$ en $t = 0$, así que la constante es $1.25$:

$$
h(t) = 1.25 + 1.275\cos(40t - 168.7^\circ) = 1.25 - 1.25\cos 40t + 0.25\operatorname{sen} 40t
$$

La respuesta impresa en el apéndice G, $8.324\cos(30t + 34.86^\circ)$ en a) y $1.2748\cos(40t - 168.69^\circ)$ en c), escribe $30t$ por $2t$ y omite la constante, sin la cual $h(0) = -1.25$.

*Verificación.*
c) Integrando término a término desde 0: $\int_0^t 10\cos 40\tau\,d\tau = 0.25\operatorname{sen} 40t$ y $\int_0^t 50\operatorname{sen} 40\tau\,d\tau = 1.25(1 - \cos 40t)$, que suman lo mismo.
a) En $t = 0$, $5\cos 15^\circ - 4\operatorname{sen}(-30^\circ) = 4.82963 + 2 = 6.82963$, y $8.32372\cos 34.8649^\circ = 6.82963$.
b) En $t = 0$, $g(0) = 4\cos 50^\circ = 2.57115$, y $5.56535\cos(-62.4843^\circ) = 2.57115$; la derivada, $8 - 4\operatorname{sen} 50^\circ = 4.93582$, coincide con $-\operatorname{Im}$ del fasor.
