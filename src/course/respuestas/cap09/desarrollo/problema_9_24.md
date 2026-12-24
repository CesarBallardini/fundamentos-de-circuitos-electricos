*Planteo.*
Se pide $v(t)$ en dos ecuaciones integrodiferenciales: a) $v + \int v\,dt = 10\cos t$ y b) $dv/dt + 5v + 4\int v\,dt = 20\operatorname{sen}(4t + 10^\circ)$.
Se busca la respuesta de estado estable, sin transitorio ni constantes de integración.

*Ecuaciones.*
Con fasores, $d/dt \to j\omega$ e $\int dt \to 1/(j\omega)$:

$$
\text{a)}\ \mathbf{V}\left(1 + \frac{1}{j1}\right) = 10,
\qquad
\text{b)}\ \mathbf{V}\left(j4 + 5 + \frac{4}{j4}\right) = 20\angle -80^\circ
$$

donde $20\operatorname{sen}(4t + 10^\circ) = 20\cos(4t - 80^\circ)$.

*Solución.*
a) $1 - j = 1.41421\angle -45^\circ$, así que $\mathbf{V} = 10/(1 - j) = 5 + j5 = 7.07107\angle 45^\circ$:

$$
v(t) = 7.071\cos(t + 45^\circ)\,\text{V}
$$

b) $j4 + 5 - j1 = 5 + j3 = 5.83095\angle 30.9638^\circ$, así que $\mathbf{V} = 20\angle -80^\circ/5.83095\angle 30.9638^\circ = 3.42997\angle -110.964^\circ$:

$$
v(t) = 3.43\cos(4t - 111^\circ)\,\text{V}
$$

*Verificación.*
Sustitución en el tiempo.
a) Con $v = 7.07107\cos(t + 45^\circ)$, $\int v\,dt = 7.07107\operatorname{sen}(t + 45^\circ)$, y la suma es $7.07107\sqrt{2}\cos(t + 45^\circ - 45^\circ) = 10\cos t$.
b) Con $v = A\cos x$ y $x = 4t + \phi$: $dv/dt = -4A\operatorname{sen} x$ y $4\int v\,dt = A\operatorname{sen} x$, así que el primer miembro es $5A\cos x - 3A\operatorname{sen} x = 5.83095A\cos(x + 30.9638^\circ)$; con $A = 3.42997$ y $\phi = -110.964^\circ$ es $20\cos(4t - 80^\circ)$, el segundo miembro.
