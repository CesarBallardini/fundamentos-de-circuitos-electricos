*Planteo.*
En la figura 13.83, la fuente $10\angle 90^\circ\,\text{V}$ ($+$ arriba) alimenta, por el resistor de 5 Ω, la bobina de $j6\,\Omega$ (punto a la izquierda), que llega al nodo del que cuelga el borne $a$.
De ese nodo, la bobina de $j8\,\Omega$ (punto a la derecha) y el capacitor de $-j3\,\Omega$ llegan al nodo $R$, del que bajan el resistor de 2 Ω y la fuente de $4\angle 0^\circ\,\text{A}$ (flecha hacia arriba); la mutua es $j2\,\Omega$ y $b$ es la línea inferior.
Se pide el equivalente de Thevenin entre $a$ y $b$.

*Tensión de circuito abierto.*
Con $a$ abierto, la misma corriente $\mathbf{I}$ recorre de izquierda a derecha la fuente, el resistor de 5 Ω, las dos bobinas y el capacitor.
Entra por el punto de la bobina de $j6\,\Omega$ y sale por el de la de $j8\,\Omega$: la mutua resta en las dos, y la serie de las bobinas vale $j6 + j8 - 2 \cdot j2 = j10\,\Omega$.
La LCK en $R$ da $\mathbf{V}_R = 2(\mathbf{I} + 4)$, y la LTK del lazo:

$$
j10 = (5 + j10 - j3)\,\mathbf{I} + 2(\mathbf{I} + 4)
\quad\Rightarrow\quad
\mathbf{I} = \frac{-8 + j10}{7 + j7} = 0.142857 + j1.28571\,\text{A}
$$

El borne $a$ está después del resistor y de la bobina de $j6\,\Omega$, cuya tensión es $(j6 - j2)\,\mathbf{I}$:

$$
\mathbf{V}_{Th} = j10 - (5 + j4)\,\mathbf{I} = 4.42857 + j3 = 5.34904\angle 34.1145^\circ\,\text{V}
$$

*Impedancia de Thevenin.*
Con la fuente de tensión en cortocircuito y la de corriente abierta, las dos bobinas tienen en común el nodo de $a$ y sus puntos en los extremos de afuera: su equivalente T tiene $j6 - j2 = j4\,\Omega$ hacia la izquierda, $j8 - j2 = j6\,\Omega$ hacia la derecha y $j2\,\Omega$ del nodo central hasta $a$.
Desde $a$ se ven $j2\,\Omega$ en serie con el paralelo de $5 + j4\,\Omega$ (hasta $b$ por la fuente anulada) y $j6 - j3 + 2 = 2 + j3\,\Omega$:

$$
\mathbf{Z}_{Th} = j2 + \frac{(5 + j4)(2 + j3)}{7 + j7} = j2 + 1.5 + j1.78571 = 1.5 + j3.78571 = 4.07206\angle 68.3852^\circ\,\Omega
$$

*Verificación.*
Corriente de cortocircuito, por mallas: con $a$ unido a $b$, la corriente $\mathbf{I}_L$ de la bobina de $j6\,\Omega$ y la $\mathbf{I}_R$ de la de $j8\,\Omega$ (las dos de izquierda a derecha, con $\mathbf{V}_R = 2\mathbf{I}_R + 8$) cumplen

$$
(5 + j6)\,\mathbf{I}_L - j2\,\mathbf{I}_R = j10,
\qquad
-j2\,\mathbf{I}_L + (2 + j5)\,\mathbf{I}_R = -8
$$

con $\mathbf{I}_L = 0.583385 + j1.09908\,\text{A}$ e $\mathbf{I}_R = -0.502154 + j1.83877\,\text{A}$.
La corriente de $a$ a $b$ es $\mathbf{I}_L - \mathbf{I}_R = 1.08554 - j0.739692\,\text{A}$, igual a $\mathbf{V}_{Th}/\mathbf{Z}_{Th}$.
La netlist de la caja simula el circuito abierto y en cortocircuito y da los mismos $\mathbf{V}_{Th}$ y $\mathbf{Z}_{Th}$.
