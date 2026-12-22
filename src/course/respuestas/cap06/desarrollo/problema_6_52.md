*Planteo.*
En la figura 6.74, el terminal superior llega al nodo $P$ de la izquierda y el inferior al nodo $Q$ de abajo a la izquierda; el reactor de 5 H une $P$ con $Q$.
De $P$ a un nodo $R$ de la derecha hay dos caminos en paralelo: el reactor de 10 H (arriba) y los de 4 H y 6 H en serie (en el medio).
De $R$ bajan el reactor de 3 H y, por la línea inferior, el de 7 H, que vuelve a $Q$.
Se pide $L_{eq}$ entre los terminales.

*Ecuaciones.*
Reglas de serie (suma) y de paralelo (producto sobre suma para dos).

*Solución.*
Entre $P$ y $R$: $4 + 6 = 10\,\text{H}$ en paralelo con 10 H da 5 H.
El camino de $P$ a $Q$ por la derecha vale $5 + 3 + 7 = 15\,\text{H}$, en paralelo con el de 5 H:

$$
L_{eq} = \frac{15 \cdot 5}{15 + 5} = \frac{75}{20} = 3.75\,\text{H}
$$

*Verificación.*
Con una corriente que entra por $P$ y crece a 1 A/s, $v_{PQ} = 3.75\,\text{V}$: el reactor de 5 H toma $0.75\,\text{A/s}$ y el camino de 15 H, $0.25\,\text{A/s}$.
Por el análisis nodal de la red (pesos $1/L$), $v_R = 2.5\,\text{V}$ y la unión de 4 H y 6 H queda en $3.25\,\text{V}$; los dos caminos de $P$ a $R$ llevan $1.25/10 = 0.125\,\text{A/s}$ cada uno, que suman los 0.25 A/s de la rama.
