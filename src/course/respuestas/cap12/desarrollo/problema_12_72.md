*Planteo.*
En la figura 12.44 (el circuito del problema 12.11), una fuente en estrella de secuencia abc con $\mathbf{V}_{an} = 120\angle 0^\circ\,\text{V}$ alimenta directamente una delta balanceada de $\mathbf{Z}_p = 2 - j3\,\Omega$ por rama.
$W_1$ tiene la bobina de corriente en la línea a y la de tensión entre a y b; $W_2$, la de corriente en la línea c y la de tensión entre c y b.
Se piden sus lecturas.

*Ecuaciones.*
La delta pasa a estrella, $\mathbf{Z}_p/3$; la corriente de línea es $\mathbf{I}_a = \mathbf{V}_{an}/(\mathbf{Z}_p/3)$ y la tensión de línea $\mathbf{V}_{ab} = \sqrt{3}\,\mathbf{V}_{an}\angle 30^\circ$.
Cada lectura es la parte real de la potencia compleja de su par tensión-corriente; en una carga balanceada de ángulo $\theta$ se reducen a

$$
W_1 = \text{Re}(\mathbf{V}_{ab}\mathbf{I}_a^*) = V_LI_L\cos(\theta + 30^\circ), \qquad W_2 = \text{Re}(\mathbf{V}_{cb}\mathbf{I}_c^*) = V_LI_L\cos(\theta - 30^\circ)
$$

*Solución.*
$\mathbf{Z}_p/3 = 1.20185\angle -56.3099^\circ\,\Omega$, así que $\mathbf{I}_a = 99.846\angle 56.3099^\circ\,\text{A}$, $V_L = 207.846\,\text{V}$ y $\theta = -56.3099^\circ$ (carga capacitiva):

$$
W_1 = 207.846 \cdot 99.846\cos(-26.3099^\circ) = 18602.8\,\text{W}, \qquad W_2 = 207.846 \cdot 99.846\cos(-86.3099^\circ) = 1335.62\,\text{W}
$$

*Verificación.*
La suma, $P = 19938.5\,\text{W}$, es la potencia de la delta: cada rama lleva $|\mathbf{V}_{ab}/\mathbf{Z}_p| = 57.6461\,\text{A}$ y $3 \cdot 57.6461^2 \cdot 2 = 19938.5\,\text{W}$.
La diferencia da la reactiva, $\sqrt{3}(W_2 - W_1) = -29907.7\,\text{var}$, igual a $-3 \cdot 57.6461^2 \cdot 3$.
La netlist de la caja simula el circuito y las dos lecturas.
