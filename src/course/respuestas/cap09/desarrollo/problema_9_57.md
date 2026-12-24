*Planteo.*
En la figura 9.64, desde los terminales de entrada se ve el resistor de 1 Ω en serie con el paralelo del inductor de 2 H y la rama del resistor de 2 Ω en serie con el capacitor de 1 F.
Se pide la admitancia de entrada a $\omega = 1\,\text{rad/s}$.

*Ecuaciones.*
A 1 rad/s, el inductor vale $j\omega L = j2\,\Omega$ y el capacitor $1/(j\omega C) = -j1\,\Omega$:

$$
\mathbf{Z}_{\text{en}} = 1 + j2 \parallel (2 - j1),
\qquad
\mathbf{Y}_{\text{en}} = \frac{1}{\mathbf{Z}_{\text{en}}}
$$

*Solución.*

$$
j2 \parallel (2 - j1) = \frac{j2\,(2 - j1)}{2 + j1} = \frac{2 + j4}{2 + j1} = 1.6 + j1.2\,\Omega
$$

$$
\mathbf{Z}_{\text{en}} = 2.6 + j1.2\,\Omega,
\qquad
\mathbf{Y}_{\text{en}} = \frac{2.6 - j1.2}{2.6^2 + 1.2^2} = \frac{2.6 - j1.2}{8.2} = 0.317073 - j0.146341 = 0.349215\angle -24.7751^\circ\,\text{S}
$$

*Verificación.*
Por admitancias: el paralelo tiene $\mathbf{Y}_p = 1/(j2) + 1/(2 - j1) = -j0.5 + 0.4 + j0.2 = 0.4 - j0.3\,\text{S}$, de módulo 0.5 S, y su inversa, $(0.4 + j0.3)/0.25 = 1.6 + j1.2\,\Omega$, coincide.
El ángulo de $\mathbf{Y}_{\text{en}}$ es el opuesto del de $\mathbf{Z}_{\text{en}}$, $24.7751^\circ$, y el producto de los módulos, $2.86356 \cdot 0.349215$, vale 1.
La netlist de la caja inyecta 1 A en la entrada a 1 rad/s y toma la inversa de la tensión resultante: da la misma admitancia.
