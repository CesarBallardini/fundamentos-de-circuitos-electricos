*Planteo.*
En la figura 10.116, la fuente $\mathbf{V}_s$ ($+$ arriba) entrega $\mathbf{I}_s$ por el resistor $R_1$ al nodo $M$; de $M$ salen el resistor $R_2$ hasta el nodo $P$ y el capacitor $C_1$ hasta la salida $\mathbf{V}_o$.
De $P$ baja el capacitor $C_2$ a la referencia, y $P$ es la entrada no inversora de un seguidor de tensión, así que $\mathbf{V}_o = \mathbf{V}_P$.
Se pide $\mathbf{Z}_{en} = \mathbf{V}_s/\mathbf{I}_s$ con $R_1 = 10\,\text{k}\Omega$, $R_2 = 20\,\text{k}\Omega$, $C_1 = 10\,\text{nF}$, $C_2 = 20\,\text{nF}$ y $\omega = 5000\,\text{rad/s}$.

*Ecuaciones.*
Las reactancias son $1/(j5000 \cdot 10^{-8}) = -j20\,\text{k}\Omega$ para $C_1$ y $-j10\,\text{k}\Omega$ para $C_2$.
Con $\mathbf{V}_s = 1\,\text{V}$, la LCK en $P$ (la entrada no toma corriente) y en $M$:

$$
\frac{\mathbf{V}_M - \mathbf{V}_o}{R_2} = \frac{\mathbf{V}_o}{-j10\,\text{k}},
\qquad
\frac{1 - \mathbf{V}_M}{R_1} = (\mathbf{V}_M - \mathbf{V}_o)\left(\frac{1}{R_2} + \frac{1}{-j20\,\text{k}}\right)
$$

*Solución.*
La primera da $\mathbf{V}_M = \mathbf{V}_o(1 + R_2/(-j10\,\text{k})) = (1 + j2)\mathbf{V}_o$, así que $\mathbf{V}_M - \mathbf{V}_o = j2\,\mathbf{V}_o$.
Con $1/R_2 + 1/(-j20\,\text{k}) = (5 + j5) \times 10^{-5}\,\text{S}$, la segunda queda $(1 - (1 + j2)\mathbf{V}_o)/10^4 = j2\,\mathbf{V}_o(5 + j5) \times 10^{-5}$, de donde $\mathbf{V}_o = -j0.333333\,\text{V}$ y $\mathbf{V}_M = 0.666667 - j0.333333\,\text{V}$.

$$
\mathbf{I}_s = \frac{1 - \mathbf{V}_M}{R_1} = \frac{0.333333 + j0.333333}{10^4} = 0.0333333 + j0.0333333\,\text{mA}
$$

$$
\mathbf{Z}_{en} = \frac{1}{\mathbf{I}_s} = 15 - j15\,\text{k}\Omega = 21.2132\angle -45^\circ\,\text{k}\Omega
$$

*Verificación.*
La corriente que sale de $M$ por $R_2$ y $C_1$, $(\mathbf{V}_M - \mathbf{V}_o)(5 + j5) \times 10^{-5} = 0.666667\,(5 + j5) \times 10^{-5}\,\text{A} = 0.0333333 + j0.0333333\,\text{mA}$, es la misma $\mathbf{I}_s$; y $R_1 + \mathbf{V}_M/\mathbf{I}_s = 10 + (5 - j15) = 15 - j15\,\text{k}\Omega$.
La netlist de la caja simula el circuito con una fuente de 1 V.
