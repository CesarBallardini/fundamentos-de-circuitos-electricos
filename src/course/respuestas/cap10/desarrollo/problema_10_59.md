*Planteo.*
En la figura 10.102, la fuente controlada $0.2\mathbf{V}_o$ (flecha hacia arriba) y la reactancia de $j40\,\Omega$ bajan del nodo superior $A$ a la referencia.
De $A$ sale la reactancia de $-j2\,\Omega$, con la tensión $\mathbf{V}_o$ ($+$ del lado de $A$), hasta el nodo $B$, y de $B$ el resistor de 10 Ω hasta el terminal de salida.
No hay fuentes independientes: se pide la impedancia que se ve desde la salida.

*Ecuaciones.*
Se conecta una fuente de prueba de 1 A que entra por el terminal de salida.
Esa corriente atraviesa los 10 Ω y el capacitor de $B$ hacia $A$, así que $\mathbf{V}_B - \mathbf{V}_A = -j2 \cdot 1$, es decir, $\mathbf{V}_o = \mathbf{V}_A - \mathbf{V}_B = j2\,\text{V}$.
En $A$ llegan esa corriente y la de la fuente controlada, y bajan por el inductor:

$$
1 + 0.2\mathbf{V}_o = \frac{\mathbf{V}_A}{j40},
\qquad
\mathbf{Z}_{sal} = \frac{\mathbf{V}_{sal}}{1} = \mathbf{V}_A - \mathbf{V}_o + 10
$$

*Solución.*
$0.2\mathbf{V}_o = j0.4\,\text{A}$, $\mathbf{V}_A = j40(1 + j0.4) = -16 + j40\,\text{V}$, y

$$
\mathbf{Z}_{sal} = -16 + j40 - j2 + 10 = -6 + j38 = 38.4708\angle 98.9726^\circ\,\Omega
$$

La parte real negativa indica que la fuente controlada entrega potencia a la red.

*Verificación.*
Balance de potencia con la corriente de prueba de 1 A: el puerto absorbe $\tfrac{1}{2}\mathbf{Z}_{sal} \cdot 1^2 = -3 + j19\,\text{VA}$.
La fuente controlada entrega $\tfrac{1}{2}\mathbf{V}_A(0.2\mathbf{V}_o)^* = \tfrac{1}{2}(-16 + j40)(-j0.4) = 8 + j3.2\,\text{VA}$; el resistor absorbe $\tfrac{1}{2} \cdot 10 = 5\,\text{W}$, el inductor $\tfrac{1}{2}|\mathbf{V}_A|^2/40 = 1856/80 = 23.2\,\text{var}$ y el capacitor $\tfrac{1}{2}(-2) = -1\,\text{var}$.
Lo que absorbe el puerto es lo que absorben los elementos menos lo que entrega la fuente: $5 - 8 = -3\,\text{W}$ y $23.2 - 1 - 3.2 = 19\,\text{var}$.
La netlist de la caja simula el circuito con la fuente de prueba.
