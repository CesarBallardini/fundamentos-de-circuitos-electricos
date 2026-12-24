*Planteo.*
En la figura 10.96, la fuente de $60\angle 0^\circ\,\text{V}$ ($+$ arriba) llega al nodo $A$ por el resistor de 2 Ω y la reactancia de $j4\,\Omega$ en serie; de $A$ baja el resistor de 6 Ω.
De $A$ sale la reactancia de $-j2\,\Omega$ hasta el nodo $B$, del que bajan el resistor de 4 Ω y la reactancia de $-j3\,\Omega$ en serie, con $\mathbf{I}_x$ hacia abajo; la fuente de $5\angle 90^\circ\,\text{A}$ inyecta su corriente en $B$ (flecha hacia arriba).
Se pide $\mathbf{I}_x$ con transformaciones de fuente.

*Ecuaciones.*
1. La fuente de 60 V con $2 + j4\,\Omega$ en serie pasa a $60/(2 + j4) = 6 - j12\,\text{A}$ en paralelo con $2 + j4\,\Omega$, que queda en paralelo con los 6 Ω: $\mathbf{Z}_p = (2 + j4) \parallel 6 = 2.4 + j1.8\,\Omega$.
2. Esa fuente vuelve a ser de tensión, $\mathbf{V}_1 = (6 - j12)\mathbf{Z}_p = 36 - j18\,\text{V}$, en serie con $\mathbf{Z}_p$ y con la reactancia de $-j2\,\Omega$: $\mathbf{Z}_1 = 2.4 - j0.2\,\Omega$.
3. $\mathbf{V}_1$ con $\mathbf{Z}_1$ pasa a una fuente de corriente $\mathbf{V}_1/\mathbf{Z}_1$ hacia $B$, en paralelo con $\mathbf{Z}_1$ y con la fuente de $j5\,\text{A}$.
4. Un divisor de corriente entre $\mathbf{Z}_1$ y la rama $4 - j3\,\Omega$:

$$
\mathbf{I}_x = \left(\frac{\mathbf{V}_1}{\mathbf{Z}_1} + j5\right)\frac{\mathbf{Z}_1}{\mathbf{Z}_1 + 4 - j3}
$$

*Solución.*
$\mathbf{V}_1/\mathbf{Z}_1 = 15.5172 - j6.2069\,\text{A}$, la corriente total es $15.5172 - j1.2069\,\text{A}$ y $\mathbf{Z}_1 + 4 - j3 = 6.4 - j3.2\,\Omega$, así que

$$
\mathbf{I}_x = (15.5172 - j1.2069)\,\frac{2.4 - j0.2}{6.4 - j3.2} = 5 + j1.5625 = 5.23845\angle 17.354^\circ\,\text{A}
$$

*Verificación.*
Análisis nodal en $A$ y $B$ del circuito original:

$$
\frac{60 - \mathbf{V}_A}{2 + j4} = \frac{\mathbf{V}_A}{6} + \frac{\mathbf{V}_A - \mathbf{V}_B}{-j2},
\qquad
\frac{\mathbf{V}_A - \mathbf{V}_B}{-j2} + j5 = \frac{\mathbf{V}_B}{4 - j3}
$$

da $\mathbf{V}_A = 17.8125 - j18.75\,\text{V}$ y $\mathbf{V}_B = 24.6875 - j8.75\,\text{V}$, y $\mathbf{V}_B/(4 - j3) = 5 + j1.5625\,\text{A}$.
La netlist de la caja simula el circuito y da el mismo fasor.
