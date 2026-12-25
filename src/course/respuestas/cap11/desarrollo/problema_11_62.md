*Planteo.*
En la figura 11.81, la fuente $\mathbf{V}_s$ alimenta, por un primer tramo de línea de $0.2 + j0.04\,\Omega$, una carga de 10 W con fp 0.9 atrasado; de allí, un segundo tramo de $0.3 + j0.15\,\Omega$ llega a una carga de 15 W con fp 0.8 adelantado, cuya tensión es $120\,\text{V}$ rms.
Se pide $\mathbf{V}_s$, con la tensión de la carga del extremo como referencia de fase, $\mathbf{V}_2 = 120\angle 0^\circ\,\text{V}$.
Las cargas se dan por su potencia: se avanza desde el extremo hacia la fuente, calculando cada corriente con $\mathbf{I} = (\mathbf{S}/\mathbf{V})^*$.

*Ecuaciones.*

$$
\mathbf{I}_2 = \left(\frac{\mathbf{S}_2}{\mathbf{V}_2}\right)^*,
\quad
\mathbf{V}_1 = \mathbf{V}_2 + \mathbf{I}_2(0.3 + j0.15),
\quad
\mathbf{I}_1 = \left(\frac{\mathbf{S}_1}{\mathbf{V}_1}\right)^*,
\quad
\mathbf{V}_s = \mathbf{V}_1 + (\mathbf{I}_1 + \mathbf{I}_2)(0.2 + j0.04)
$$

con $\mathbf{S}_2 = 15 - j15\tan(\cos^{-1}0.8) = 15 - j11.25\,\text{VA}$ y $\mathbf{S}_1 = 10 + j10\tan(\cos^{-1}0.9) = 10 + j4.84322\,\text{VA}$.

*Solución.*

$$
\mathbf{I}_2 = \frac{15 + j11.25}{120} = 0.125 + j0.09375\,\text{A},
\qquad
\mathbf{V}_1 = 120.0234 + j0.046875\,\text{V}
$$

$$
\mathbf{I}_1 = \left(\frac{10 + j4.84322}{120.0234 + j0.046875}\right)^* = 0.0833328 - j0.0403197\,\text{A},
\qquad
\mathbf{I}_1 + \mathbf{I}_2 = 0.208333 + j0.0534303\,\text{A}
$$

$$
\mathbf{V}_s = 120.063 + j0.0658944 = 120.063\angle 0.0314457^\circ\,\text{V}\ \text{rms}
$$

Las potencias son tan chicas frente a la tensión que la caída en la línea es de apenas 63 mV.

*Verificación.*
Conservación de la potencia compleja: la fuente entrega $\mathbf{V}_s(\mathbf{I}_1 + \mathbf{I}_2)^* = 25.0166 - j6.40127\,\text{VA}$.
Las cargas absorben $\mathbf{S}_1 + \mathbf{S}_2 = 25 - j6.40678\,\text{VA}$; el primer tramo, $0.215075^2(0.2 + j0.04) = 0.00925147 + j0.00185029\,\text{VA}$, y el segundo, $0.15625^2(0.3 + j0.15) = 0.00732422 + j0.00366211\,\text{VA}$.
La suma, $25.0166 - j6.40127\,\text{VA}$, es lo que entrega la fuente.
