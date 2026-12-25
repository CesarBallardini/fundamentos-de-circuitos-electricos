*Planteo.*
En la figura 12.67, una fuente en estrella de secuencia abc con $\mathbf{V}_{an} = 240\angle 0^\circ\,\text{V}$ eficaces alimenta, por líneas de $4 + j3\,\Omega$, dos cargas balanceadas en los mismos vértices $A$, $B$, $C$: una delta de capacitores de $-j36\,\Omega$ por rama y una estrella de $10 + j15\,\Omega$ por fase con centro $N$.
Se piden la corriente $\mathbf{I}_{aA}$ y la tensión $\mathbf{V}_{BN}$.

*Ecuaciones.*
El sistema es balanceado: la delta pasa a estrella, $-j36/3 = -j12\,\Omega$ por fase, en paralelo con $10 + j15\,\Omega$, y el equivalente por fase es

$$
\mathbf{Z}_p = (-j12) \parallel (10 + j15), \qquad \mathbf{I}_{aA} = \frac{\mathbf{V}_{an}}{4 + j3 + \mathbf{Z}_p}, \qquad \mathbf{V}_{AN} = \mathbf{I}_{aA}\mathbf{Z}_p, \qquad \mathbf{V}_{BN} = \mathbf{V}_{AN}\angle -120^\circ
$$

*Solución.*
$\mathbf{Z}_p = 13.211 - j15.9633 = 20.721\angle -50.3893^\circ\,\Omega$ y la impedancia por fase es $17.211 - j12.9633 = 21.5468\angle -36.987^\circ\,\Omega$:

$$
\mathbf{I}_{aA} = \frac{240\angle 0^\circ}{21.5468\angle -36.987^\circ} = 11.1385\angle 36.987^\circ\,\text{A}
$$

$$
\mathbf{V}_{AN} = 11.1385\angle 36.987^\circ \cdot 20.721\angle -50.3893^\circ = 230.801\angle -13.4023^\circ\,\text{V}, \qquad \mathbf{V}_{BN} = 230.801\angle -133.402^\circ\,\text{V}
$$

*Verificación.*
LTK en la fase a: $\mathbf{I}_{aA}(4 + j3) + \mathbf{V}_{AN} = 240\angle 0^\circ\,\text{V}$.
Corrientes de cada carga: la estrella toma $\mathbf{V}_{AN}/(10 + j15) = 4.43909 - j12.0083\,\text{A}$ y la delta, vista como estrella, $\mathbf{V}_{AN}/(-j12) = 4.45806 + j18.7096\,\text{A}$; la suma es $\mathbf{I}_{aA} = 8.89714 + j6.70131\,\text{A}$.
Balance de potencia: la fuente entrega $3\mathbf{V}_{an}\mathbf{I}_{aA}^* = 6405.94 - j4824.95\,\text{VA}$, la suma de las líneas ($1488.8 + j1116.6\,\text{VA}$), la estrella ($4917.14 + j7375.71\,\text{VA}$) y la delta ($-j13317.3\,\text{VA}$).
La netlist de la caja simula el circuito con la delta de capacitores.
