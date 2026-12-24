*Planteo.*
En la figura 10.54, la fuente $25\cos(4 \times 10^3 t)\,\text{V}$ ($+$ arriba) entrega $i_o$ por el resistor de 2 kΩ hasta el nodo $A$, del que baja el inductor de 0.25 H; de $A$ sale el capacitor de 2 µF hacia el nodo $B$, donde una fuente controlada de $10i_o$ ($+$ arriba) fija la tensión.
Se pide $i_o$.

*Ecuaciones.*
Con $\omega = 4000\,\text{rad/s}$, el inductor vale $j4000 \cdot 0.25 = j1000\,\Omega$ y el capacitor $1/(j4000 \cdot 2 \times 10^{-6}) = -j125\,\Omega$.
Con $\mathbf{V}_B = 10\mathbf{I}_o$, la LCK en $A$ es

$$
\mathbf{I}_o = \frac{25 - \mathbf{V}_A}{2000} = \frac{\mathbf{V}_A}{j1000} + \frac{\mathbf{V}_A - 10\mathbf{I}_o}{-j125}
$$

*Solución.*
La admitancia de las dos ramas de $A$ es $-j0.001 + j0.008 = j0.007\,\text{S}$, y $10/(-j125) = j0.08$; la LCK queda $\mathbf{I}_o(1 + j0.08) = j0.007\,\mathbf{V}_A$.
Al sustituir $\mathbf{V}_A = 25 - 2000\,\mathbf{I}_o$:

$$
\mathbf{I}_o\,(1 + j0.08 + j14) = j0.175
\quad\Rightarrow\quad
\mathbf{I}_o = \frac{j0.175}{1 + j14.08}
$$

$$
\mathbf{I}_o = 12.3666 + j0.878309\,\text{mA} = 12.3977\angle 4.06248^\circ\,\text{mA},
\qquad
i_o(t) = 12.4\cos(4000t + 4.062^\circ)\,\text{mA}
$$

con $\mathbf{V}_A = 25 - 2000\,\mathbf{I}_o = 0.266805 - j1.75662\,\text{V}$.

*Verificación.*
Balance de potencia compleja ($\tfrac{1}{2}\mathbf{V}\mathbf{I}^*$, valores pico).
La fuente independiente entrega $\tfrac{1}{2} \cdot 25\,\mathbf{I}_o^* = 0.154582 - j0.0109789\,\text{VA}$.
El resistor absorbe $\tfrac{1}{2} \cdot 2000 \cdot 0.0123977^2 = 0.153704\,\text{W}$; la fuente controlada, recorrida de $+$ a $-$ por la corriente del capacitor $\mathbf{I}_C = 14.1232 + j1.14511\,\text{mA}$, absorbe $\tfrac{1}{2}\,\mathbf{V}_B\mathbf{I}_C^* = 0.000878309 - j0.0000087831\,\text{VA}$; el inductor, $j0.00157845\,\text{var}$, y el capacitor, $-j0.0125485\,\text{var}$.
Las partes reales suman 0.154582 W y las imaginarias $-0.0109789\,\text{var}$, como entrega la fuente.
La netlist de la caja simula el circuito a 4000 rad/s y da el mismo fasor.
