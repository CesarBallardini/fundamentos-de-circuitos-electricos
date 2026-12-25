*Planteo.*
En la figura 13.84, la fuente $60\angle 30^\circ\,\text{V}$ ($+$ arriba) alimenta, por el resistor de 20 Ω, el nodo $x$, del que baja la bobina de $j10\,\Omega$ (punto abajo) a la línea inferior, que es el borne $b$.
De $x$, la bobina de $j20\,\Omega$ (punto en el extremo de $a$) llega al borne $a$; la mutua es $j5\,\Omega$.
Se pide el equivalente de Norton entre $a$ y $b$.

*Tensión de circuito abierto.*
Con $a$ abierto, la bobina de $j20\,\Omega$ no lleva corriente y la de $j10\,\Omega$ lleva $\mathbf{I} = 60\angle 30^\circ/(20 + j10) = 2.67846 + j0.16077\,\text{A}$ hacia abajo, que sale por su punto.
La bobina de $j20\,\Omega$ tiene sólo la tensión mutua, con el $+$ en su punto ($a$) igual a $j5$ por la corriente que entra por el punto de la otra, $-\mathbf{I}$:

$$
\mathbf{V}_{Th} = \mathbf{V}_x + j5(-\mathbf{I}) = j10\,\mathbf{I} - j5\,\mathbf{I} = j5\,\mathbf{I} = -0.803848 + j13.3923\,\text{V}
$$

*Impedancia de Norton.*
Con la fuente en cortocircuito, las dos bobinas tienen en común el nodo $x$ y sus puntos en los extremos de afuera ($a$ y la línea inferior): su equivalente T tiene $j20 - j5 = j15\,\Omega$ hacia $a$, $j10 - j5 = j5\,\Omega$ hacia la línea inferior y $j5\,\Omega$ del nodo central a $x$, del que el resistor de 20 Ω baja también a la línea inferior.

$$
\mathbf{Z}_N = j15 + \frac{j5\,(20 + j5)}{20 + j10} = j15 + 1 + j4.5 = 1 + j19.5 = 19.5256\angle 87.0643^\circ\,\Omega
$$

*Solución.*

$$
\mathbf{I}_N = \frac{\mathbf{V}_{Th}}{\mathbf{Z}_N} = \frac{13.4164\angle 93.4349^\circ}{19.5256\angle 87.0643^\circ} = 0.687118\angle 6.37062^\circ = 0.682875 + j0.0762422\,\text{A}
$$

*Verificación.*
Corriente de cortocircuito directa: con $a$ unido a $b$, sean $\mathbf{I}_d$ la corriente que baja por la bobina de $j10\,\Omega$ e $\mathbf{I}_a$ la que va de $x$ a $a$ por la de $j20\,\Omega$ (sale por su punto).
La LCK en $x$ y las tensiones de las dos bobinas, con las mutuas por las corrientes que entran por los puntos ($-\mathbf{I}_a$ y $-\mathbf{I}_d$), dan

$$
\frac{60\angle 30^\circ - \mathbf{V}_x}{20} = \mathbf{I}_d + \mathbf{I}_a,
\qquad
\mathbf{V}_x = j10\,\mathbf{I}_d + j5\,\mathbf{I}_a,
\qquad
\mathbf{V}_x = j20\,\mathbf{I}_a + j5\,\mathbf{I}_d
$$

con $\mathbf{I}_a = 0.682875 + j0.0762422\,\text{A}$, la misma $\mathbf{I}_N$.
La netlist de la caja simula el circuito abierto y en cortocircuito y da los mismos $\mathbf{I}_N$ y $\mathbf{Z}_N$.
La respuesta impresa en el apéndice G, $\mathbf{I}_N = 1.404\angle 9.44^\circ\,\text{A}$, no resulta de ninguna lectura de los puntos; su $\mathbf{Z}_N = 1 + j19.5\,\Omega$ coincide.
