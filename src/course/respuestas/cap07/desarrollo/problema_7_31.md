*Planteo.*
Se piden dos integrales sobre todo el eje: a) de $e^{-4t^2}\,\delta(t-2)$; b) de $5\delta(t) + e^{-t}\delta(t) + \cos(2\pi t)\,\delta(t)$.

*Ecuaciones.*
Propiedad de selección del impulso, y linealidad de la integral para separar los tres términos de b):

$$
\int_{-\infty}^{\infty} f(t)\,\delta(t - a)\,dt = f(a)
$$

*Solución.*
a) El impulso está en $t = 2$:

$$
e^{-4 \cdot 2^2} = e^{-16} = 1.1254 \times 10^{-7}
$$

b) Los tres impulsos están en $t = 0$:

$$
5 + e^{0} + \cos 0 = 5 + 1 + 1 = 7
$$

*Verificación.*
En b), los tres términos son $f(t)\,\delta(t)$ con $f = 5$, $e^{-t}$ y $\cos 2\pi t$; juntos son $(5 + e^{-t} + \cos 2\pi t)\,\delta(t)$, y la función entre paréntesis vale 7 en $t = 0$.
En a), con el impulso reemplazado por un pulso rectangular de ancho 0.01 y altura 100 centrado en 2, la integral numérica da $1.1265 \times 10^{-7}$, que tiende a $e^{-16}$ al angostar el pulso.
