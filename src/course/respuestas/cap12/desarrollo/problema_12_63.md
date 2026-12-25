*Planteo.*
En la figura 12.69, una fuente en estrella de secuencia abc con $\mathbf{V}_{an} = 220\angle 0^\circ\,\text{V}$ eficaces alimenta, por líneas de $\mathbf{Z}_l = 2 + j1\,\Omega$, una delta desbalanceada: $\mathbf{Z}_1 = 40 + j20\,\Omega$ entre $A$ y $B$, $\mathbf{Z}_2 = 50 - j30\,\Omega$ entre $B$ y $C$, y $\mathbf{Z}_3 = 25\,\Omega$ entre $A$ y $C$.
Se piden las corrientes $\mathbf{I}_{aA}$ e $\mathbf{I}_{AC}$.
Errata del enunciado: la figura rotula Z1 a las impedancias de línea; se toma $\mathbf{Z}_l = 2 + j1\,\Omega$, el dato del enunciado.

*Ecuaciones.*
Las incógnitas son las tensiones de $A$, $B$, $C$ respecto del neutro $n$ de la fuente; la LCK en cada vértice da la matriz de admitancias

$$
\begin{bmatrix} 0.46 - j0.21 & -0.02 + j0.01 & -0.04 \\ -0.02 + j0.01 & 0.434706 - j0.201176 & -0.0147059 - j0.00882353 \\ -0.04 & -0.0147059 - j0.00882353 & 0.454706 - j0.191176 \end{bmatrix} \begin{bmatrix} \mathbf{V}_A \\ \mathbf{V}_B \\ \mathbf{V}_C \end{bmatrix} = \frac{1}{\mathbf{Z}_l}\begin{bmatrix} \mathbf{V}_{an} \\ \mathbf{V}_{bn} \\ \mathbf{V}_{cn} \end{bmatrix}
$$

con $1/\mathbf{Z}_l = 0.4 - j0.2\,\text{S}$; luego $\mathbf{I}_{aA} = (\mathbf{V}_{an} - \mathbf{V}_A)/\mathbf{Z}_l$ e $\mathbf{I}_{AC} = (\mathbf{V}_A - \mathbf{V}_C)/\mathbf{Z}_3$.

*Solución.*
$\mathbf{V}_A = 178.496\angle -1.27577^\circ\,\text{V}$, $\mathbf{V}_B = 203.7\angle -121.494^\circ\,\text{V}$ y $\mathbf{V}_C = 191.716\angle 112.07^\circ\,\text{V}$:

$$
\mathbf{I}_{aA} = 17.4141 - j6.71996 = 18.6657\angle -21.1013^\circ\,\text{A}, \qquad \mathbf{I}_{AC} = 10.0195 - j7.26567 = 12.3766\angle -35.9478^\circ\,\text{A}
$$

*Verificación.*
LCK en $A$: $\mathbf{I}_{AB} = (\mathbf{V}_A - \mathbf{V}_B)/\mathbf{Z}_1 = 7.39456 + j0.545703\,\text{A}$, y $\mathbf{I}_{AB} + \mathbf{I}_{AC} = \mathbf{I}_{aA}$; las tres corrientes de línea suman cero.
Balance de potencia: la fuente entrega $9319.42 + j728.776\,\text{VA}$; las líneas absorben $1457.93 + j728.965\,\text{VA}$ y la delta $7861.49 - j0.18882\,\text{VA}$.
La respuesta impresa en el apéndice G, 18.67∠158.9° A y 12.38∠144.1° A, tiene los módulos hallados pero 180° de más, como si las fuentes estuvieran invertidas.
La netlist de la caja simula la red completa.
