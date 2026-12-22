*Planteo.*
En la figura 6.76, el terminal $a$ sube por el reactor de 4 H hasta el conductor vertical de la izquierda, el nodo $P$.
De $P$ salen el reactor de 9 H (arriba, hacia la esquina superior derecha) y el de 10 H (hacia un nodo $Q$); el cable horizontal que pasa bajo el 10 H une $P$ con $Q$, así que los dos extremos del 10 H son el mismo nodo.
De $Q$ bajan el reactor de 6 H hasta la línea inferior, que es el terminal $b$, y el de 12 H en diagonal hasta la esquina inferior derecha, también en $b$; el de 3 H baja de la esquina superior derecha a esa misma esquina.
Se pide $L_{eq}$ entre $a$ y $b$.

*Ecuaciones.*
Un reactor con sus dos terminales en el mismo nodo no tiene tensión y no interviene; el resto se reduce con las reglas de serie (suma) y paralelo (inversa de la suma de inversas).

*Solución.*
Entre $P$ y $b$ quedan en paralelo el de 6 H, el de 12 H y la rama $9 + 3 = 12\,\text{H}$:

$$
\frac{1}{L_{Pb}} = \frac{1}{6} + \frac{1}{12} + \frac{1}{12} = \frac{4}{12}\,\text{H}^{-1}
\quad\Rightarrow\quad
L_{Pb} = 3\,\text{H}
$$

En serie con el de 4 H:

$$
L_{eq} = 4 + 3 = 7\,\text{H}
$$

*Verificación.*
Con una corriente que entra por $a$ y crece a 1 A/s, $v_{Pb} = 3\,\text{V}$: el de 6 H toma 0.5 A/s, el de 12 H 0.25 A/s y la rama de 9 H y 3 H otros 0.25 A/s, que suman 1 A/s; $v_{ab} = 4 + 3 = 7\,\text{V}$.
La netlist de la caja, que incluye el reactor de 10 H en corto, da el mismo valor.
