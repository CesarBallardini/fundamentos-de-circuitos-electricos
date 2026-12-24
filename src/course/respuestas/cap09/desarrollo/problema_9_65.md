*Planteo.*
En la figura 9.72, la fuente de $120\angle 10^\circ\,\text{V}$ entrega $\mathbf{I}$ por el resistor de 2 Ω hasta dos ramas en paralelo: el resistor de 4 Ω en serie con la reactancia de $-j6\,\Omega$, y el resistor de 3 Ω en serie con la reactancia de $j4\,\Omega$.
Se piden $\mathbf{Z}_T$ e $\mathbf{I}$.

*Ecuaciones.*

$$
\mathbf{Z}_T = 2 + (4 - j6) \parallel (3 + j4),
\qquad
\mathbf{I} = \frac{120\angle 10^\circ}{\mathbf{Z}_T}
$$

*Solución.*

$$
(4 - j6) \parallel (3 + j4) = \frac{(4 - j6)(3 + j4)}{7 - j2} = \frac{36 - j2}{7 - j2} = 4.83019 + j1.09434\,\Omega
$$

$$
\mathbf{Z}_T = 6.83019 + j1.09434 = 6.91730\angle 9.10262^\circ\,\Omega
$$

$$
\mathbf{I} = \frac{120\angle 10^\circ}{6.91730\angle 9.10262^\circ} = 17.3478\angle 0.897378^\circ = 17.3457 + j0.271694\,\text{A}
$$

*Verificación.*
La tensión del paralelo es $\mathbf{V} = \mathbf{I}(4.83019 + j1.09434) = 85.9168\angle 13.6629^\circ\,\text{V}$; las ramas llevan $\mathbf{V}/(4 - j6) = 4.08031 + j11.1941\,\text{A}$ y $\mathbf{V}/(3 + j4) = 13.2654 - j10.9224\,\text{A}$, que suman $\mathbf{I}$.
Balance de potencia media: la fuente entrega $\tfrac{1}{2} \cdot 120 \cdot 17.3478\cos(10^\circ - 0.897378^\circ) = 1027.76\,\text{W}$, y los resistores absorben $\tfrac{1}{2}(2 \cdot 17.3478^2 + 4 \cdot 11.9145^2 + 3 \cdot 17.1834^2) = 1027.76\,\text{W}$.
La netlist de la caja simula el circuito a 1 rad/s y da los mismos $\mathbf{Z}_T$ e $\mathbf{I}$.
