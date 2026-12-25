*Planteo.*
En la figura 12.56, una fuente en estrella ($\mathbf{V}_a$, $\mathbf{V}_b$, $\mathbf{V}_c$ con el neutro $n$) alimenta una estrella de $\mathbf{Z}_L = 30\angle 45^\circ\,\Omega$ por fase, con el neutro $N$ unido a $n$ por un conductor.
La tensión de línea vale 208 V eficaces; se pide la potencia promedio que recibe la carga.

*Ecuaciones.*
Con la carga balanceada, el neutro no lleva corriente y cada fase recibe la tensión de fase $V_p = V_L/\sqrt{3}$:

$$
P = 3\,\frac{V_p^2}{|\mathbf{Z}_L|}\cos\theta = \frac{V_L^2\cos\theta}{|\mathbf{Z}_L|}, \qquad \theta = 45^\circ
$$

*Solución.*
$V_p = 208/\sqrt{3} = 120.089\,\text{V}$ y la corriente de cada fase es $120.089/30 = 4.00296\,\text{A}$:

$$
P = \frac{208^2 \cos 45^\circ}{30} = 1019.74\,\text{W}
$$

*Verificación.*
En la parte resistiva de la carga: $3 \cdot 4.00296^2 \cdot 30\cos 45^\circ = 3 \cdot 16.0237 \cdot 21.2132 = 1019.74\,\text{W}$.
Con las magnitudes de línea: $\sqrt{3}\,V_LI_L\cos\theta = \sqrt{3} \cdot 208 \cdot 4.00296 \cdot 0.707107 = 1019.74\,\text{W}$.
La netlist de la caja simula las tres fases con el neutro.
