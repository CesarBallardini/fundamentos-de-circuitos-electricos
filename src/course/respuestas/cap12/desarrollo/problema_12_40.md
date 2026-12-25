*Planteo.*
En la figura 12.59, tres fuentes en estrella de $100\angle 0^\circ$, $100\angle -120^\circ$ y $100\angle 120^\circ\,\text{V}$ eficaces ($-$ en el neutro, secuencia abc) alimentan, por líneas de 1 Ω y $j0.5\,\Omega$ en serie, una delta con $\mathbf{Z}_\Delta = 21 + j24\,\Omega$ por rama.
Se pide la potencia promedio que absorbe la delta.

*Ecuaciones.*
La delta pasa a estrella, $\mathbf{Z}_\Delta/3 = 7 + j8\,\Omega$, en serie con la línea:

$$
\mathbf{I}_a = \frac{\mathbf{V}_{an}}{\mathbf{Z}_l + \mathbf{Z}_\Delta/3}, \qquad P = 3\,I_L^2\operatorname{Re}(\mathbf{Z}_\Delta/3)
$$

con $\mathbf{Z}_l + \mathbf{Z}_\Delta/3 = 8 + j8.5 = 11.6726\angle 46.7357^\circ\,\Omega$.

*Solución.*

$$
\mathbf{I}_a = \frac{100\angle 0^\circ}{11.6726\angle 46.7357^\circ} = 8.56706\angle -46.7357^\circ\,\text{A}
$$

$$
P = 3 \cdot 8.56706^2 \cdot 7 = 1541.28\,\text{W}
$$

*Verificación.*
Por las ramas de la delta: $\mathbf{I}_{AB} = \mathbf{I}_a/(\sqrt{3}\angle -30^\circ) = 4.94619\angle -16.7357^\circ\,\text{A}$ y $3 \cdot 4.94619^2 \cdot 21 = 1541.28\,\text{W}$.
Balance: las fuentes entregan $3 \cdot 100\,\mathbf{I}_a^* = 1761.47 + j1871.56\,\text{VA}$; las líneas disipan $3 \cdot 8.56706^2 \cdot 1 = 220.183\,\text{W}$ y $220.183 + 1541.28 = 1761.47\,\text{W}$.
La netlist de la caja simula el circuito.
