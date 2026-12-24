*Planteo.*
La ecuación de nodo de un circuito *RLC* en paralelo es $dv/dt + 50v + 100\int v\,dt = 110\cos(377t - 10^\circ)$, con la integral nula en $t = -\infty$; se pide $v(t)$ de estado estable con fasores.

*Ecuaciones.*
Con $\omega = 377\,\text{rad/s}$, $d/dt \to j377$ e $\int dt \to 1/(j377)$, y $100/(j377) = -j0.265252$:

$$
\mathbf{V}(j377 + 50 - j0.265252) = 110\angle -10^\circ
\quad\Rightarrow\quad
\mathbf{V}(50 + j376.735) = 110\angle -10^\circ
$$

*Solución.*
$50 + j376.735 = 380.038\angle 82.4399^\circ$, así que

$$
\mathbf{V} = \frac{110\angle -10^\circ}{380.038\angle 82.4399^\circ} = 0.2894\angle -92.44^\circ\,\text{V},
\qquad
v(t) = 0.2894\cos(377t - 92.44^\circ)\,\text{V}
$$

*Verificación.*
Sustitución en el tiempo, con $v = A\cos x$ y $x = 377t + \phi$: $dv/dt = -377A\operatorname{sen} x$, $50v = 50A\cos x$ y $100\int v\,dt = 0.265252A\operatorname{sen} x$.
La suma, $50A\cos x - 376.735A\operatorname{sen} x = 380.038A\cos(x + 82.4399^\circ)$, con $A = 0.289445$ y $\phi = -92.4399^\circ$ da $110.000\cos(377t - 10^\circ)$.
