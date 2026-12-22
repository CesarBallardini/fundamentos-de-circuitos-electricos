*Planteo.*
En la figura 6.78 todos los reactores valen $L$.
El arco de la izquierda es un conductor que une la esquina superior izquierda, el extremo izquierdo del reactor horizontal de ese lado y la esquina inferior izquierda, donde está el terminal izquierdo: forman un solo nodo, $I$; lo mismo pasa a la derecha con el nodo $D$, el del terminal derecho.
El nodo interior izquierdo, $M_I$, está unido a $I$ por tres reactores (el vertical de arriba, el vertical de abajo y el horizontal), y el derecho, $M_D$, a $D$ por otros tres.
Además, un reactor une $I$ con $D$ por arriba y otro une $M_I$ con $M_D$ en el centro.
Se pide $L_{eq}$ entre los terminales.

*Ecuaciones.*
Reglas de serie (suma) y de paralelo (inversa de la suma de inversas).

*Solución.*
Cada grupo de tres reactores en paralelo vale $L/3$; el camino por el centro es

$$
\frac{L}{3} + L + \frac{L}{3} = \frac{5L}{3}
$$

en paralelo con el reactor de arriba:

$$
L_{eq} = \frac{L \cdot 5L/3}{L + 5L/3} = \frac{5}{8}L = 0.625L
$$

*Verificación.*
Con $L = 1\,\text{H}$ y una corriente que crece a 1 A/s, la tensión entre terminales es 0.625 V; el reactor de arriba toma 0.625 A/s y el camino del centro $0.625/(5/3) = 0.375\,\text{A/s}$, que suman 1 A/s.
Dentro de ese camino, cada grupo de $L/3$ tiene $0.125\,\text{V}$ y el reactor central $0.375\,\text{V}$: $0.125 + 0.375 + 0.125 = 0.625\,\text{V}$.
