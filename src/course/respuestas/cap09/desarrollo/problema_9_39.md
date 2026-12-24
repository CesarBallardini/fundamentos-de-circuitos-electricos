*Planteo.*
En la figura 9.46, la fuente de $12\angle 0^\circ\,\text{V}$ entrega $\mathbf{I}$ por el resistor de 4 Ω y la reactancia de $j20\,\Omega$ hasta un nodo del que bajan el resistor de 16 Ω y la rama de $-j14\,\Omega$ en serie con $j25\,\Omega$.
Las impedancias ya están dadas para $\omega = 10\,\text{rad/s}$.
Se piden $\mathbf{Z}_{eq}$ vista por la fuente y la corriente $\mathbf{I}$.

*Ecuaciones.*
La rama de la derecha vale $-j14 + j25 = j11\,\Omega$, y

$$
\mathbf{Z}_{eq} = 4 + j20 + 16 \parallel j11,
\qquad
\mathbf{I} = \frac{12}{\mathbf{Z}_{eq}}
$$

*Solución.*
$16 \parallel j11 = j176/(16 + j11) = 9.06446\angle 55.4915^\circ = 5.13528 + j7.46950\,\Omega$, así que

$$
\mathbf{Z}_{eq} = 9.13528 + j27.4695 = 28.9487\angle 71.6049^\circ\,\Omega
$$

$$
\mathbf{I} = \frac{12}{28.9487\angle 71.6049^\circ} = 0.4145\angle -71.60^\circ\,\text{A}
$$

*Verificación.*
Balance de potencia media: la tensión del nodo es $\mathbf{I}(16 \parallel j11) = 3.75746\angle -16.1134^\circ\,\text{V}$; el resistor de 16 Ω absorbe $3.75746^2/32 = 0.441203\,\text{W}$ y el de 4 Ω $\tfrac{1}{2} \cdot 0.414527^2 \cdot 4 = 0.343665\,\text{W}$, en total $0.784868\,\text{W}$, lo mismo que entrega la fuente, $\tfrac{1}{2} \cdot 12 \cdot 0.130811 = 0.784868\,\text{W}$.
La netlist de la caja realiza las reactancias a 10 rad/s (2 H, 1/140 F y 2.5 H) y da las mismas $\mathbf{Z}_{eq}$ e $\mathbf{I}$.
