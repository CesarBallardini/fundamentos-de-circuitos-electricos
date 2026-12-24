*Planteo.*
Se piden los fasores de a) $-10\cos(4t + 75^\circ)$, b) $5\operatorname{sen}(20t - 10^\circ)$ y c) $4\cos 2t + 3\operatorname{sen} 2t$, con referencia coseno.

*Ecuaciones.*
Cada señal se escribe como $A_m\cos(\omega t + \phi)$ con $A_m > 0$, cuyo fasor es $A_m\angle\phi$, usando $-\cos x = \cos(x - 180^\circ)$ y $\operatorname{sen} x = \cos(x - 90^\circ)$.
Para una suma de coseno y seno de la misma frecuencia, $A\cos\omega t + B\operatorname{sen}\omega t \leftrightarrow A - jB$.

*Solución.*
a) $-10\cos(4t + 75^\circ) = 10\cos(4t - 105^\circ)$: fasor $10\angle -105^\circ$.

b) $5\operatorname{sen}(20t - 10^\circ) = 5\cos(20t - 100^\circ)$: fasor $5\angle -100^\circ$.

c) $4\cos 2t \leftrightarrow 4$ y $3\operatorname{sen} 2t \leftrightarrow -j3$, así que el fasor es $4 - j3 = 5\angle -36.87^\circ$.

*Verificación.*
Con $x(t) = \operatorname{Re}\{\mathbf{X}e^{j\omega t}\}$, en $t = 0$ la señal vale $\operatorname{Re}\,\mathbf{X}$ y su derivada $-\omega\operatorname{Im}\mathbf{X}$.
a) $\mathbf{X} = -2.58819 - j9.65926$: $-10\cos 75^\circ = -2.58819$ y la derivada, $40\operatorname{sen} 75^\circ = 38.6370 = 4 \cdot 9.65926$.
b) $\mathbf{X} = -0.868241 - j4.92404$: $5\operatorname{sen}(-10^\circ) = -0.868241$ y la derivada, $100\cos(-10^\circ) = 98.4808 = 20 \cdot 4.92404$.
c) $5\cos(2t - 36.87^\circ)$ vale $4$ en $t = 0$, y su derivada, $-10\operatorname{sen}(-36.87^\circ) = 6$, es la de la señal original, $2 \cdot 3$.
