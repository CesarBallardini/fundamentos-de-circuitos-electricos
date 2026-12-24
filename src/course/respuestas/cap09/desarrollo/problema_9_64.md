*Planteo.*
En la figura 9.71, la fuente de $30\angle 90^\circ\,\text{V}$ entrega $\mathbf{I}$ por el resistor de 4 Ω hasta un nodo del que bajan la reactancia de $-j10\,\Omega$ y la rama del resistor de 6 Ω en serie con la reactancia de $j8\,\Omega$.
Se piden la impedancia $\mathbf{Z}_T$ que ve la fuente y la corriente $\mathbf{I}$.

*Ecuaciones.*

$$
\mathbf{Z}_T = 4 + (-j10) \parallel (6 + j8),
\qquad
\mathbf{I} = \frac{30\angle 90^\circ}{\mathbf{Z}_T}
$$

*Solución.*

$$
(-j10) \parallel (6 + j8) = \frac{-j10\,(6 + j8)}{6 - j2} = \frac{80 - j60}{6 - j2} = 15 - j5\,\Omega
$$

$$
\mathbf{Z}_T = 19 - j5 = 19.6469\angle -14.7436^\circ\,\Omega
$$

$$
\mathbf{I} = \frac{30\angle 90^\circ}{19.6469\angle -14.7436^\circ} = 1.52696\angle 104.744^\circ = -0.388601 + j1.47668\,\text{A}
$$

*Verificación.*
La tensión del nodo es $\mathbf{V} = \mathbf{I}(15 - j5) = 1.5544 + j24.0933\,\text{V}$, y la rama de 6 Ω lleva $\mathbf{V}/(6 + j8) = 2.41434\angle 33.1785^\circ\,\text{A}$.
Balance de potencia media: la fuente entrega $\tfrac{1}{2} \cdot 30 \cdot 1.52696\cos(90^\circ - 104.744^\circ) = 22.1503\,\text{W}$, y los resistores absorben $\tfrac{1}{2} \cdot 4 \cdot 1.52696^2 + \tfrac{1}{2} \cdot 6 \cdot 2.41434^2 = 4.66321 + 17.4870 = 22.1503\,\text{W}$.
La netlist de la caja simula el circuito a 1 rad/s y da $\mathbf{I}$ y $\mathbf{Z}_T = \mathbf{V}_s/\mathbf{I}$.
