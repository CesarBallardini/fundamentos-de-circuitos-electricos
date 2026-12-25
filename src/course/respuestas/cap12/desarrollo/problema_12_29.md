*Planteo.*
En el esquema, una fuente en estrella con $\mathbf{V}_{an} = 120\angle 0^\circ\,\text{V}$ eficaces (secuencia abc) alimenta, por líneas de $0.4 + j1.2\,\Omega$, una delta de $\mathbf{Z}_\Delta = 51 + j45\,\Omega$ por rama.
Se pide la potencia compleja total que recibe la carga, sin la de las líneas.

*Ecuaciones.*
La delta pasa a estrella, $\mathbf{Z}_\Delta/3 = 17 + j15 = 22.6716\angle 41.4237^\circ\,\Omega$, y el equivalente por fase es

$$
\mathbf{I}_a = \frac{\mathbf{V}_{an}}{\mathbf{Z}_l + \mathbf{Z}_\Delta/3}, \qquad \mathbf{S}_\text{carga} = 3\,I_L^2\,\frac{\mathbf{Z}_\Delta}{3}
$$

con $\mathbf{Z}_l + \mathbf{Z}_\Delta/3 = 17.4 + j16.2 = 23.7739\angle 42.9546^\circ\,\Omega$.

*Solución.*

$$
\mathbf{I}_a = \frac{120\angle 0^\circ}{23.7739\angle 42.9546^\circ} = 5.04754\angle -42.9546^\circ\,\text{A}
$$

$$
\mathbf{S}_\text{carga} = 3 \cdot 5.04754^2\,(17 + j15) = 1299.36 + j1146.50 = 1732.86\angle 41.4237^\circ\,\text{VA}
$$

*Verificación.*
Por las ramas de la delta: cada una lleva $\mathbf{I}_{AB} = \mathbf{I}_a/(\sqrt{3}\angle -30^\circ) = 2.9142\angle -12.9546^\circ\,\text{A}$ y $3 \cdot 2.9142^2\,(51 + j45) = 1299.36 + j1146.50\,\text{VA}$.
Balance: la fuente entrega $3\mathbf{V}_{an}\mathbf{I}_a^* = 1329.94 + j1238.22\,\text{VA}$, la suma de la carga y de las líneas, $3 \cdot 5.04754^2(0.4 + j1.2) = 30.5732 + j91.7197\,\text{VA}$.
La netlist de la caja simula el circuito completo.
