*Planteo.*
En la figura 13.103, el borne superior llega por el resistor de 1 Ω a la bobina de $j12\,\Omega$ (punto arriba); a su lado está la de $j10\,\Omega$ (punto arriba), acoplada con $j6\,\Omega$.
Las dos bobinas se unen abajo y van al borne inferior por el capacitor de $-j2\,\Omega$; del borne superior de la de $j10\,\Omega$, el resistor de 8 Ω y la bobina de $j4\,\Omega$ bajan a la línea inferior.
Se pide la impedancia de entrada $\mathbf{Z}$.

*Ecuaciones.*
Con una tensión $\mathbf{V}$ aplicada y mallas horarias, $\mathbf{I}_1$ baja por la bobina de $j12\,\Omega$ y entra por su punto, e $\mathbf{I}_2$ sube por la de $j10\,\Omega$ y sale por el suyo: la mutua lleva $-j6\,\Omega$.
El capacitor es común a las dos mallas:

$$
(1 + j12 - j2)\,\mathbf{I}_1 - (-j2 + j6)\,\mathbf{I}_2 = \mathbf{V},
\qquad
-(-j2 + j6)\,\mathbf{I}_1 + (j10 - j2 + 8 + j4)\,\mathbf{I}_2 = 0
$$

es decir, $(1 + j10)\,\mathbf{I}_1 - j4\,\mathbf{I}_2 = \mathbf{V}$ y $-j4\,\mathbf{I}_1 + (8 + j12)\,\mathbf{I}_2 = 0$.

*Solución.*
La segunda da $\mathbf{I}_2 = j4\,\mathbf{I}_1/(8 + j12)$, y al sustituir:

$$
\mathbf{Z} = \frac{\mathbf{V}}{\mathbf{I}_1} = 1 + j10 + \frac{16}{8 + j12} = 1 + j10 + 0.615385 - j0.923077 = 1.61538 + j9.07692 = 9.21954\angle 79.9089^\circ\,\Omega
$$

*Verificación.*
Con el equivalente T de las bobinas (nodo común en la unión de abajo, puntos en los extremos de afuera, $+M$): $j12 - j6 = j6\,\Omega$ hacia la entrada, $j10 - j6 = j4\,\Omega$ hacia el resistor de 8 Ω y $j6\,\Omega$ del nodo central a la unión, en serie con el capacitor.

$$
\mathbf{Z} = 1 + j6 + (j6 - j2) \parallel (j4 + 8 + j4) = 1 + j6 + \frac{j4(8 + j8)}{8 + j12} = 1 + j6 + 0.615385 + j3.07692 = 1.61538 + j9.07692\,\Omega
$$

La netlist de la caja simula el circuito con una fuente de prueba y da la misma impedancia.
