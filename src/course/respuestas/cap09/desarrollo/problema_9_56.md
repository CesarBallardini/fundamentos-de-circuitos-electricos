*Planteo.*
En la figura 9.63, entre los terminales de entrada están en serie el resistor de 12 Ω, el capacitor de 50 µF y el paralelo del inductor de 60 mH con el resistor de 40 Ω.
Se pide la impedancia de entrada a $\omega = 377\,\text{rad/s}$.

*Ecuaciones.*

$$
\frac{1}{j\omega C} = \frac{1}{j \cdot 377 \cdot 50 \times 10^{-6}} = -j53.0504\,\Omega,
\qquad
j\omega L = j \cdot 377 \cdot 0.06 = j22.62\,\Omega
$$

$$
\mathbf{Z}_{\text{en}} = 12 - j53.0504 + j22.62 \parallel 40
$$

*Solución.*
El paralelo vale

$$
j22.62 \parallel 40 = \frac{j22.62 \cdot 40}{40 + j22.62} = \frac{40 \cdot 22.62^2}{40^2 + 22.62^2} + j\,\frac{40^2 \cdot 22.62}{40^2 + 22.62^2} = 9.69215 + j17.1391\,\Omega
$$

$$
\mathbf{Z}_{\text{en}} = 12 + 9.69215 + j(17.1391 - 53.0504) = 21.6922 - j35.9113 = 41.9544\angle -58.8660^\circ\,\Omega
$$

La entrada es capacitiva: a 377 rad/s la reactancia del capacitor supera a la del paralelo inductivo.

*Verificación.*
Por admitancias: el paralelo tiene $\mathbf{Y}_p = 1/40 + 1/(j22.62) = 0.025 - j0.0442087\,\text{S}$, y $1/\mathbf{Y}_p = 9.69215 + j17.1391\,\Omega$, el mismo valor.
Las unidades son coherentes: $\omega C$ en $\text{rad/s} \cdot \text{F} = \text{S}$ y $\omega L$ en $\text{rad/s} \cdot \text{H} = \Omega$.
La netlist de la caja inyecta 1 A en la entrada a 377 rad/s; la tensión resultante, en volts, es $\mathbf{Z}_{\text{en}}$ en ohms y coincide.
