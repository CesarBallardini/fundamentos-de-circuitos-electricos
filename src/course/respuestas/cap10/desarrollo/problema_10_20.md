*Planteo.*
En la figura 10.69, la fuente $v_s(t) = V_m\operatorname{sen}\omega t$ alimenta, a través del resistor $R$, el paralelo del inductor $L$ y el capacitor $C$, sobre el que se mide $v_o(t)$ ($+$ arriba).
Con $v_o(t) = A\operatorname{sen}(\omega t + \phi)$, se piden las expresiones de $A$ y $\phi$.

*Ecuaciones.*
Como entrada y salida se escriben con seno, conviene tomar el seno como referencia: $\mathbf{V}_s = V_m\angle 0^\circ$ y $\mathbf{V}_o = A\angle\phi$.
El paralelo de $L$ y $C$ vale

$$
\mathbf{Z}_p = \frac{j\omega L \cdot \dfrac{1}{j\omega C}}{j\omega L + \dfrac{1}{j\omega C}} = \frac{j\omega L}{1 - \omega^2 LC}
$$

y el divisor de tensión da

$$
\frac{\mathbf{V}_o}{\mathbf{V}_s} = \frac{\mathbf{Z}_p}{R + \mathbf{Z}_p} = \frac{j\omega L}{R(1 - \omega^2 LC) + j\omega L}
$$

*Solución.*
El módulo y el ángulo del cociente dan $A/V_m$ y $\phi$:

$$
A = \frac{V_m\,\omega L}{\sqrt{R^2(1 - \omega^2 LC)^2 + \omega^2 L^2}},
\qquad
\phi = 90^\circ - \tan^{-1}\frac{\omega L}{R(1 - \omega^2 LC)}
$$

El numerador $j\omega L$ aporta los 90°, y el denominador resta su ángulo.
Si $1 - \omega^2 LC < 0$, la arcotangente se toma en el cuadrante correcto y $\phi$ queda entre $-90^\circ$ y $0^\circ$.

*Verificación.*
Casos límite: con $\omega \to 0$ el inductor es un corto, $A \to 0$ y $\phi \to 90^\circ$; en $\omega^2 = 1/LC$ el paralelo resuena, su impedancia es infinita y $A = V_m$, $\phi = 0^\circ$, como da la fórmula (denominador $\omega L$, arcotangente de $\pm\infty$).
Con datos supuestos $R = 1\,\Omega$, $L = 1\,\text{H}$, $C = 0.5\,\text{F}$ y $\omega = 1\,\text{rad/s}$: $\mathbf{Z}_p = j2\,\Omega$, el divisor da $j2/(1 + j2) = 0.894427\angle 26.5651^\circ$, y las fórmulas dan $A = V_m/\sqrt{0.25 + 1} = 0.894427\,V_m$ y $\phi = 90^\circ - \tan^{-1} 2 = 26.5651^\circ$.
Las unidades cierran: $\omega L$ y $R$ están en ohms, y $\omega^2 LC$ no tiene dimensión.
