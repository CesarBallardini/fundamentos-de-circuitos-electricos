*Planteo.*
En el esquema, el resistor de 10 kΩ, el inductor de 0.1 mH y el capacitor de 10 µF forman un lazo *RLC* en serie.
Se pide el tipo de amortiguamiento de su respuesta natural.

*Ecuaciones.*
En el *RLC* en serie, la ecuación característica es $s^2 + 2\alpha s + \omega_0^2 = 0$, con

$$
\alpha = \frac{R}{2L},
\qquad
\omega_0 = \frac{1}{\sqrt{LC}}
$$

y la respuesta es sobreamortiguada si $\alpha > \omega_0$, críticamente amortiguada si $\alpha = \omega_0$ y subamortiguada si $\alpha < \omega_0$.

*Solución.*

$$
\alpha = \frac{10^4}{2 \cdot 10^{-4}} = 5 \times 10^{7}\,\text{s}^{-1},
\qquad
\omega_0 = \frac{1}{\sqrt{10^{-4} \cdot 10^{-5}}} = \frac{1}{\sqrt{10^{-9}}} = 31\,622.78\,\text{rad/s}
$$

Como $\alpha > \omega_0$, la respuesta es sobreamortiguada.

*Verificación.*
Otro criterio: el amortiguamiento crítico pide $R = 2\sqrt{L/C} = 2\sqrt{10^{-4}/10^{-5}} = 6.325\,\Omega$, y los 10 kΩ son 1581 veces ese valor.
Las raíces son reales y distintas: $s_{1,2} = -\alpha \pm \sqrt{\alpha^2 - \omega_0^2}$ da $s_1 = -10.000001\,\text{s}^{-1}$ y $s_2 = -9.999999 \times 10^{7}\,\text{s}^{-1}$, cuyo producto es $\omega_0^2 = 10^9$.
