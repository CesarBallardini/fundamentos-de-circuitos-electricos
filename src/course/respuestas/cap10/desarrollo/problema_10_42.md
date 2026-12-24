*Planteo.*
En la figura 10.87, la fuente de $20\angle 0^\circ\,\text{V}$ ($+$ arriba) llega al nodo superior $A$ por la reactancia de $j10\,\Omega$; de $A$ baja el resistor de 50 Ω, y un cable lleva $\mathbf{I}_o$ hacia la derecha hasta el punto del que baja la reactancia de $-j40\,\Omega$ y sale el resistor de 60 Ω hasta la fuente de $30\angle 45^\circ\,\text{V}$ ($+$ arriba).
Los dos extremos del cable son el mismo nodo; $\mathbf{I}_o$ es la corriente que pasa de la parte izquierda a la derecha.
Se pide $\mathbf{I}_o$; se resuelve por superposición.

*Ecuaciones.*
Las dos fuentes tienen la misma pulsación, así que los fasores se suman directamente.
Sólo la fuente de 20 V (la otra en corto): a la derecha del cable quedan $-j40 \parallel 60 = 18.4615 - j27.6923\,\Omega$, y

$$
\mathbf{V}_A' = 20\,\frac{50 \parallel (18.4615 - j27.6923)}{j10 + 50 \parallel (18.4615 - j27.6923)},
\qquad
\mathbf{I}_o' = \frac{\mathbf{V}_A'}{18.4615 - j27.6923}
$$

Sólo la fuente de $30\angle 45^\circ$ (la otra en corto): el nodo ve $j10 \parallel 50 \parallel -j40 = 3.3195 + j12.4481\,\Omega$, y la corriente que cruza el cable hacia la derecha es menos la que va a la parte izquierda, $j10 \parallel 50 = 1.92308 + j9.61538\,\Omega$:

$$
\mathbf{V}_A'' = 30\angle 45^\circ\,\frac{3.3195 + j12.4481}{60 + 3.3195 + j12.4481},
\qquad
\mathbf{I}_o'' = -\frac{\mathbf{V}_A''}{1.92308 + j9.61538}
$$

*Solución.*
$50 \parallel (18.4615 - j27.6923) = 18.6178 - j12.6939\,\Omega$, $\mathbf{V}_A' = 21.5225 - j10.5221\,\text{V}$ y

$$
\mathbf{I}_o' = 0.621762 + j0.362694 = 0.719816\angle 30.2564^\circ\,\text{A}
$$

$\mathbf{V}_A'' = -1.94461 + j5.66475\,\text{V}$ y

$$
\mathbf{I}_o'' = -0.527582 - j0.307756 = 0.610784\angle -149.744^\circ\,\text{A}
$$

$$
\mathbf{I}_o = \mathbf{I}_o' + \mathbf{I}_o'' = 0.0941794 + j0.054938 = 0.109032\angle 30.2564^\circ\,\text{A}
$$

Las dos contribuciones son casi opuestas, y el resultado es pequeño.

*Verificación.*
Análisis nodal con las dos fuentes a la vez: $\mathbf{V}_A(1/(j10) + 1/50 + 1/(-j40) + 1/60) = 20/(j10) + 30\angle 45^\circ/60$ da $\mathbf{V}_A = 19.5779 - j4.85737\,\text{V}$.
La corriente que sale hacia la derecha, $\mathbf{V}_A/(-j40) + (\mathbf{V}_A - 30\angle 45^\circ)/60$, y la que llega por la izquierda menos la del resistor, $(20 - \mathbf{V}_A)/(j10) - \mathbf{V}_A/50$, valen las dos $0.0941794 + j0.054938\,\text{A}$.
La netlist de la caja simula el circuito y da los tres fasores.
