*Planteo.*
En la figura 9.54, la fuente $5\cos 2000t\,\text{V}$ entrega $i_s$ por el resistor de 2 Ω hasta un nodo del que bajan el capacitor de 50 µF y la rama serie del inductor de 2 mH con el resistor de 20 Ω.
Se pide la corriente de estado estable $i_s(t)$.

*Ecuaciones.*
Con $\omega = 2000\,\text{rad/s}$, las impedancias valen

$$
\mathbf{Z}_C = \frac{1}{j\omega C} = \frac{1}{j \cdot 2000 \cdot 50 \times 10^{-6}} = -j10\,\Omega,
\qquad
\mathbf{Z}_L = j\omega L = j \cdot 2000 \cdot 2 \times 10^{-3} = j4\,\Omega
$$

La fuente ve el resistor de 2 Ω en serie con el paralelo del capacitor y la rama $20 + j4\,\Omega$:

$$
\mathbf{Z} = 2 + (-j10) \parallel (20 + j4),
\qquad
\mathbf{I}_s = \frac{5\angle 0^\circ}{\mathbf{Z}}
$$

*Solución.*

$$
(-j10) \parallel (20 + j4) = \frac{-j10\,(20 + j4)}{20 - j6} = 4.58716 - j8.62385\,\Omega
$$

$$
\mathbf{Z} = 6.58716 - j8.62385 = 10.8518\angle -52.6263^\circ\,\Omega
$$

$$
\mathbf{I}_s = \frac{5}{10.8518\angle -52.6263^\circ} = 0.460753\angle 52.6263^\circ\,\text{A},
\qquad
i_s(t) = 0.4608\cos(2000t + 52.63^\circ)\,\text{A}
$$

La carga es capacitiva, así que la corriente se adelanta a la tensión de la fuente.

*Verificación.*
Balance de potencia media: la fuente entrega $\tfrac{1}{2} \cdot 5 \cdot 0.460753\cos 52.6263^\circ = 0.699205\,\text{W}$.
La tensión del nodo es $\mathbf{V} = \mathbf{I}_s(4.58716 - j8.62385) = 4.50061\angle -9.36449^\circ\,\text{V}$, y por la rama de 20 Ω circula $\mathbf{V}/(20 + j4) = 0.220661\angle -20.6744^\circ\,\text{A}$.
Los resistores absorben $\tfrac{1}{2} \cdot 2 \cdot 0.460753^2 + \tfrac{1}{2} \cdot 20 \cdot 0.220661^2 = 0.212294 + 0.486912 = 0.699205\,\text{W}$, lo mismo.
La netlist de la caja simula el circuito a 2000 rad/s y da el mismo fasor $\mathbf{I}_s$.
