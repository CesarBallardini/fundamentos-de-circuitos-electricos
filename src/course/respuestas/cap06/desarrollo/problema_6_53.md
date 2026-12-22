*Planteo.*
En la figura 6.75, el terminal $a$ llega por 6 mH al vértice superior izquierdo del triángulo, $N_1$, y el terminal $b$ por 10 mH al vértice inferior izquierdo, $N_4$; el vértice derecho es $N_3$.
Los lados del triángulo son: $N_1$-$N_4$ con 8 mH, $N_1$-$N_3$ con 5 mH y $N_3$-$N_4$ con 6 mH.
Por fuera, $N_1$ va por 8 mH a la esquina superior derecha $N_2$ y de ahí por 12 mH a $N_3$; $N_3$ baja por 4 mH a la esquina inferior derecha $N_5$, que vuelve por 8 mH a $N_4$.
Se pide $L_{eq}$ entre $a$ y $b$.

*Ecuaciones.*
Reglas de serie (suma) y de paralelo (producto sobre suma).

*Solución.*
Entre $N_1$ y $N_3$: $8 + 12 = 20\,\text{mH}$ en paralelo con 5 mH:

$$
\frac{5 \cdot 20}{25} = 4\,\text{mH}
$$

Entre $N_3$ y $N_4$: $4 + 8 = 12\,\text{mH}$ en paralelo con 6 mH, $72/18 = 4\,\text{mH}$.
Entre $N_1$ y $N_4$: $4 + 4 = 8\,\text{mH}$ en paralelo con 8 mH, 4 mH.
Con los reactores de los terminales:

$$
L_{eq} = 6 + 4 + 10 = 20\,\text{mH}
$$

*Verificación.*
El análisis nodal de la red con una corriente que entra por $a$ y crece a 1 A/s (pesos $1/L$, $b$ como referencia) da $v_a = 20\,\text{mV}$, $v_{N_1} = 14$, $v_{N_3} = 12$ y $v_{N_4} = 10\,\text{mV}$.
El lado $N_1$-$N_4$ de 8 mH lleva $4/8 = 0.5\,\text{A/s}$ y el camino por $N_3$ otros 0.5 A/s, que suman el 1 A/s del terminal.
