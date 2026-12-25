*Planteo.*
En el circuito tanque de la figura 14.79, la fuente de corriente $I_o\cos\omega t$ alimenta dos ramas en paralelo: la bobina de 40 mH en serie con el resistor de 50 Ω (su resistencia), y el capacitor de 1 µF.
Se pide la frecuencia de resonancia: aquella en que la admitancia vista por la fuente es real.

*Ecuaciones.*

$$
\mathbf{Y} = j\omega C + \frac{1}{R + j\omega L} = j\omega C + \frac{R - j\omega L}{R^2 + \omega^2 L^2}
$$

La parte imaginaria se anula cuando $\omega C = \omega L/(R^2 + \omega^2 L^2)$, es decir $R^2 + \omega^2 L^2 = L/C$:

$$
\omega_0^2 = \frac{1}{LC} - \frac{R^2}{L^2}
$$

*Solución.*

$$
\omega_0^2 = \frac{1}{0.04 \cdot 10^{-6}} - \left(\frac{50}{0.04}\right)^2 = 2.5 \times 10^7 - 1.5625 \times 10^6 = 2.34375 \times 10^7
$$

$$
\omega_0 = 4841.23\,\text{rad/s},
\qquad
f_0 = \frac{\omega_0}{2\pi} = 770.506\,\text{Hz}
$$

En la resonancia queda la parte real, $R/(R^2 + \omega_0^2 L^2) = R/(L/C)$, y la impedancia es

$$
\mathbf{Z}(\omega_0) = \frac{L}{RC} = \frac{0.04}{50 \cdot 10^{-6}} = 800\,\Omega
$$

*Verificación.*
Caso límite: sin la resistencia de la bobina la resonancia sería $1/\sqrt{LC} = 5000\,\text{rad/s}$; los 50 Ω la bajan a 4841.23 rad/s.
Con $\omega_0$ hallada, $R^2 + \omega_0^2 L^2 = 2500 + 2.34375 \times 10^7 \cdot 0.0016 = 40000\,\Omega^2 = L/C$, la condición de partida.
El máximo de $|\mathbf{Z}|$ está a una frecuencia algo mayor (problema 14.91).
El apéndice G imprime 19.89 nF, 164.45 µH, 552.9 krad/s, 25.13 krad/s y 22: es la respuesta del problema 14.40.
La netlist de la caja barre la frecuencia y da los mismos $\omega_0$, $f_0$ y $\mathbf{Z}(\omega_0)$.
