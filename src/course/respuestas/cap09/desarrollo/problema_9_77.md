*Planteo.*
En la figura 9.81, la entrada $\mathbf{V}_i$ se aplica al resistor de 5 Ω en serie con el capacitor de 20 nF, y la salida $\mathbf{V}_o$ se toma sobre el capacitor.
Se piden a) el desfase entre salida y entrada a 2 MHz y b) la frecuencia con la que el desfase es de $45^\circ$.

*Ecuaciones.*
Un divisor de tensión da la transferencia:

$$
\frac{\mathbf{V}_o}{\mathbf{V}_i} = \frac{1/(j\omega C)}{R + 1/(j\omega C)} = \frac{1}{1 + j\omega RC},
\qquad
\phi = -\arctan(\omega RC)
$$

La salida se atrasa siempre respecto de la entrada, entre $0^\circ$ y $90^\circ$.

*Solución.*
a) A 2 MHz, $\omega = 2\pi \cdot 2 \times 10^6 = 1.25664 \times 10^7\,\text{rad/s}$ y $\omega RC = 1.25664 \times 10^7 \cdot 5 \cdot 20 \times 10^{-9} = 1.25664$:

$$
\phi = -\arctan 1.25664 = -51.4881^\circ
$$

La salida se atrasa $51.49^\circ$ respecto de la entrada.

b) El desfase es de $45^\circ$ (de atraso) cuando $\omega RC = 1$:

$$
f = \frac{1}{2\pi RC} = \frac{1}{2\pi \cdot 5 \cdot 20 \times 10^{-9}} = 1.59155 \times 10^6\,\text{Hz} = 1.592\,\text{MHz}
$$

*Verificación.*
En a), la transferencia es $1/(1 + j1.25664) = 0.387727 - j0.487232 = 0.622677\angle -51.4881^\circ$, con el mismo ángulo.
En b), a 1.59155 MHz la reactancia del capacitor vale $1/(\omega C) = 5\,\Omega$, igual al resistor, y el cociente es $1/(1 + j1) = 0.707107\angle -45^\circ$.
Como 2 MHz está por encima de esa frecuencia, el atraso de a) supera los $45^\circ$, como resultó.
La netlist de la caja simula el circuito a 2 MHz con $\mathbf{V}_i = 1\,\text{V}$ y lee la fase de la salida: $-51.4881^\circ$.
