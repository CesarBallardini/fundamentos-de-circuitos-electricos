*Planteo.*
En la figura 8.119, el nodo superior $T$ une el borne $+$ de la fuente de 12 V, el resistor de 10 Ω y el borne $+$ de la fuente de 24 V, que baja por la derecha a la línea inferior.
El borne $-$ de la fuente de 12 V es el nodo $A$, del que baja el resistor de 4 Ω; el de 10 Ω baja de $T$ al nodo $B$, del que baja el inductor de 2 H; el capacitor de 0.5 F une $A$ con $B$.
Se pide el circuito dual.

*Ecuaciones.*
El circuito tiene tres mallas, recorridas en sentido horario: la 1 arriba a la izquierda (12 V, 10 Ω, 0.5 F), la 2 abajo a la izquierda (0.5 F, 4 Ω, 2 H) y la 3 a la derecha (10 Ω, 2 H, 24 V).
El dual tiene un nodo por malla y la referencia por el exterior; cada elemento une los nodos de las dos mallas que separa, reemplazado por su dual: $R \to 1/R$ en ohms, $L$ en henrys $\to$ $C$ en farads con el mismo número, $C \to L$, una fuente de tensión $\to$ una fuente de corriente y viceversa.
La fuente de 12 V sube en la malla 1 (de $-$ a $+$ en sentido horario): su dual entra en el nodo 1.
La de 24 V baja en la malla 3 (el sentido horario la recorre de $+$ a $-$): su dual sale del nodo 3.

*Solución.*
El dual tiene:

- una fuente de 12 A que entra en el nodo 1 desde la referencia;
- 0.1 Ω entre los nodos 1 y 3 (dual del de 10 Ω);
- 0.5 H entre los nodos 1 y 2 (dual del capacitor de 0.5 F);
- 0.25 Ω entre el nodo 2 y la referencia (dual del de 4 Ω);
- 2 F entre los nodos 2 y 3 (dual del inductor de 2 H);
- una fuente de 24 A que sale del nodo 3 hacia la referencia.

*Verificación.*
Las ecuaciones de malla del original,

$$
10(i_1 - i_3) + 2\int (i_1 - i_2)\,dt = 12,
\qquad
2\int (i_2 - i_1)\,dt + 4i_2 + 2\,\frac{d(i_2 - i_3)}{dt} = 0,
\qquad
10(i_3 - i_1) + 2\,\frac{d(i_3 - i_2)}{dt} = -24
$$

coinciden con las de nodo del dual,

$$
\frac{v_1 - v_3}{0.1} + \frac{1}{0.5}\int (v_1 - v_2)\,dt = 12,
\qquad
\frac{1}{0.5}\int (v_2 - v_1)\,dt + \frac{v_2}{0.25} + 2\,\frac{d(v_2 - v_3)}{dt} = 0,
\qquad
\frac{v_3 - v_1}{0.1} + 2\,\frac{d(v_3 - v_2)}{dt} = -24
$$

con $v_k$ en lugar de $i_k$.
La prueba de la solución lo comprueba resolviendo los dos circuitos en el dominio de $s$ para tres valores de $s$.
