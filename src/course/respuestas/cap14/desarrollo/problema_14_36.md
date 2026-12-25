*Planteo.*
Se espera que un circuito resonante RLC en paralelo (esquema propio) tenga una admitancia de 25 mS en la mitad de la banda, $Q = 80$ y $\omega_0 = 200\,\text{krad/s}$.
Se entiende «la mitad de la banda» como la frecuencia de resonancia, donde la admitancia es real.
Se piden $R$, $L$, $C$, el ancho de banda y las frecuencias de media potencia.

*Ecuaciones.*
En la resonancia las susceptancias de $L$ y $C$ se cancelan y queda $\mathbf{Y} = 1/R$; además,

$$
Q = \omega_0 RC,
\qquad
\omega_0 = \frac{1}{\sqrt{LC}},
\qquad
B = \frac{\omega_0}{Q},
\qquad
\omega_{1,2} = \mp\frac{B}{2} + \sqrt{\omega_0^2 + \left(\frac{B}{2}\right)^2}
$$

*Solución.*

$$
R = \frac{1}{0.025} = 40\,\Omega,
\qquad
C = \frac{Q}{\omega_0 R} = \frac{80}{2 \times 10^5 \cdot 40} = 10\,\mu\text{F},
\qquad
L = \frac{1}{\omega_0^2 C} = \frac{1}{4 \times 10^{10} \cdot 10^{-5}} = 2.5\,\mu\text{H}
$$

$$
B = \frac{2 \times 10^5}{80} = 2500\,\text{rad/s}
$$

Con $\sqrt{(2 \times 10^5)^2 + 1250^2} = 200003.906\,\text{rad/s}$, $\omega_1 = 198753.906\,\text{rad/s}$ y $\omega_2 = 201253.906\,\text{rad/s}$.

*Verificación.*
Por otras fórmulas: $B = 1/(RC) = 1/(40 \cdot 10^{-5}) = 2500\,\text{rad/s}$ y $Q = R/(\omega_0 L) = 40/0.5 = 80$; $\omega_2 - \omega_1 = 2500\,\text{rad/s}$.
La netlist de la caja simula el circuito con los valores hallados y da los mismos $B$, $\omega_1$ y $\omega_2$.
