*Planteo.*
En el tanque de la figura 14.79, la fuente $I_o\cos\omega t$ alimenta la bobina de 40 mH en serie con el resistor de 50 Ω y, en paralelo, el capacitor de 1 µF.
Se pide la respuesta en frecuencia de la tensión del capacitor y la frecuencia de resonancia.

*Ecuaciones.*
La tensión del capacitor por unidad de corriente es la impedancia del tanque:

$$
\frac{\mathbf{V}}{\mathbf{I}_o} = \frac{(R + sL)/(sC)}{R + sL + 1/(sC)} = \frac{R + sL}{s^2LC + sRC + 1}
$$

*Solución.*

$$
\frac{\mathbf{V}}{\mathbf{I}_o}(s) = \frac{10^6 s + 1.25 \times 10^9}{s^2 + 1250s + 2.5 \times 10^7}\,\Omega
$$

La resonancia, donde la impedancia es real (fase nula), está en

$$
\omega_0 = \sqrt{\frac{1}{LC} - \frac{R^2}{L^2}} = \sqrt{2.5 \times 10^7 - 1250^2} = 4841.23\,\text{rad/s}
$$

Con $Q \approx 4$ el máximo de $|\mathbf{V}|$ no coincide con la fase nula: hallado numéricamente, está en $\omega = 4995.40\,\text{rad/s}$ (795.042 Hz) y vale $|\mathbf{V}/\mathbf{I}_o| = 824.643\,\Omega$.

*Verificación.*
En $\omega_0$ la impedancia vale $L/(RC) = 0.04/(50 \cdot 10^{-6}) = 800\,\Omega$, real, como da la fórmula evaluada allí; el máximo, 824.643 Ω, la supera, y está cerca de $1/\sqrt{LC} = 5000\,\text{rad/s}$, donde $|\mathbf{V}/\mathbf{I}_o| = 824.621\,\Omega$.
Casos límite: en cd la bobina es un cortocircuito y queda el resistor de 50 Ω; a frecuencia muy alta el capacitor pone el tanque en cortocircuito y la tensión tiende a 0.
La netlist de la caja barre la frecuencia y da la misma fase nula y el mismo máximo.
