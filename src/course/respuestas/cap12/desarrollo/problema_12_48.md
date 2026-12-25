*Planteo.*
En el esquema, una fuente en estrella de secuencia abc con $\mathbf{V}_{an} = 240\angle 0^\circ\,\text{V}$ eficaces alimenta, por líneas de $\mathbf{Z}_l = 2 + j3\,\Omega$, una delta desbalanceada con $\mathbf{Z}_{AB} = 40 + j15\,\Omega$, $\mathbf{Z}_{BC} = 60\,\Omega$ y $\mathbf{Z}_{CA} = 18 - j12\,\Omega$.
Se piden a) las corrientes de línea $\mathbf{I}_{aA}$, $\mathbf{I}_{bB}$, $\mathbf{I}_{cC}$ y b) la potencia compleja que entrega la fuente.

*Ecuaciones.*
Con la carga desbalanceada no vale el equivalente por fase; las incógnitas son las tensiones de los vértices $A$, $B$, $C$ respecto del neutro $n$ de la fuente.
La LCK en $A$ (y en $B$, $C$ del mismo modo) iguala la corriente que llega por la línea con la que sale por las dos ramas de la delta:

$$
\frac{\mathbf{V}_{an} - \mathbf{V}_A}{\mathbf{Z}_l} = \frac{\mathbf{V}_A - \mathbf{V}_B}{\mathbf{Z}_{AB}} + \frac{\mathbf{V}_A - \mathbf{V}_C}{\mathbf{Z}_{CA}}
$$

Las admitancias son $1/\mathbf{Z}_l = 0.153846 - j0.230769\,\text{S}$, $1/\mathbf{Z}_{AB} = 0.0219178 - j0.00821918\,\text{S}$, $1/\mathbf{Z}_{BC} = 0.0166667\,\text{S}$ y $1/\mathbf{Z}_{CA} = 0.0384615 + j0.025641\,\text{S}$.
Las corrientes de línea son $\mathbf{I}_{aA} = (\mathbf{V}_{an} - \mathbf{V}_A)/\mathbf{Z}_l$, etc., y $\mathbf{S} = \sum \mathbf{V}_{xn}\mathbf{I}_{xX}^*$.

*Solución.*
El sistema de tres ecuaciones da

$$
\mathbf{V}_A = 186.616\angle -18.9451^\circ\,\text{V}, \qquad \mathbf{V}_B = 208.705\angle -125.943^\circ\,\text{V}, \qquad \mathbf{V}_C = 235.821\angle 103.238^\circ\,\text{V}
$$

a) Las corrientes de línea son

$$
\mathbf{I}_{aA} = 24.3407\angle -12.6513^\circ\,\text{A}, \qquad \mathbf{I}_{bB} = 10.8054\angle -142.621^\circ\,\text{A}, \qquad \mathbf{I}_{cC} = 19.2697\angle 141.897^\circ\,\text{A}
$$

b) La potencia de la fuente es

$$
\mathbf{S} = 240\angle 0^\circ\,\mathbf{I}_{aA}^* + 240\angle -120^\circ\,\mathbf{I}_{bB}^* + 240\angle 120^\circ\,\mathbf{I}_{cC}^* = 12384.8 + j552.141\,\text{VA}
$$

*Verificación.*
Las tres corrientes de línea suman cero, como corresponde a una red de tres hilos: $23.7498 - j5.33104 - 8.58631 - j6.55984 - 15.1634 + j11.8909 = 0$.
Corrientes de la delta: $\mathbf{I}_{AB} = 7.44499\angle -0.632562^\circ\,\text{A}$, $\mathbf{I}_{BC} = 6.73946\angle -99.7539^\circ\,\text{A}$ e $\mathbf{I}_{CA} = 17.1292\angle 162.156^\circ\,\text{A}$; la LCK en $A$, $\mathbf{I}_{AB} - \mathbf{I}_{CA} = \mathbf{I}_{aA}$, se cumple.
Balance de potencia: las líneas absorben $(24.3407^2 + 10.8054^2 + 19.2697^2)(2 + j3) = 2161.10 + j3241.65\,\text{VA}$ y la delta $\sum |\mathbf{I}|^2\mathbf{Z} = 10223.7 - j2689.51\,\text{VA}$; la suma es la $\mathbf{S}$ de la fuente.
La netlist de la caja simula la fuente, las líneas y la delta.
