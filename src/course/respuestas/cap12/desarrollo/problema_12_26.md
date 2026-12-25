*Planteo.*
En la figura 12.55, un generador trifásico en delta de secuencia positiva, con $\mathbf{V}_{ab} = 125\angle 0^\circ\,\text{V}$ (eficaces), alimenta sin impedancia de línea una estrella balanceada con un resistor de 24 Ω y una reactancia de $-j15\,\Omega$ en serie de cada borne $A$, $B$, $C$ al neutro $N$.
Se piden las corrientes de línea $\mathbf{I}_{aA}$, $\mathbf{I}_{bB}$ e $\mathbf{I}_{cC}$.

*Ecuaciones.*
El generador en delta equivale a una estrella con $\mathbf{V}_{an} = \mathbf{V}_{ab}/(\sqrt{3}\angle 30^\circ)$, y el equivalente por fase da

$$
\mathbf{I}_{aA} = \frac{\mathbf{V}_{an}}{\mathbf{Z}_Y}, \qquad \mathbf{Z}_Y = 24 - j15 = 28.3019\angle -32.0054^\circ\,\Omega
$$

*Solución.*
$\mathbf{V}_{an} = 125\angle 0^\circ/(\sqrt{3}\angle 30^\circ) = 72.1688\angle -30^\circ\,\text{V}$ y

$$
\mathbf{I}_{aA} = \frac{72.1688\angle -30^\circ}{28.3019\angle -32.0054^\circ} = 2.54996\angle 2.00538^\circ\,\text{A}
$$

$$
\mathbf{I}_{bB} = 2.55\angle -117.99^\circ\,\text{A}, \qquad \mathbf{I}_{cC} = 2.55\angle 122.01^\circ\,\text{A}
$$

*Verificación.*
Potencia promedio de dos maneras: en los resistores, $3 \cdot 2.54996^2 \cdot 24 = 468.165\,\text{W}$; con las magnitudes de línea, $\sqrt{3} \cdot 125 \cdot 2.54996 \cdot \cos 32.0054^\circ = 468.165\,\text{W}$.
La potencia compleja que entrega el generador, $3\mathbf{V}_{an}\mathbf{I}_{aA}^* = 468.165 - j292.603\,\text{VA}$, tiene la reactiva de los capacitores, $-3 \cdot 2.54996^2 \cdot 15$.
La netlist de la caja simula el generador en delta y la estrella.
