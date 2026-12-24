*Planteo.*
En el esquema, el resistor de 1 kΩ, el inductor de 1 H y el capacitor de 10 nF forman un lazo *RLC* en serie.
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
\alpha = \frac{1000}{2 \cdot 1} = 500\,\text{s}^{-1},
\qquad
\omega_0 = \frac{1}{\sqrt{1 \cdot 10^{-8}}} = 10^{4}\,\text{rad/s}
$$

Como $\alpha < \omega_0$, la respuesta es subamortiguada, con $\omega_d = \sqrt{10^8 - 500^2} = 9987.49\,\text{rad/s}$.

*Verificación.*
Otro criterio: el amortiguamiento crítico pide $R = 2\sqrt{L/C} = 2\sqrt{1/10^{-8}} = 20\,\text{k}\Omega$, y 1 kΩ es menor.
Las raíces de $s^2 + 1000s + 10^8 = 0$ son $-500 \pm j9987.49$, complejas conjugadas.
