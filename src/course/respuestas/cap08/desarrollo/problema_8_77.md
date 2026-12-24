*Planteo.*
En la figura 8.121, el capacitor de 1 F, el inductor de 0.25 H y el resistor de 1 Ω están dentro de un recuadro, entre su cable superior y el inferior.
La vertical del inductor sigue hacia arriba hasta el cable que lleva al paralelo de la fuente de 5 A (flecha hacia la derecha) con el resistor de 2 Ω, y hacia abajo hasta la línea inferior; sus cruces rectos con los cables del recuadro son uniones, así que 1 F, 0.25 H y 1 Ω quedan en paralelo entre el nodo de la izquierda y la referencia.
Del paralelo de 5 A y 2 Ω, el resistor de 3 Ω y la fuente de 12 V ($+$ arriba) bajan por la derecha a la línea inferior.
Se pide dibujar el circuito dual.

*Ecuaciones.*
Con esa lectura, el circuito plano tiene cuatro mallas, recorridas en sentido horario: 1 entre el capacitor y el inductor, 2 entre el inductor y el de 1 Ω, 3 la central (1 Ω, 2 Ω, 3 Ω y 12 V) y 4 entre la fuente de 5 A y el de 2 Ω.
El dual tiene un nodo por malla y la referencia por el exterior; cada elemento une los nodos de las dos mallas que separa, reemplazado por su dual: $R \to 1/R$, $L \to C$ y $C \to L$ con el mismo número, y las fuentes de tensión y de corriente se intercambian.
La de 12 V baja en la malla 3 (el sentido horario la recorre de $+$ a $-$): su dual sale del nodo 3.
La de 5 A va en el sentido horario de la malla 4 ($i_4 = 5\,\text{A}$): su dual es una fuente de 5 V con el $+$ en el nodo 4.

*Solución.*
El dual tiene:

- 1 H entre el nodo 1 y la referencia (dual del capacitor de 1 F);
- 0.25 F entre los nodos 1 y 2 (dual del inductor de 0.25 H);
- 1 Ω entre los nodos 2 y 3 (dual del de 1 Ω);
- 0.5 Ω entre los nodos 3 y 4, y 0.3333 Ω entre el nodo 3 y la referencia (duales de 2 Ω y 3 Ω);
- una fuente de 12 A que sale del nodo 3 hacia la referencia;
- una fuente de 5 V con el $+$ en el nodo 4 y el $-$ en la referencia.

*Verificación.*
Las ecuaciones de malla del original,

$$
\int i_1\,dt + 0.25\,\frac{d(i_1 - i_2)}{dt} = 0,
\qquad
0.25\,\frac{d(i_2 - i_1)}{dt} + (i_2 - i_3) = 0,
\qquad
(i_3 - i_2) + 2(i_3 - i_4) + 3i_3 = -12,
\qquad
i_4 = 5
$$

coinciden con las de nodo del dual,

$$
\frac{1}{1}\int v_1\,dt + 0.25\,\frac{d(v_1 - v_2)}{dt} = 0,
\qquad
0.25\,\frac{d(v_2 - v_1)}{dt} + \frac{v_2 - v_3}{1} = 0,
\qquad
\frac{v_3 - v_2}{1} + \frac{v_3 - v_4}{0.5} + \frac{v_3}{1/3} = -12,
\qquad
v_4 = 5
$$

con $v_k$ en lugar de $i_k$.
La prueba de la solución lo comprueba resolviendo los dos circuitos en el dominio de $s$ para tres valores de $s$.
La figura G.22 del apéndice G del libro dibuja la fuente de 5 V con el $-$ en el nodo 4: la fuente de 5 A circula en el sentido horario de su malla, así que el $+$ va en el nodo 4 y $v_4 = 5\,\text{V}$, como pide la LTK de esa malla.
