*Planteo.*
En la figura 12.70, una fuente en delta balanceada de 240 V eficaces, secuencia abc ($\mathbf{V}_{ab} = 240\angle 10^\circ$, $\mathbf{V}_{bc} = 240\angle -110^\circ$, $\mathbf{V}_{ca} = 240\angle 130^\circ\,\text{V}$), con $0.2 + j1\,\Omega$ en serie con cada fuente, alimenta por líneas de $0.6 + j0.5\,\Omega$ una delta de $30 - j20\,\Omega$ por rama.
Se piden las corrientes de línea $\mathbf{I}_{aA}$, $\mathbf{I}_{bB}$, $\mathbf{I}_{cC}$.

*Ecuaciones.*
La fuente con su impedancia interna pasa a una estrella equivalente, $\mathbf{V}_{an} = \mathbf{V}_{ab}/(\sqrt{3}\angle 30^\circ) = 138.564\angle -20^\circ\,\text{V}$ en serie con $\mathbf{Z}_s/3$, y la carga a estrella, $\mathbf{Z}/3$.
El equivalente por fase es

$$
\mathbf{I}_{aA} = \frac{\mathbf{V}_{an}}{\mathbf{Z}_s/3 + \mathbf{Z}_l + \mathbf{Z}/3}
$$

*Solución.*
$\mathbf{Z}_s/3 + \mathbf{Z}_l + \mathbf{Z}/3 = (0.0667 + j0.3333) + (0.6 + j0.5) + (10 - j6.6667) = 10.6667 - j5.83333 = 12.1575\angle -28.6731^\circ\,\Omega$:

$$
\mathbf{I}_{aA} = \frac{138.564\angle -20^\circ}{12.1575\angle -28.6731^\circ} = 11.3974\angle 8.67315^\circ\,\text{A}
$$

$$
\mathbf{I}_{bB} = 11.3974\angle -111.327^\circ\,\text{A}, \qquad \mathbf{I}_{cC} = 11.3974\angle 128.673^\circ\,\text{A}
$$

*Verificación.*
Análisis nodal de la red completa, con las tres fuentes en delta y sus impedancias internas reales (los bornes $a$, $b$, $c$ y los vértices $A$, $B$, $C$ como nodos): da las mismas tres corrientes.
Balance de potencia: las fuentes entregan $3\mathbf{V}_{an}\mathbf{I}_{aA}^* = 4156.81 - j2273.26\,\text{VA}$, que se reparten en las impedancias internas ($11.3974^2(0.2 + j1) = 25.9801 + j129.9\,\text{VA}$, porque cada fuente lleva $I_L/\sqrt{3}$), las líneas ($233.821 + j194.851\,\text{VA}$) y la carga, cuyas ramas llevan $6.58028\,\text{A}$ ($3897.01 - j2598.01\,\text{VA}$).
La respuesta impresa en el apéndice G, 11.02∠12° A, 11.02∠−108° A y 11.02∠132° A, no se obtiene ni omitiendo la impedancia de la fuente o la de la línea.
La netlist de la caja simula la fuente en delta.
