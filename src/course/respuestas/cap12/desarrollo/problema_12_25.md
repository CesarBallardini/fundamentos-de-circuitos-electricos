*Planteo.*
En la figura 12.54, una fuente en delta con $\mathbf{V}_{ab} = 440\angle 10^\circ$, $\mathbf{V}_{bc} = 440\angle -110^\circ$ y $\mathbf{V}_{ca} = 440\angle 130^\circ\,\text{V}$ (eficaces, secuencia abc) alimenta, por líneas de $3 + j2\,\Omega$, una estrella de $10 - j8\,\Omega$ por fase.
Se piden las corrientes de línea $\mathbf{I}_a$, $\mathbf{I}_b$ e $\mathbf{I}_c$.

*Ecuaciones.*
La fuente en delta equivale a una estrella con $\mathbf{V}_{an} = \mathbf{V}_{ab}/(\sqrt{3}\angle 30^\circ)$; el equivalente por fase lleva la línea y la carga en serie:

$$
\mathbf{I}_a = \frac{\mathbf{V}_{an}}{\mathbf{Z}_l + \mathbf{Z}_Y}, \qquad \mathbf{Z}_l + \mathbf{Z}_Y = 13 - j6 = 14.3178\angle -24.7751^\circ\,\Omega
$$

*Solución.*
$\mathbf{V}_{an} = 440\angle 10^\circ/(\sqrt{3}\angle 30^\circ) = 254.034\angle -20^\circ\,\text{V}$ y

$$
\mathbf{I}_a = \frac{254.034\angle -20^\circ}{14.3178\angle -24.7751^\circ} = 17.7425\angle 4.77514^\circ\,\text{A}
$$

$$
\mathbf{I}_b = 17.743\angle -115.22^\circ\,\text{A}, \qquad \mathbf{I}_c = 17.743\angle 124.78^\circ\,\text{A}
$$

*Verificación.*
LTK por fase: la tensión de la carga es $\mathbf{V}_{AN} = \mathbf{I}_a(10 - j8) = 188.625 - j126.678\,\text{V}$ y la caída en la línea, $\mathbf{I}_a(3 + j2) = 50.0888 + j39.7928\,\text{V}$; suman $238.714 - j86.8848 = 254.034\angle -20^\circ\,\text{V}$.
Balance de potencia: la fuente entrega $3\mathbf{V}_{an}\mathbf{I}_a^* = 12\,277.1 - j5666.34\,\text{VA}$; las líneas absorben $2833.17 + j1888.78\,\text{VA}$ y la carga $9443.90 - j7555.12\,\text{VA}$.
La netlist de la caja simula la fuente en delta y la estrella.
