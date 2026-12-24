*Planteo.*
La ecuación de lazo de un circuito *RLC* es $di/dt + 2i + \int_{-\infty}^{t} i\,dt = \cos 2t$, con la integral nula en $t = -\infty$; se pide la corriente $i(t)$ de estado estable con fasores.

*Ecuaciones.*
Con $\omega = 2\,\text{rad/s}$, $d/dt \to j2$ e $\int dt \to 1/(j2)$:

$$
\mathbf{I}\left(j2 + 2 + \frac{1}{j2}\right) = 1\angle 0^\circ
\quad\Rightarrow\quad
\mathbf{I}(2 + j1.5) = 1
$$

*Solución.*
$2 + j1.5 = 2.5\angle 36.8699^\circ$, así que

$$
\mathbf{I} = 0.4\angle -36.87^\circ\,\text{A} = 0.32 - j0.24\,\text{A},
\qquad
i(t) = 0.4\cos(2t - 36.87^\circ)\,\text{A}
$$

La ecuación es la de un lazo con $R = 2\,\Omega$, $L = 1\,\text{H}$ y $C = 1\,\text{F}$, y $2 + j1.5\,\Omega$ es su impedancia a 2 rad/s.

*Verificación.*
Sustitución en el tiempo, con $i = A\cos x$ y $x = 2t + \phi$: $di/dt = -2A\operatorname{sen} x$, $2i = 2A\cos x$ e $\int i\,dt = 0.5A\operatorname{sen} x$.
La suma, $2A\cos x - 1.5A\operatorname{sen} x = 2.5A\cos(x + 36.8699^\circ)$, con $A = 0.4$ y $\phi = -36.8699^\circ$ es $\cos 2t$.
