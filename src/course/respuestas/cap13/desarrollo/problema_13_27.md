*Planteo.*
En la figura 13.96, la fuente $40\cos 20t\,\text{V}$ ($+$ arriba) fija el nodo superior $s$.
De $s$, el resistor de 8 Ω llega al nodo $p$, del que baja la bobina de 1 H (punto arriba); por arriba, el resistor de 10 Ω llega al nodo $r$, del que bajan la bobina de 2 H (punto arriba) y el resistor de 50 Ω.
Las bobinas están acopladas con $M = 0.5\,\text{H}$ y van a la línea inferior común; se pide la potencia promedio del resistor de 50 Ω.

*Ecuaciones.*
A $\omega = 20\,\text{rad/s}$: $j20\,\Omega$, $j40\,\Omega$ y $j\omega M = j10\,\Omega$; la fuente es $40\angle 0^\circ\,\text{V}$ (pico).
Las corrientes $\mathbf{I}_1$ e $\mathbf{I}_2$ que bajan por las bobinas entran por los puntos, así que las mutuas suman:

$$
\begin{aligned}
(40 - \mathbf{V}_p)/8 &= \mathbf{I}_1 \\
(40 - \mathbf{V}_r)/10 &= \mathbf{I}_2 + \mathbf{V}_r/50 \\
\mathbf{V}_p &= j20\,\mathbf{I}_1 + j10\,\mathbf{I}_2 \\
\mathbf{V}_r &= j10\,\mathbf{I}_1 + j40\,\mathbf{I}_2
\end{aligned}
$$

*Solución.*

$$
\mathbf{I}_1 = 0.635363 - j1.51177\,\text{A},
\qquad
\mathbf{I}_2 = -0.061307 - j0.468162\,\text{A},
\qquad
\mathbf{V}_r = 33.8442 + j3.90135 = 34.0683\angle 6.57568^\circ\,\text{V}
$$

$$
P_{50\,\Omega} = \frac{|\mathbf{V}_r|^2}{2 \cdot 50} = \frac{34.0683^2}{100} = 11.6065\,\text{W}
$$

*Verificación.*
Balance de potencia (pico): la fuente entrega $\mathbf{I}_1 + (40 - \mathbf{V}_r)/10 = 1.25094 - j1.90191\,\text{A}$, es decir, $\tfrac{1}{2} \cdot 40 \cdot (1.25094 + j1.90191) = 25.0188 + j38.0382\,\text{VA}$.
Los resistores disipan $\tfrac{1}{2} \cdot 8 \cdot 1.63986^2 + \tfrac{1}{2}|40 - \mathbf{V}_r|^2/10 + 11.6065 = 10.7566 + 2.65571 + 11.6065 = 25.0188\,\text{W}$.
La netlist de la caja simula el circuito y da la misma potencia.
La respuesta impresa en el apéndice G, 174.05 mW, no resulta del circuito: el nodo del resistor de 50 Ω queda en 34.07 V de pico.
