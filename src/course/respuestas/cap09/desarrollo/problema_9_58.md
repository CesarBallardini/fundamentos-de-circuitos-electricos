*Planteo.*
En la figura 9.65, entre los terminales hay dos ramas en paralelo: el resistor de 400 Ω en serie con el capacitor de 2 µF, y el inductor de 100 mH en serie con el resistor de 1 kΩ.
Se pide la impedancia equivalente a $\omega = 10\,\text{krad/s}$.

*Ecuaciones.*

$$
\frac{1}{j\omega C} = \frac{1}{j \cdot 10^4 \cdot 2 \times 10^{-6}} = -j50\,\Omega,
\qquad
j\omega L = j \cdot 10^4 \cdot 0.1 = j1000\,\Omega
$$

$$
\mathbf{Z}_1 = 400 - j50\,\Omega,
\qquad
\mathbf{Z}_2 = 1000 + j1000\,\Omega,
\qquad
\mathbf{Z}_{\text{eq}} = \frac{\mathbf{Z}_1\mathbf{Z}_2}{\mathbf{Z}_1 + \mathbf{Z}_2}
$$

*Solución.*

$$
\mathbf{Z}_1\mathbf{Z}_2 = 450\,000 + j350\,000,
\qquad
\mathbf{Z}_1 + \mathbf{Z}_2 = 1400 + j950
$$

$$
\mathbf{Z}_{\text{eq}} = \frac{570\,088\angle 37.8750^\circ}{1691.89\angle 34.1597^\circ} = 336.953\angle 3.71529^\circ = 336.245 + j21.8341\,\Omega
$$

La rama capacitiva, de menor módulo, domina y el conjunto queda apenas inductivo.

*Verificación.*
Por admitancias: $1/\mathbf{Z}_1 = 2.46154 + j0.307692\,\text{mS}$ y $1/\mathbf{Z}_2 = 0.5 - j0.5\,\text{mS}$ suman $2.96154 - j0.192308\,\text{mS} = 2.96778\angle -3.71529^\circ\,\text{mS}$, cuya inversa es $336.953\angle 3.71529^\circ\,\Omega$.
El módulo queda por debajo del de cada rama (403.113 Ω y 1414.21 Ω), como corresponde a un paralelo.
La netlist de la caja inyecta 1 A a 10 krad/s y da la misma impedancia.
