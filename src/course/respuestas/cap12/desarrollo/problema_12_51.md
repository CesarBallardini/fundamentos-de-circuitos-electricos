*Planteo.*
En la figura 12.60, una fuente en delta de 240 V eficaces se une directamente, sin impedancia de línea, a una delta desbalanceada: $\mathbf{Z}_1 = 8 + j6\,\Omega$ entre $A$ y $B$, $\mathbf{Z}_2 = 4.2 - j2.2\,\Omega$ entre $B$ y $C$, y $\mathbf{Z}_3 = 10\,\Omega$ entre $C$ y $A$.
Se piden a) las corrientes de fase $\mathbf{I}_{AB}$, $\mathbf{I}_{BC}$, $\mathbf{I}_{CA}$ y b) las corrientes de línea $\mathbf{I}_{aA}$, $\mathbf{I}_{bB}$, $\mathbf{I}_{cC}$.

*Ecuaciones.*
Por las polaridades de la figura, $\mathbf{V}_{ab} = 240\angle 0^\circ\,\text{V}$ y $\mathbf{V}_{ca} = 240\angle -120^\circ\,\text{V}$ (el + de esa fuente está en $c$); como la suma de las tres es nula, $\mathbf{V}_{bc} = 240\angle 120^\circ\,\text{V}$: la fuente está en secuencia acb.
Cada rama de la carga queda en paralelo con una fuente, así que la ley de Ohm da las corrientes de fase y la LCK en los vértices, las de línea:

$$
\mathbf{I}_{AB} = \frac{\mathbf{V}_{ab}}{\mathbf{Z}_1}, \quad \mathbf{I}_{BC} = \frac{\mathbf{V}_{bc}}{\mathbf{Z}_2}, \quad \mathbf{I}_{CA} = \frac{\mathbf{V}_{ca}}{\mathbf{Z}_3}, \qquad \mathbf{I}_{aA} = \mathbf{I}_{AB} - \mathbf{I}_{CA}, \quad \mathbf{I}_{bB} = \mathbf{I}_{BC} - \mathbf{I}_{AB}, \quad \mathbf{I}_{cC} = \mathbf{I}_{CA} - \mathbf{I}_{BC}
$$

*Solución.*
a) Con $\mathbf{Z}_1 = 10\angle 36.8699^\circ\,\Omega$ y $\mathbf{Z}_2 = 4.74131\angle -27.646^\circ\,\Omega$:

$$
\mathbf{I}_{AB} = 24\angle -36.8699^\circ\,\text{A}, \qquad \mathbf{I}_{BC} = 50.6189\angle 147.646^\circ\,\text{A}, \qquad \mathbf{I}_{CA} = 24\angle -120^\circ\,\text{A}
$$

b) En forma rectangular, $\mathbf{I}_{AB} = 19.2 - j14.4$, $\mathbf{I}_{BC} = -42.7607 + j27.0887$ e $\mathbf{I}_{CA} = -12 - j20.7846\,\text{A}$:

$$
\mathbf{I}_{aA} = 31.2 + j6.38461 = 31.8466\angle 11.5651^\circ\,\text{A}
$$

$$
\mathbf{I}_{bB} = -61.9607 + j41.4887 = 74.5684\angle 146.194^\circ\,\text{A}, \qquad \mathbf{I}_{cC} = 30.7607 - j47.8733 = 56.9041\angle -57.2774^\circ\,\text{A}
$$

*Verificación.*
Las corrientes de línea suman cero, como debe ser sin neutro.
Balance de potencia: la fuente entrega $\sum \mathbf{V}\mathbf{I}^* = 21129.6 - j2181.01\,\text{VA}$, y la parte real es la que disipan las resistencias, $24^2 \cdot 8 + 50.6189^2 \cdot 4.2 + 24^2 \cdot 10 = 21129.6\,\text{W}$.
La misma potencia sale de las corrientes de línea con $c$ como referencia, $\mathbf{V}_{ac}\mathbf{I}_{aA}^* + \mathbf{V}_{bc}\mathbf{I}_{bB}^* = 21129.6 - j2181.01\,\text{VA}$, que es lo que medirían dos wattímetros.
La netlist de la caja simula la fuente en delta y la carga.
