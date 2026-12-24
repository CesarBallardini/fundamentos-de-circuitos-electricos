*Planteo.*
En el esquema, un *RLC* en paralelo con el resistor de 200 Ω modela el oscilograma; la tensión $v$ del resistor debe ser subamortiguada, con frecuencia amortiguada de 4 kHz y una envolvente de constante de tiempo 0.25 s.
Se piden $L$ y $C$.

*Ecuaciones.*
La respuesta subamortiguada es $e^{-\alpha t}(A\cos\omega_d t + B\sin\omega_d t)$: la envolvente $e^{-\alpha t}$ tiene constante de tiempo $1/\alpha$.
En el *RLC* en paralelo,

$$
\alpha = \frac{1}{2RC},
\qquad
\omega_0^2 = \frac{1}{LC} = \alpha^2 + \omega_d^2
$$

*Solución.*
$\alpha = 1/0.25 = 4\,\text{s}^{-1}$ y $\omega_d = 2\pi \cdot 4000 = 25\,132.741229\,\text{rad/s}$:

$$
C = \frac{1}{2R\alpha} = \frac{1}{2 \cdot 200 \cdot 4} = 625\,\mu\text{F}
$$

$$
L = \frac{1}{(\omega_d^2 + \alpha^2)C} = \frac{1}{(6.316547 \times 10^{8} + 16) \cdot 6.25 \times 10^{-4}} = 2.533030\,\mu\text{H}
$$

*Verificación.*
Con $L = 2.533030\,\mu\text{H}$ y $C = 625\,\mu\text{F}$, $1/\sqrt{LC} = 25\,132.7415\,\text{rad/s}$ y $\omega_d = \sqrt{1/(LC) - 16} = 25\,132.7412\,\text{rad/s}$, es decir, 4000.00 Hz.
La envolvente es $e^{-t/(2RC)} = e^{-4t}$, con constante de tiempo $2RC = 0.25\,\text{s}$.
