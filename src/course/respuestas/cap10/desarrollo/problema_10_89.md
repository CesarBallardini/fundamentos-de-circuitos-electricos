*Planteo.*
En la figura 10.131, la fuente $\mathbf{V}_{en}$ ($+$ arriba) entrega $\mathbf{I}_{en}$ a un nodo de entrada unido a las entradas no inversoras de los dos amplificadores.
En cadena desde la referencia: $R_1$ hasta el nodo $n_1$, entrada inversora del primer amplificador; $R_2$ hasta su salida $n_2$; $R_3$ hasta el nodo $n_3$, entrada inversora del segundo; $C$ hasta su salida $n_4$, y $R_4$ de $n_4$ al nodo de entrada.
Se pide demostrar que $\mathbf{Z}_{en} = \mathbf{V}_{en}/\mathbf{I}_{en} = j\omega L_{eq}$ con $L_{eq} = R_1R_3R_4C/R_2$.

*Ecuaciones.*
Con amplificadores ideales, cada entrada inversora copia la tensión de la no inversora, $\mathbf{V}_{n1} = \mathbf{V}_{n3} = \mathbf{V}_{en}$, y no toma corriente.
LCK en $n_1$ y en $n_3$, y la corriente de entrada, que sólo puede pasar por $R_4$:

$$
\frac{\mathbf{V}_{en}}{R_1} = \frac{\mathbf{V}_{n2} - \mathbf{V}_{en}}{R_2},
\qquad
\frac{\mathbf{V}_{n2} - \mathbf{V}_{en}}{R_3} = j\omega C(\mathbf{V}_{en} - \mathbf{V}_{n4}),
\qquad
\mathbf{I}_{en} = \frac{\mathbf{V}_{en} - \mathbf{V}_{n4}}{R_4}
$$

*Solución.*
La primera da $\mathbf{V}_{n2} - \mathbf{V}_{en} = \mathbf{V}_{en}R_2/R_1$; la segunda, $\mathbf{V}_{en} - \mathbf{V}_{n4} = \mathbf{V}_{en}R_2/(j\omega CR_1R_3)$, y la tercera

$$
\mathbf{I}_{en} = \frac{R_2\,\mathbf{V}_{en}}{j\omega CR_1R_3R_4}
\quad\Rightarrow\quad
\mathbf{Z}_{en} = \frac{\mathbf{V}_{en}}{\mathbf{I}_{en}} = j\omega\,\frac{R_1R_3R_4}{R_2}\,C = j\omega L_{eq}
$$

*Verificación.*
Unidades: $R_1R_3R_4C/R_2$ tiene las de $\Omega \cdot (\Omega\,\text{F}) = \Omega\,\text{s} = \text{H}$.
Ejemplo numérico de la respuesta: con $R_1 = R_2 = R_3 = R_4 = 1\,\text{k}\Omega$, $C = 1\,\mu\text{F}$ y $\omega = 1000\,\text{rad/s}$, $L_{eq} = 1\,\text{H}$; con $\mathbf{V}_{en} = 1\,\text{V}$, $\mathbf{V}_{n2} = 2\,\text{V}$, $\mathbf{V}_{en} - \mathbf{V}_{n4} = 1/(j1) = -j1\,\text{V}$, $\mathbf{I}_{en} = -j1\,\text{mA}$ y $\mathbf{Z}_{en} = j1000\,\Omega$.
La netlist de la caja simula ese ejemplo con los amplificadores como fuentes controladas y da $j1000\,\Omega$.
