*Planteo.*
Un reactor de 8 mH lleva la corriente $i(t) = 5\operatorname{sen}^2(\pi t)\,\text{mA}$ para $t > 0$.
Se piden la potencia que recibe y la energía que almacena en $t = 0.5\,\text{s}$.

*Ecuaciones.*
Con la convención pasiva,

$$
v = L\,\frac{di}{dt},
\qquad
p = v\,i,
\qquad
w = \tfrac{1}{2}Li^2
$$

*Solución.*
La derivada es $di/dt = 5 \cdot 2\operatorname{sen}(\pi t)\cos(\pi t) \cdot \pi = 5\pi\operatorname{sen}(2\pi t)\,\text{mA/s}$, así que

$$
v = 8 \times 10^{-3} \cdot 5\pi \times 10^{-3}\operatorname{sen}(2\pi t) = 40\pi\operatorname{sen}(2\pi t)\,\mu\text{V}
$$

$$
p = v\,i = 0.2\pi\operatorname{sen}(2\pi t)\operatorname{sen}^2(\pi t)\,\mu\text{W}
$$

En $t = 0.5\,\text{s}$, $\operatorname{sen}(\pi) = 0$ y la corriente es máxima, $i = 5\,\text{mA}$:

$$
p(0.5\,\text{s}) = 0\,\text{W},
\qquad
w(0.5\,\text{s}) = \tfrac{1}{2} \cdot 8 \times 10^{-3} \cdot \left(5 \times 10^{-3}\right)^2 = 10^{-7}\,\text{J} = 100\,\text{nJ}
$$

*Verificación.*
La energía es la integral de la potencia desde $t = 0$, donde $i = 0$:

$$
\int_0^{0.5} 0.2\pi\operatorname{sen}(2\pi t)\operatorname{sen}^2(\pi t)\,dt = 0.2\pi \int_0^{0.5} 2\operatorname{sen}^3(\pi t)\cos(\pi t)\,dt = 0.2\pi \cdot \frac{1}{2\pi} = 0.1\,\mu\text{J}
$$

que son los mismos 100 nJ; la potencia nula en 0.5 s corresponde al máximo de la energía.
