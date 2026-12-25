*Planteo.*
Un filtro pasabanda RLC en serie (esquema propio) tiene la bobina de 25 mH y el capacitor de 0.4 µF en serie, con la salida $v_o$ en el resistor de 10 Ω.
Se piden la banda de frecuencias que deja pasar, entre las frecuencias de media potencia, y el factor de calidad.

*Ecuaciones.*
Para el RLC en serie,

$$
\omega_0 = \frac{1}{\sqrt{LC}},
\qquad
B = \frac{R}{L},
\qquad
Q = \frac{\omega_0}{B},
\qquad
\omega_{1,2} = \mp\frac{B}{2} + \sqrt{\omega_0^2 + \left(\frac{B}{2}\right)^2}
$$

*Solución.*

$$
\omega_0 = \frac{1}{\sqrt{0.025 \cdot 0.4 \times 10^{-6}}} = 10^4\,\text{rad/s},
\qquad
B = \frac{10}{0.025} = 400\,\text{rad/s},
\qquad
Q = \frac{10^4}{400} = 25
$$

$$
\omega_1 = -200 + \sqrt{10^8 + 200^2} = 9802.00\,\text{rad/s},
\qquad
\omega_2 = 200 + \sqrt{10^8 + 200^2} = 10202.0\,\text{rad/s}
$$

En hertz, el filtro deja pasar de $f_1 = 1560.04\,\text{Hz}$ a $f_2 = 1623.70\,\text{Hz}$.

*Verificación.*
Por otra fórmula, $Q = \dfrac{1}{R}\sqrt{\dfrac{L}{C}} = \dfrac{\sqrt{0.025/(0.4 \times 10^{-6})}}{10} = \dfrac{250}{10} = 25$.
Las frecuencias halladas cumplen $\omega_2 - \omega_1 = 400\,\text{rad/s} = B$ y $\sqrt{\omega_1\omega_2} = 10^4\,\text{rad/s} = \omega_0$.
Con $Q = 25$ vale la aproximación de $Q$ alto, $\omega_0 \mp B/2 = 9800$ y 10200 rad/s, a 2 rad/s de los valores exactos.
La netlist de la caja simula el circuito y da los mismos $\omega_1$, $\omega_2$, $f_1$, $f_2$ y $Q$.
