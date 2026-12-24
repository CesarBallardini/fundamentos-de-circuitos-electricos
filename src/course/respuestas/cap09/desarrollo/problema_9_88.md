*Planteo.*
En la figura 9.88, una fuente de 250 Hz alimenta en serie una reactancia de $-j20\,\Omega$, una de $j30\,\Omega$, el resistor de 120 Ω y otra reactancia de $-j20\,\Omega$; las reactancias están dadas a 250 Hz.
Se piden a) la impedancia del circuito y b) la impedancia si la frecuencia baja a la mitad.

*Ecuaciones.*
En serie las impedancias se suman.
Al cambiar la frecuencia, la reactancia inductiva $\omega L$ es proporcional a $\omega$ y la capacitiva $1/(\omega C)$, inversamente proporcional: a la mitad de la frecuencia la primera se reduce a la mitad y la segunda se duplica; el resistor no cambia.

*Solución.*
a)

$$
\mathbf{Z} = -j20 + j30 + 120 - j20 = 120 - j10 = 120.416\angle -4.76364^\circ\,\Omega
$$

b) A 125 Hz, cada $-j20\,\Omega$ pasa a $-j40\,\Omega$ y la $j30\,\Omega$ pasa a $j15\,\Omega$:

$$
\mathbf{Z} = -j40 + j15 + 120 - j40 = 120 - j65 = 136.473\angle -28.4429^\circ\,\Omega
$$

Al bajar la frecuencia el circuito se vuelve más capacitivo.

*Verificación.*
Con los elementos físicos: a 250 Hz, $\omega = 1570.80\,\text{rad/s}$, cada capacitor vale $C = 1/(20\omega) = 31.8310\,\mu\text{F}$ y el inductor $L = 30/\omega = 19.0986\,\text{mH}$.
A 125 Hz, $\omega = 785.398\,\text{rad/s}$: $1/(\omega C) = 40\,\Omega$ y $\omega L = 15\,\Omega$, los valores usados en b).
La netlist de la caja construye esos elementos, simula a 250 Hz con una fuente de prueba de 1 A y da la impedancia de a).
