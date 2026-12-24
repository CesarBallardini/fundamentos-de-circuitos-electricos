*Planteo.*
En la figura 10.51, la fuente de $4\angle 0^\circ\,\text{V}$ ($+$ arriba) alimenta, a través del resistor de 2 Ω, un nodo superior del que bajan en paralelo la reactancia capacitiva de $-j5\,\Omega$ y la inductiva de $j4\,\Omega$; $\mathbf{V}_o$ es la tensión de ese nodo, con el $+$ arriba.
Se pide $\mathbf{V}_o$ con el análisis nodal.

*Ecuaciones.*
La LCK en el nodo superior, con la línea inferior como referencia:

$$
\frac{4 - \mathbf{V}_o}{2} = \frac{\mathbf{V}_o}{-j5} + \frac{\mathbf{V}_o}{j4}
$$

*Solución.*
$1/(-j5) = j0.2\,\text{S}$ y $1/(j4) = -j0.25\,\text{S}$; al pasar los términos en $\mathbf{V}_o$ a la derecha,

$$
2 = \mathbf{V}_o\,(0.5 + j0.2 - j0.25) = \mathbf{V}_o\,(0.5 - j0.05)
$$

$$
\mathbf{V}_o = \frac{2}{0.5 - j0.05} = 3.9604 + j0.39604 = 3.98015\angle 5.71059^\circ\,\text{V}
$$

*Verificación.*
Divisor de tensión: el paralelo vale $(-j5)(j4)/(-j5 + j4) = 20/(-j1) = j20\,\Omega$, y $4 \cdot j20/(2 + j20) = 3.98015\angle 5.71059^\circ\,\text{V}$.
Balance de potencia: la corriente del resistor es $(4 - \mathbf{V}_o)/2 = 0.019802 - j0.19802\,\text{A}$; la fuente entrega $\tfrac{1}{2} \cdot 4 \cdot 0.019802 = 0.039604\,\text{W}$ y el resistor disipa $\tfrac{1}{2} \cdot 2 \cdot 0.199007^2 = 0.039604\,\text{W}$.
El problema 10.24 resuelve el mismo circuito por mallas, y la netlist de la caja da el mismo fasor.
