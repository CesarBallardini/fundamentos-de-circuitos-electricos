*Planteo.*
En la figura 9.87, entre los terminales hay tres ramas en paralelo: el resistor de 50 Ω en serie con el capacitor de 2 µF, el inductor de 10 mH en serie con el resistor de 80 Ω, y el resistor de 100 Ω.
Se pide la impedancia total a 2 kHz.

*Ecuaciones.*
A 2 kHz, $\omega = 2\pi \cdot 2000 = 12\,566.4\,\text{rad/s}$:

$$
\frac{1}{j\omega C} = \frac{1}{j \cdot 12\,566.4 \cdot 2 \times 10^{-6}} = -j39.7887\,\Omega,
\qquad
j\omega L = j \cdot 12\,566.4 \cdot 0.01 = j125.664\,\Omega
$$

$$
\mathbf{Y} = \frac{1}{50 - j39.7887} + \frac{1}{80 + j125.664} + \frac{1}{100},
\qquad
\mathbf{Z} = \frac{1}{\mathbf{Y}}
$$

*Solución.*

$$
\frac{1}{50 - j39.7887} = 12.2455 + j9.74463\,\text{mS},
\qquad
\frac{1}{80 + j125.664} = 3.60501 - j5.66273\,\text{mS},
\qquad
\frac{1}{100} = 10\,\text{mS}
$$

$$
\mathbf{Y} = 25.8505 + j4.08190 = 26.1708\angle 8.97317^\circ\,\text{mS}
$$

$$
\mathbf{Z} = \frac{1}{26.1708 \times 10^{-3}\angle 8.97317^\circ} = 38.2106\angle -8.97317^\circ = 37.7429 - j5.95978\,\Omega
$$

La susceptancia de la rama capacitiva supera a la de la inductiva y el conjunto queda levemente capacitivo.

*Verificación.*
Balance de potencia media con 1 V de tensión entre los terminales: la entrada absorbe $\tfrac{1}{2}\operatorname{Re}\,\mathbf{Y} = 12.9252\,\text{mW}$.
Los resistores absorben $\tfrac{1}{2}(50 \cdot 0.0156496^2 + 80 \cdot 0.00671287^2 + 100 \cdot 0.01^2) = 6.12273 + 1.80250 + 5 = 12.9252\,\text{mW}$, donde 0.0156496 A y 0.00671287 A son los módulos de las corrientes de las dos primeras ramas.
La netlist de la caja simula la red a 2 kHz con una fuente de prueba de 1 A y da la misma impedancia.
