*Planteo.*
En la figura 10.100, la fuente de $60\angle 120^\circ\,\text{V}$ ($+$ arriba) llega por el resistor de 5 Ω y la reactancia de $-j10\,\Omega$ en serie a un nodo $A$ del que baja la reactancia de $j20\,\Omega$; de $A$ sale el resistor de 2 Ω hasta el terminal superior $a$, y el inferior $b$ es la referencia.
Se piden los equivalentes de Thevenin y de Norton.

*Impedancia de Thevenin.*
Con la fuente en corto:

$$
\mathbf{Z}_{Th} = 2 + (5 - j10) \parallel j20 = 2 + \frac{(5 - j10)(j20)}{5 + j10} = 2 + 16 - j12 = 18 - j12 = 21.6333\angle -33.6901^\circ\,\Omega
$$

*Tensión de circuito abierto.*
Sin corriente por los 2 Ω, $\mathbf{V}_{Th} = \mathbf{V}_A$ por un divisor de tensión:

$$
\mathbf{V}_{Th} = 60\angle 120^\circ\,\frac{j20}{5 - j10 + j20} = -89.5692 + j59.1384 = 107.331\angle 146.565^\circ\,\text{V}
$$

*Solución.*
$\mathbf{Z}_N = \mathbf{Z}_{Th} = 18 - j12\,\Omega$ y

$$
\mathbf{I}_N = \frac{\mathbf{V}_{Th}}{\mathbf{Z}_{Th}} = -4.96134 - j0.0220913 = 4.96139\angle -179.745^\circ\,\text{A}
$$

*Verificación.*
Corriente de cortocircuito directa: con $a$-$b$ en corto, la fuente ve $5 - j10 + j20 \parallel 2 = 6.9802 - j9.80198\,\Omega$, y el divisor de corriente entre $j20$ y $2\,\Omega$ da por el corto $60\angle 120^\circ/(6.9802 - j9.80198) \cdot j20/(2 + j20) = -4.96134 - j0.0220913\,\text{A}$, igual a $\mathbf{I}_N$.
La netlist de la caja simula el circuito.
