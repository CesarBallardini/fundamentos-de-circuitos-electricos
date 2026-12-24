*Planteo.*
En el esquema, el resistor de 20 Ω, el inductor de 0.6 H y el capacitor $C$ forman un lazo *RLC* en serie.
Se pide qué valores de $C$ hacen la respuesta sobreamortiguada, críticamente amortiguada y subamortiguada.

*Ecuaciones.*
En el *RLC* en serie,

$$
\alpha = \frac{R}{2L} = \frac{20}{1.2} = 16.666667\,\text{s}^{-1},
\qquad
\omega_0 = \frac{1}{\sqrt{LC}}
$$

$\alpha$ no depende de $C$, y $\omega_0$ baja cuando $C$ sube.
El amortiguamiento crítico, $\alpha = \omega_0$, da

$$
\frac{R}{2L} = \frac{1}{\sqrt{LC}}
\quad\Rightarrow\quad
C = \frac{4L}{R^2}
$$

*Solución.*

$$
C = \frac{4 \cdot 0.6}{20^2} = 6\,\text{mF}
$$

a) Sobreamortiguado ($\omega_0 < \alpha$): $C > 6\,\text{mF}$.

b) Críticamente amortiguado: $C = 6\,\text{mF}$.

c) Subamortiguado ($\omega_0 > \alpha$): $C < 6\,\text{mF}$.

*Verificación.*
Con $C = 6\,\text{mF}$, $\omega_0 = 1/\sqrt{0.6 \cdot 0.006} = 1/0.06 = 16.666667\,\text{rad/s} = \alpha$.
Con $C = 10\,\text{mF}$, $\omega_0 = 12.909944\,\text{rad/s} < \alpha$ (sobreamortiguado), y con $C = 1\,\text{mF}$, $\omega_0 = 40.824829\,\text{rad/s} > \alpha$ (subamortiguado), como dicen a) y c).
