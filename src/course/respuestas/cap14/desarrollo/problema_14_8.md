*Planteo.*
Se dan cuatro funciones $\mathbf{H}(\omega)$ y se piden su módulo en dB y su fase en $\omega = 1\,\text{rad/s}$.

*Ecuaciones.*
Se evalúa cada función en $j\omega = j1$ y se toma

$$
H_\text{dB} = 20\log_{10}|\mathbf{H}|,
\qquad
\phi = \angle \mathbf{H}
$$

*Solución.*
a) $\mathbf{H} = 0.05$, real y positiva: $20\log_{10} 0.05 = -26.0206\,\text{dB}$ y $0^\circ$.

b) $\mathbf{H} = 125$: $20\log_{10} 125 = 41.9382\,\text{dB}$ y $0^\circ$.

c) En $\omega = 1$:

$$
\mathbf{H} = \frac{j10}{2 + j1},
\qquad
|\mathbf{H}| = \frac{10}{\sqrt{5}} = 4.47214 \Rightarrow 13.0103\,\text{dB},
\qquad
\phi = 90^\circ - \arctan\tfrac{1}{2} = 63.4349^\circ
$$

d) Cada término por separado:

$$
\frac{3}{1 + j1} + \frac{6}{2 + j1} = (1.5 - j1.5) + (2.4 - j1.2) = 3.9 - j2.7
$$

$$
|\mathbf{H}| = \sqrt{3.9^2 + 2.7^2} = 4.74342 \Rightarrow 13.5218\,\text{dB},
\qquad
\phi = \arctan\frac{-2.7}{3.9} = -34.6952^\circ
$$

*Verificación.*
a) y b) por las potencias de 10: $0.05 = 1/20$ da $-20\log_{10} 20 = -26.0206\,\text{dB}$, y $125 = 1000/8$ da $60 - 18.0618 = 41.9382\,\text{dB}$.
d) con la suma reducida a una fracción, $\mathbf{H} = (12 + j9\omega)/\big((1 + j\omega)(2 + j\omega)\big)$; en $\omega = 1$ el denominador vale $1 + j3$, y $|\mathbf{H}| = 15/\sqrt{10} = 4.74342$ con $\phi = 36.8699^\circ - 71.5651^\circ = -34.6952^\circ$, lo mismo que término a término.
