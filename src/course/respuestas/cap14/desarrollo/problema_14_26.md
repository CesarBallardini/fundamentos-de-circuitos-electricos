*Planteo.*
Una bobina real, de 3 Ω y 100 mH, está en serie con un capacitor de 50 pF, un resistor de 6 Ω y un generador de 110 V rms de frecuencia variable (esquema propio).
Se piden $\omega_0$, $Q$ y $B$ del circuito RLC en serie que resulta.

*Ecuaciones.*
La resistencia de la bobina y la de 6 Ω están en serie: $R = 3 + 6 = 9\,\Omega$, con $L = 0.1\,\text{H}$ y $C = 50\,\text{pF}$.
Para el RLC en serie:

$$
\omega_0 = \frac{1}{\sqrt{LC}},
\qquad
Q = \frac{\omega_0 L}{R},
\qquad
B = \frac{R}{L}
$$

*Solución.*

$$
\omega_0 = \frac{1}{\sqrt{0.1 \cdot 50 \times 10^{-12}}} = 447214\,\text{rad/s},
\qquad
Q = \frac{447214 \cdot 0.1}{9} = 4969.04,
\qquad
B = \frac{9}{0.1} = 90\,\text{rad/s}
$$

La tensión del generador no interviene: en la resonancia sólo fija la corriente, $110/9 = 12.2222\,\text{A}$ rms.

*Verificación.*
$B = \omega_0/Q = 447214/4969.04 = 90\,\text{rad/s}$, el valor de $R/L$.
Las frecuencias de media potencia, $\omega_{1,2} = \mp B/2 + \sqrt{\omega_0^2 + (B/2)^2}$, son 447168.6 y 447258.6 rad/s, cuya diferencia es $B$.
La netlist de la caja barre la frecuencia alrededor de $\omega_0$ y da los mismos $\omega_0$, $Q$ y $B$: la resonancia donde la corriente queda en fase con la fuente, y las frecuencias de media potencia donde cae a $1/\sqrt{2}$ de su máximo.
