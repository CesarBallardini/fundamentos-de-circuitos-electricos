*Planteo.*
El circuito es el del problema 10.42 (figura 10.87): la fuente de $20\angle 0^\circ\,\text{V}$ ($+$ arriba) llega al nodo superior $A$ por la reactancia de $j10\,\Omega$; de $A$ bajan el resistor de 50 Ω y, pasado el cable por el que circula $\mathbf{I}_o$ hacia la derecha, la reactancia de $-j40\,\Omega$; el resistor de 60 Ω lleva de $A$ a la fuente de $30\angle 45^\circ\,\text{V}$ ($+$ arriba).
Los dos extremos del cable son el mismo nodo $A$; $\mathbf{I}_o$ es la corriente que va a la reactancia de $-j40\,\Omega$ y a la rama de 60 Ω.
Se pide $\mathbf{I}_o$ con transformaciones de fuente.

*Ecuaciones.*
Cada fuente de tensión con su impedancia en serie pasa a una fuente de corriente hacia $A$ con la misma impedancia en paralelo:

$$
\frac{20}{j10} = -j2\,\text{A} \parallel j10\,\Omega,
\qquad
\frac{30\angle 45^\circ}{60} = 0.5\angle 45^\circ = 0.353553 + j0.353553\,\text{A} \parallel 60\,\Omega
$$

Las dos fuentes y las cuatro impedancias quedan en paralelo entre $A$ y la referencia:

$$
\mathbf{V}_A\left(\frac{1}{j10} + \frac{1}{50} + \frac{1}{-j40} + \frac{1}{60}\right) = -j2 + 0.5\angle 45^\circ
$$

*Solución.*
La admitancia es $0.0366667 - j0.075\,\text{S}$ y la corriente $0.353553 - j1.64645\,\text{A}$, así que

$$
\mathbf{V}_A = \frac{0.353553 - j1.64645}{0.0366667 - j0.075} = 19.5779 - j4.85737\,\text{V}
$$

En el circuito original, $\mathbf{I}_o$ alimenta la reactancia de $-j40\,\Omega$ y la rama de 60 Ω:

$$
\mathbf{I}_o = \frac{\mathbf{V}_A}{-j40} + \frac{\mathbf{V}_A - 30\angle 45^\circ}{60} = (0.121434 + j0.489448) + (-0.027255 - j0.43451)
$$

$$
\mathbf{I}_o = 0.0941794 + j0.054938 = 0.109032\angle 30.2564^\circ\,\text{A}
$$

*Verificación.*
La misma corriente llega por la izquierda: $(20 - \mathbf{V}_A)/(j10) - \mathbf{V}_A/50 = 0.0941794 + j0.054938\,\text{A}$.
El problema 10.42 obtiene el mismo fasor por superposición, y la netlist de la caja lo simula.
