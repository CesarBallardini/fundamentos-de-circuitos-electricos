*Planteo.*
En la figura 11.41, la fuente $\mathbf{V}_s = 10\angle 30^\circ\,\text{V}$ rms ($+$ arriba) está en la entrada no inversora del amplificador operacional.
La realimentación, 10 kΩ en serie con $j6\,\text{k}\Omega$, une la salida con la entrada inversora, y de esta baja a la referencia la rama de 2 kΩ en serie con $j4\,\text{k}\Omega$; de la salida baja la carga, 20 kΩ en serie con $-j12\,\text{k}\Omega$.
Se pide la potencia promedio del resistor de 20 kΩ; como el fasor es eficaz, $P = \operatorname{Re}(\mathbf{V}\mathbf{I}^*)$, sin el factor $\tfrac{1}{2}$.

*Ecuaciones.*
Con el amplificador ideal, la entrada inversora queda en $\mathbf{V}_s$ y no toma corriente, así que la ganancia del no inversor es

$$
\mathbf{V}_o = \mathbf{V}_s\left(1 + \frac{\mathbf{Z}_f}{\mathbf{Z}_1}\right),
\qquad
\frac{\mathbf{Z}_f}{\mathbf{Z}_1} = \frac{10 + j6}{2 + j4} = 2.2 - j1.4
$$

La carga no cambia $\mathbf{V}_o$ (la salida es una fuente ideal), y su corriente es $\mathbf{I}_L = \mathbf{V}_o/(20 - j12)\,\text{k}\Omega$.

*Solución.*

$$
\mathbf{V}_o = 10\angle 30^\circ \cdot (3.2 - j1.4) = 34.7128 + j3.87564 = 34.9285\angle 6.37062^\circ\,\text{V rms}
$$

$$
\mathbf{I}_L = \frac{34.9285\angle 6.37062^\circ}{23.3238\angle -30.9638^\circ\,\text{k}\Omega} = 1.49755\angle 37.3344^\circ\,\text{mA rms}
$$

$$
P_{20\,\text{k}\Omega} = |\mathbf{I}_L|^2 \cdot 20\,\text{k}\Omega = (1.49755 \times 10^{-3})^2 \cdot 20 \times 10^3 = 44.8529\,\text{mW}
$$

*Verificación.*
Otra forma: la potencia compleja de la carga es $|\mathbf{V}_o|^2/\mathbf{Z}_L^* = 34.9285^2/(20 + j12)\,\text{k}\Omega = 44.8529 - j26.9118\,\text{mVA}$, cuya parte real es la misma potencia, y cuya parte reactiva es la del capacitor, $-|\mathbf{I}_L|^2 \cdot 12\,\text{k}\Omega$.
La netlist de la caja modela el amplificador con una ganancia de $10^9$ y da el mismo $\mathbf{V}_o$ y la misma potencia.
