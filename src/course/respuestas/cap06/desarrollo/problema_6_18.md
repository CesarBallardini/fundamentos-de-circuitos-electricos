*Planteo.*
En la figura 6.52 todos los capacitores son de 4 µF.
Arriba, dos capacitores en paralelo unen el nodo izquierdo $L$ con el derecho $R$.
Del nodo $L$ al terminal izquierdo hay un capacitor directo (el vertical interior) y un camino de dos en serie (el vertical exterior y el horizontal inferior); del nodo $R$ al terminal derecho, lo mismo.
Se pide $C_{eq}$ entre los dos terminales.

*Ecuaciones.*
Cada lado es un capacitor en paralelo con dos en serie, y el centro son dos en paralelo; las tres partes quedan en serie:

$$
C_{lado} = C + \frac{C}{2}, \qquad C_{centro} = 2C, \qquad \frac{1}{C_{eq}} = \frac{2}{C_{lado}} + \frac{1}{C_{centro}}
$$

*Solución.*
Con $C = 4\,\mu\text{F}$: $C_{lado} = 4 + 2 = 6\,\mu\text{F}$ y $C_{centro} = 8\,\mu\text{F}$.

$$
\frac{1}{C_{eq}} = \frac{1}{6} + \frac{1}{8} + \frac{1}{6} = \frac{11}{24}\,\mu\text{F}^{-1}
\quad\Rightarrow\quad
C_{eq} = \frac{24}{11} = 2.1818\,\mu\text{F}
$$

*Verificación.*
Con 24 V entre los terminales, la carga común es $24 \cdot 24/11 = 52.364\,\mu\text{C}$: 8.727 V en cada lado y 6.545 V en el centro, que suman $2 \cdot 8.727 + 6.545 = 24\,\text{V}$.
La netlist de la caja mide la misma capacitancia.
