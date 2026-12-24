*Planteo.*
En la figura 9.68, cuatro impedancias salen de un nodo central: $1 - j\,\Omega$ hacia arriba, $1 + j3\,\Omega$ hacia la izquierda, $1 + j2\,\Omega$ hacia la derecha y $j5\,\Omega$ hacia abajo.
El terminal superior llega al marco exterior, un solo nodo que rodea la figura y toca el extremo externo de cada impedancia; el terminal inferior llega, por la diagonal, al nodo central.
Se pide $\mathbf{Z}_{\text{eq}}$ entre los terminales.

*Ecuaciones.*
Las cuatro impedancias quedan conectadas entre los mismos dos nodos, el marco y el centro: están en paralelo, y sus admitancias se suman.

$$
\mathbf{Y}_{\text{eq}} = \frac{1}{1 - j} + \frac{1}{1 + j3} + \frac{1}{1 + j2} + \frac{1}{j5},
\qquad
\mathbf{Z}_{\text{eq}} = \frac{1}{\mathbf{Y}_{\text{eq}}}
$$

*Solución.*

$$
\frac{1}{1 - j} = 0.5 + j0.5,
\qquad
\frac{1}{1 + j3} = 0.1 - j0.3,
\qquad
\frac{1}{1 + j2} = 0.2 - j0.4,
\qquad
\frac{1}{j5} = -j0.2\,\text{S}
$$

$$
\mathbf{Y}_{\text{eq}} = 0.8 - j0.4\,\text{S},
\qquad
\mathbf{Z}_{\text{eq}} = \frac{0.8 + j0.4}{0.8^2 + 0.4^2} = 1 + j0.5 = 1.11803\angle 26.5651^\circ\,\Omega
$$

*Verificación.*
Por pares, con la fórmula del producto sobre la suma: $(1 - j) \parallel (1 + j3) = \dfrac{4 + j2}{2 + j2} = 1.5 - j0.5\,\Omega$ y $(1 + j2) \parallel j5 = \dfrac{-10 + j5}{1 + j7} = 0.5 + j1.5\,\Omega$; el paralelo de los dos resultados es $\dfrac{(1.5 - j0.5)(0.5 + j1.5)}{2 + j1} = \dfrac{1.5 + j2}{2 + j1} = 1 + j0.5\,\Omega$, lo mismo.
La netlist de la caja simula la red a 1 rad/s con el marco como terminal y el centro como referencia, e inyecta 1 A: da la misma impedancia.
