*Planteo.*
En la figura 14.83, entre los bornes, donde se mide $\mathbf{Z}_\text{en}$, están en paralelo el resistor de 1 Ω, la bobina de 20 mH y la rama del capacitor de 9 µF (arriba) en serie con el resistor de 0.1 Ω.
Se piden a) la frecuencia de resonancia $\omega_0$ y b) $\mathbf{Z}_\text{en}(\omega_0)$.

*Ecuaciones.*
El resistor de 1 Ω sólo agrega conductancia; la parte imaginaria de la admitancia es la del circuito del problema 14.38, con $R = 0.1\,\Omega$:

$$
\mathbf{Y} = 1 + \frac{1}{j\omega L} + \frac{1}{R - j/(\omega C)},
\qquad
\operatorname{Im}\mathbf{Y} = 0 \iff R^2 + \frac{1}{\omega^2 C^2} = \frac{L}{C}
\iff \omega_0 = \frac{1}{\sqrt{LC - R^2C^2}}
$$

*Solución.*
a) Con $LC = 1.8 \times 10^{-7}\,\text{s}^2$ y $R^2C^2 = 8.1 \times 10^{-13}\,\text{s}^2$:

$$
\omega_0 = \frac{1}{\sqrt{1.8 \times 10^{-7} - 8.1 \times 10^{-13}}} = 2357.03\,\text{rad/s}
$$

b) En $\omega_0$ la parte real de la rama del capacitor es $R/(R^2 + 1/(\omega_0^2 C^2)) = R/(L/C) = 0.1/2222.22 = 4.5 \times 10^{-5}\,\text{S}$:

$$
\mathbf{Z}_\text{en}(\omega_0) = \frac{1}{1 + 4.5 \times 10^{-5}} = 0.999955\,\Omega
$$

apenas menos de 1 Ω: la rama del capacitor casi no consume.

*Verificación.*
En $\omega_0$, $1/(\omega_0 C) = 47.1403\,\Omega$, y $0.1^2 + 47.1403^2 = 2222.22\,\Omega^2 = L/C = 0.02/(9 \times 10^{-6})$, la condición de resonancia.
Caso límite: sin el resistor de 0.1 Ω la resonancia sería $1/\sqrt{LC} = 2357.02\,\text{rad/s}$; el resistor la corre muy poco porque $R^2 \ll L/C$.
La netlist de la caja barre la frecuencia y da los mismos $\omega_0$ y $\mathbf{Z}_\text{en}(\omega_0)$.
