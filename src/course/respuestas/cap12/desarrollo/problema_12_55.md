*Planteo.*
En la figura 12.62, una red trifásica de 240 V eficaces de línea en secuencia abc alimenta una delta desbalanceada: $j25\,\Omega$ entre $A$ y $B$, $30\angle 30^\circ\,\Omega$ entre $B$ y $C$, y $40\,\Omega$ entre $C$ y $A$.
Se piden las corrientes de fase y la potencia compleja total.

*Ecuaciones.*
Se toma $\mathbf{V}_{AB} = 240\angle 0^\circ\,\text{V}$ como referencia, así que $\mathbf{V}_{BC} = 240\angle -120^\circ$ y $\mathbf{V}_{CA} = 240\angle 120^\circ\,\text{V}$; sin impedancia de línea, cada rama recibe su tensión de línea:

$$
\mathbf{I}_{AB} = \frac{\mathbf{V}_{AB}}{j25}, \quad \mathbf{I}_{BC} = \frac{\mathbf{V}_{BC}}{30\angle 30^\circ}, \quad \mathbf{I}_{CA} = \frac{\mathbf{V}_{CA}}{40}, \qquad \mathbf{S} = \sum \mathbf{V}\mathbf{I}^*
$$

*Solución.*

$$
\mathbf{I}_{AB} = 9.6\angle -90^\circ\,\text{A}, \qquad \mathbf{I}_{BC} = 8\angle -150^\circ\,\text{A}, \qquad \mathbf{I}_{CA} = 6\angle 120^\circ\,\text{A}
$$

Cada rama absorbe $V^2/\mathbf{Z}^*$: $j2304\,\text{VA}$ la bobina, $1662.77 + j960\,\text{VA}$ la rama BC y $1440\,\text{W}$ el resistor, así que

$$
\mathbf{S} = 3102.77 + j3264 = 4503.43\angle 46.4506^\circ\,\text{VA}
$$

$\mathbf{S}$ no depende de la tensión elegida como referencia.

*Verificación.*
Corrientes de línea por la LCK en los vértices: $\mathbf{I}_{aA} = \mathbf{I}_{AB} - \mathbf{I}_{CA} = 3 - j14.7962\,\text{A}$, $\mathbf{I}_{bB} = -6.9282 + j5.6\,\text{A}$ e $\mathbf{I}_{cC} = 3.9282 + j9.19615\,\text{A}$, que suman cero.
Con ellas y $C$ como referencia (dos wattímetros), $\mathbf{V}_{AC}\mathbf{I}_{aA}^* + \mathbf{V}_{BC}\mathbf{I}_{bB}^* = 3102.77 + j3264\,\text{VA}$, la misma $\mathbf{S}$.
La netlist de la caja simula la delta.
