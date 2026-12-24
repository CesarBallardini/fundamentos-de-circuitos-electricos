*Planteo.*
Se pide $i(t)$ en a) $2\,di/dt + 3i = 4\cos(2t - 45^\circ)$ y b) $10\int i\,dt + di/dt + 6i = 5\cos(5t + 22^\circ)$, en estado estable.

*Ecuaciones.*
Con fasores, $d/dt \to j\omega$ e $\int dt \to 1/(j\omega)$:

$$
\text{a)}\ \mathbf{I}(3 + j4) = 4\angle -45^\circ,
\qquad
\text{b)}\ \mathbf{I}\left(\frac{10}{j5} + j5 + 6\right) = \mathbf{I}(6 + j3) = 5\angle 22^\circ
$$

*Solución.*
a) $3 + j4 = 5\angle 53.1301^\circ$, así que $\mathbf{I} = 0.8\angle -98.1301^\circ$:

$$
i(t) = 0.8\cos(2t - 98.13^\circ)\,\text{A}
$$

b) $6 + j3 = 6.70820\angle 26.5651^\circ$, así que $\mathbf{I} = 0.745356\angle -4.56505^\circ$:

$$
i(t) = 0.7454\cos(5t - 4.565^\circ)\,\text{A}
$$

*Verificación.*
Sustitución en el tiempo, con $i = A\cos x$.
a) $x = 2t + \phi$: $2\,di/dt + 3i = -4A\operatorname{sen} x + 3A\cos x = 5A\cos(x + 53.1301^\circ)$; con $A = 0.8$ y $\phi = -98.1301^\circ$ queda $4\cos(2t - 45^\circ)$.
b) $x = 5t + \phi$: $10\int i\,dt = 2A\operatorname{sen} x$, $di/dt = -5A\operatorname{sen} x$ y $6i = 6A\cos x$; la suma, $6A\cos x - 3A\operatorname{sen} x = 6.70820A\cos(x + 26.5651^\circ)$, con $A = 0.745356$ y $\phi = -4.56505^\circ$ es $5\cos(5t + 22^\circ)$.
