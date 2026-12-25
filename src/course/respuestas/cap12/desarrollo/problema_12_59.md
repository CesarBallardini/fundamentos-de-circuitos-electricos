*Planteo.*
En la figura 12.65, una fuente en estrella balanceada de secuencia abc con $\mathbf{V}_{an} = 100\angle 0^\circ\,\text{V}$, a 60 Hz, alimenta sin neutro una estrella desbalanceada: un capacitor de 0.2 mF en la fase A, un resistor de $40\,\Omega$ en la B y una bobina de 10 mH en la C.
Se piden las tensiones de la carga $\mathbf{V}_{AN}$, $\mathbf{V}_{BN}$ y $\mathbf{V}_{CN}$.
Errata del enunciado: la rama C se dibuja como bobina y se rotula 10 mF; se toma 10 mH, y al final se da también el resultado con 10 mF.

*Ecuaciones.*
Con $\omega = 2\pi \cdot 60 = 376.991\,\text{rad/s}$, las impedancias son $\mathbf{Z}_A = 1/(j\omega C) = -j13.2629\,\Omega$, $\mathbf{Z}_B = 40\,\Omega$ y $\mathbf{Z}_C = j\omega L = j3.76991\,\Omega$.
El centro $N$ de la carga flota; el teorema de Millman da su tensión respecto de $n$, y cada tensión de la carga es la de su fase menos esa:

$$
\mathbf{V}_{Nn} = \frac{\sum \mathbf{V}_{xn}/\mathbf{Z}_X}{\sum 1/\mathbf{Z}_X}, \qquad \mathbf{V}_{AN} = \mathbf{V}_{an} - \mathbf{V}_{Nn}, \text{ etc.}
$$

*Solución.*
El numerador vale $21.722 + j18.6377\,\text{A}$ y el denominador $0.025 - j0.18986\,\text{S}$:

$$
\mathbf{V}_{Nn} = -81.6839 + j125.167 = 149.462\angle 123.129^\circ\,\text{V}
$$

$$
\mathbf{V}_{AN} = 181.684 - j125.167 = 220.626\angle -34.5639^\circ\,\text{V}
$$

$$
\mathbf{V}_{BN} = 31.6839 - j211.769 = 214.126\angle -81.4908^\circ\,\text{V}, \qquad \mathbf{V}_{CN} = 31.6839 - j38.5641 = 49.9105\angle -50.5938^\circ\,\text{V}
$$

Dos tensiones de la carga superan a la de fase de la fuente, porque el neutro de la carga queda corrido 149.462 V respecto del de la fuente.
Con un capacitor de 10 mF en la rama C, los módulos serían 170.781, 171.529 y 2.48552 V.

*Verificación.*
Corrientes de rama: $\mathbf{V}_{AN}/\mathbf{Z}_A = 16.6348\angle 55.4361^\circ$, $\mathbf{V}_{BN}/40 = 5.35316\angle -81.4908^\circ$ y $\mathbf{V}_{CN}/\mathbf{Z}_C = 13.2392\angle -140.594^\circ\,\text{A}$, que suman cero, como exige la LCK en $N$.
Balance de potencia: las fuentes entregan $1146.25 - j3009.29\,\text{VA}$; el resistor disipa $5.35316^2 \cdot 40 = 1146.25\,\text{W}$ y los elementos reactivos suman $-16.6348^2 \cdot 13.2629 + 13.2392^2 \cdot 3.76991 = -3009.29\,\text{var}$.
La netlist de la caja simula la estrella a 60 Hz.
