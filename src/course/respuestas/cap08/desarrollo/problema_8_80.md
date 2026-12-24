*Planteo.*
En el esquema, un *RLC* en serie con el resistor de 50 kΩ modela un sistema mecánico.
Se piden $L$ y $C$ para que la respuesta sea sobreamortiguada, con constantes de tiempo de 0.1 ms y 0.5 ms.

*Ecuaciones.*
La respuesta sobreamortiguada es $A_1e^{s_1t} + A_2e^{s_2t}$, con cada constante de tiempo $\tau = -1/s$.
Las raíces de $s^2 + (R/L)s + 1/(LC) = 0$ cumplen

$$
s_1 + s_2 = -\frac{R}{L},
\qquad
s_1s_2 = \frac{1}{LC}
$$

*Solución.*
Las raíces son $s_1 = -1/0.1\,\text{ms} = -10\,000\,\text{s}^{-1}$ y $s_2 = -1/0.5\,\text{ms} = -2000\,\text{s}^{-1}$:

$$
L = \frac{R}{-(s_1 + s_2)} = \frac{50\,000}{12\,000} = 4.166667\,\text{H}
$$

$$
C = \frac{1}{s_1s_2L} = \frac{1}{2 \times 10^{7} \cdot 4.166667} = 12\,\text{nF}
$$

*Verificación.*
Con estos valores, $\alpha = R/(2L) = 6000\,\text{s}^{-1}$ y $\omega_0 = 1/\sqrt{LC} = \sqrt{2 \times 10^7} = 4472.14\,\text{rad/s}$: $\alpha > \omega_0$, sobreamortiguado, y las raíces $-6000 \pm \sqrt{3.6 \times 10^7 - 2 \times 10^7} = -6000 \pm 4000$ son $-2000$ y $-10\,000\,\text{s}^{-1}$.
