*Planteo.*
Se piden dos integrales sobre todo el eje: a) de $4t^2\,\delta(t-1)$; b) de $4t^2 \cos(2\pi t)\,\delta(t-0.5)$.

*Ecuaciones.*
Propiedad de selección del impulso:

$$
\int_{-\infty}^{\infty} f(t)\,\delta(t - a)\,dt = f(a)
$$

*Solución.*

$$
\text{a)}\quad 4 \cdot 1^2 = 4,
\qquad
\text{b)}\quad 4 \cdot 0.5^2 \cdot \cos(2\pi \cdot 0.5) = 1 \cdot \cos\pi = -1
$$

*Verificación.*
Se reemplaza el impulso por un pulso rectangular de ancho $\varepsilon = 0.01$ y altura $1/\varepsilon$, centrado en el instante del impulso.
En a), la integral es $\tfrac{1}{\varepsilon}\int_{1-\varepsilon/2}^{1+\varepsilon/2} 4t^2\,dt = 4(1 + \varepsilon^2/12) = 4.00003$, que tiende a 4.
En b), la misma integral numérica da $-0.99987$, que tiende a $-1$.
