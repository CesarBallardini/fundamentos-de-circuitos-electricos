*Planteo.*
En la figura 10.133, el amplificador es un no inversor con 20 kΩ de la entrada inversora a la referencia y 80 kΩ hasta la salida: ganancia $1 + 80/20 = 5$.
La red de realimentación lleva la salida a la entrada no inversora por el inductor de 0.4 mH, el capacitor de 2 nF y el resistor $R$ en serie; de la entrada no inversora baja el resistor de 10 kΩ.
Se piden la frecuencia de oscilación y el valor de $R$ con el que la oscilación tiene lugar.
Errata del enunciado: pide el valor mínimo de R; 40 kΩ es el máximo para que oscile.

*Ecuaciones.*
La red de realimentación es un divisor:

$$
\beta = \frac{\mathbf{V}_+}{\mathbf{V}_o} = \frac{10\,\text{k}}{10\,\text{k} + R + j(\omega L - 1/\omega C)}
$$

La oscilación requiere desfase nulo en el lazo (el amplificador no invierte) y ganancia de lazo $5\beta \ge 1$.

*Solución.*
a) $\beta$ es real cuando $\omega L = 1/\omega C$:

$$
\omega_0 = \frac{1}{\sqrt{LC}} = \frac{1}{\sqrt{0.4 \times 10^{-3} \cdot 2 \times 10^{-9}}} = 1.11803 \times 10^6\,\text{rad/s},
\qquad
f_0 = \frac{\omega_0}{2\pi} = 177.941\,\text{kHz}
$$

b) En $\omega_0$, $\beta = 10\,\text{k}/(10\,\text{k} + R)$, y

$$
5\,\frac{10\,\text{k}}{10\,\text{k} + R} \ge 1 \quad\Rightarrow\quad R \le 40\,\text{k}\Omega
$$

El valor límite es 40 kΩ: con $R$ menor la ganancia de lazo supera 1 y la oscilación crece; con $R$ mayor no hay oscilación.

*Verificación.*
En $\omega_0$ las dos reactancias valen $447.214\,\Omega$ y se cancelan; con $R = 40\,\text{k}\Omega$, $\beta = 10/50 = 0.2$ y $5\beta = 1$ exactamente.
La netlist de la caja barre la frecuencia de la red con $R = 40\,\text{k}\Omega$ y mide $f_0$ donde la fase de la salida se anula.
