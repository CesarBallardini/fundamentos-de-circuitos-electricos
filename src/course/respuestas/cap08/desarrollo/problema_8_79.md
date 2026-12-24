*Planteo.*
En el esquema, la carga es el resistor de 12 Ω en paralelo con el inductor de 250 mH, y se le agrega en paralelo el capacitor $C$.
Se pide $C$ para que la red sea críticamente amortiguada.

*Ecuaciones.*
Con el capacitor, la red es un *RLC* en paralelo:

$$
\alpha = \frac{1}{2RC},
\qquad
\omega_0 = \frac{1}{\sqrt{LC}}
$$

El amortiguamiento crítico pide $\alpha = \omega_0$:

$$
\frac{1}{4R^2C^2} = \frac{1}{LC}
\quad\Rightarrow\quad
C = \frac{L}{4R^2}
$$

*Solución.*

$$
C = \frac{0.25}{4 \cdot 12^2} = \frac{0.25}{576} = 434.027778\,\mu\text{F}
$$

La frecuencia de 60 Hz de la red no interviene: el tipo de amortiguamiento depende sólo de $R$, $L$ y $C$.

*Verificación.*
Con $C = 434.027778\,\mu\text{F}$, $\alpha = 1/(2 \cdot 12 \cdot 434.027778 \times 10^{-6}) = 96\,\text{s}^{-1}$ y $\omega_0 = 1/\sqrt{0.25 \cdot 434.027778 \times 10^{-6}} = 96\,\text{rad/s}$, iguales.
