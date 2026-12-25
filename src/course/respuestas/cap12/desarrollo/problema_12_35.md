*Planteo.*
En el esquema, una red trifásica de 230 V eficaces de línea alimenta dos cargas balanceadas conectadas a los mismos puntos $A$, $B$, $C$: una delta de $60 + j30\,\Omega$ por rama y una estrella de $40 + j10\,\Omega$ por fase.
Se piden a) la corriente de línea, b) la potencia compleja total de las dos cargas y c) su factor de potencia combinado.

*Ecuaciones.*
La delta pasa a estrella, $(60 + j30)/3 = 20 + j10\,\Omega$, en paralelo con la otra estrella; cada fase equivalente recibe $V_p = 230/\sqrt{3} = 132.791\,\text{V}$:

$$
\mathbf{Z}_{eq} = (20 + j10) \parallel (40 + j10), \qquad I_L = \frac{V_p}{|\mathbf{Z}_{eq}|}, \qquad \mathbf{S} = 3\,\frac{V_p^2}{\mathbf{Z}_{eq}^*}, \qquad \text{fp} = \frac{P}{|\mathbf{S}|}
$$

*Solución.*
$\mathbf{Z}_{eq} = 13.5 + j5.5 = 14.5774\angle 22.1663^\circ\,\Omega$.
a) $I_L = 132.791/14.5774 = 9.10936\,\text{A}$.
b)

$$
\mathbf{S} = \frac{3 \cdot 132.791^2}{13.5 - j5.5} = 3360.71 + j1369.18 = 3628.91\angle 22.1663^\circ\,\text{VA}
$$

c) $\text{fp} = 3360.71/3628.91 = 0.926092$, en atraso.

*Verificación.*
Cada carga por separado: la delta, con 230 V en cada rama, absorbe $3 \cdot 230^2/(60 - j30) = 2116 + j1058\,\text{VA}$; la estrella, $3 \cdot 132.791^2/(40 - j10) = 1244.71 + j311.176\,\text{VA}$; la suma es la $\mathbf{S}$ hallada.
Corrientes de línea de cada carga: $132.791/(20 + j10) = 5.31162 - j2.65581\,\text{A}$ y $132.791/(40 + j10) = 3.12448 - j0.781121\,\text{A}$, cuya suma tiene módulo 9.10936 A.
La respuesta impresa en el apéndice G para a), $14.61 - j5.953\,\text{A}$ (15.78 A de módulo), divide la tensión de línea por $\mathbf{Z}_{eq}$ en lugar de la de fase.
La netlist de la caja simula las dos cargas.
