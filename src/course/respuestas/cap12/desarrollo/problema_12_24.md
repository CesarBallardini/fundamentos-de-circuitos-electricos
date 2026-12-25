*Planteo.*
En el esquema, una fuente en delta de secuencia positiva con $\mathbf{V}_{ab} = 416\angle 30^\circ\,\text{V}$ (eficaces; $\mathbf{V}_{bc} = 416\angle -90^\circ$ y $\mathbf{V}_{ca} = 416\angle 150^\circ\,\text{V}$) alimenta, por líneas de $1 + j1\,\Omega$, una delta de $60\angle 30^\circ\,\Omega$ por rama.
Se piden las corrientes de línea y las de fase de la carga.

*Ecuaciones.*
Se reemplaza la fuente por su estrella equivalente y la delta de carga por una estrella de $\mathbf{Z}_\Delta/3 = 20\angle 30^\circ = 17.3205 + j10\,\Omega$:

$$
\mathbf{V}_{an} = \frac{\mathbf{V}_{ab}}{\sqrt{3}\angle 30^\circ}, \qquad \mathbf{I}_a = \frac{\mathbf{V}_{an}}{\mathbf{Z}_l + \mathbf{Z}_\Delta/3}, \qquad \mathbf{I}_{AB} = \frac{\mathbf{I}_a}{\sqrt{3}\angle -30^\circ}
$$

*Solución.*
$\mathbf{V}_{an} = 240.178\angle 0^\circ\,\text{V}$ y la impedancia por fase es $18.3205 + j11 = 21.3692\angle 30.9814^\circ\,\Omega$:

$$
\mathbf{I}_a = \frac{240.178\angle 0^\circ}{21.3692\angle 30.9814^\circ} = 11.2395\angle -30.9814^\circ\,\text{A}
$$

$\mathbf{I}_b = 11.239\angle -150.98^\circ\,\text{A}$ e $\mathbf{I}_c = 11.239\angle 89.02^\circ\,\text{A}$.

$$
\mathbf{I}_{AB} = \frac{11.2395\angle -30.9814^\circ}{\sqrt{3}\angle -30^\circ} = 6.4891\angle -0.981449^\circ\,\text{A}
$$

$\mathbf{I}_{BC} = 6.4891\angle -120.98^\circ\,\text{A}$ e $\mathbf{I}_{CA} = 6.4891\angle 119.02^\circ\,\text{A}$.
Por simetría, las corrientes dentro de la fuente en delta son iguales a las de la carga.

*Verificación.*
Tensión de línea en la carga de dos maneras: $\mathbf{I}_{AB}\,\mathbf{Z}_\Delta = 389.346\angle 29.0186^\circ\,\text{V}$, y $\sqrt{3}\,\mathbf{I}_a(\mathbf{Z}_\Delta/3)\angle 30^\circ$ da lo mismo.
Balance de potencia: la fuente entrega $3\mathbf{V}_{an}\mathbf{I}_a^* = 6943.03 + j4168.74\,\text{VA}$; las líneas absorben $3 \cdot 11.2395^2(1 + j1) = 378.976 + j378.976\,\text{VA}$ y la delta $3 \cdot 6.4891^2 \cdot 60\angle 30^\circ = 6564.06 + j3789.76\,\text{VA}$.
La netlist de la caja simula la fuente en delta (con una resistencia mínima en serie con cada generador) y la carga.
