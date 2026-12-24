*Planteo.*
En la figura 8.120, tres resistores bajan de la línea superior: 10 Ω a la izquierda, 20 Ω en el centro y 30 Ω a la derecha, hasta un travesaño horizontal que lleva la fuente de 60 V ($+$ a la izquierda) entre la columna izquierda y la central, y la de 120 V ($+$ a la derecha) entre la central y la derecha.
Del travesaño bajan a la línea inferior el inductor de 4 H (izquierda), el capacitor de 1 F (centro) y la fuente de 2 A (derecha, flecha hacia arriba).
Se pide el circuito dual.

*Ecuaciones.*
El circuito tiene cuatro mallas, recorridas en sentido horario: 1 arriba a la izquierda (10 Ω, 20 Ω, 60 V), 2 arriba a la derecha (20 Ω, 30 Ω, 120 V), 3 abajo a la izquierda (60 V, 4 H, 1 F) y 4 abajo a la derecha (120 V, 1 F, 2 A).
El dual tiene un nodo por malla y la referencia por el exterior; cada elemento une los nodos de las dos mallas que separa, reemplazado por su dual: $R \to 1/R$, $L \to C$ y $C \to L$ con el mismo número, y las fuentes de tensión y de corriente se intercambian.
La de 60 V sube en la malla 1 (el sentido horario la recorre de derecha a izquierda, de $-$ a $+$) y baja en la 3: su dual va del nodo 3 al 1.
La de 120 V sube en la malla 4 (de izquierda a derecha, de $-$ a $+$) y baja en la 2: su dual va del nodo 2 al 4.
La de 2 A va contra el sentido horario de la malla 4 ($i_4 = -2\,\text{A}$): su dual es una fuente de 2 V con el $+$ en la referencia.

*Solución.*
El dual tiene:

- 0.1 Ω entre el nodo 1 y la referencia, 0.05 Ω entre los nodos 1 y 2, y 0.03333 Ω entre el nodo 2 y la referencia (duales de 10, 20 y 30 Ω);
- una fuente de 60 A del nodo 3 al nodo 1 y otra de 120 A del nodo 2 al nodo 4;
- 4 F entre el nodo 3 y la referencia (dual del inductor de 4 H) y 1 H entre los nodos 3 y 4 (dual del capacitor de 1 F);
- una fuente de 2 V entre el nodo 4 ($-$) y la referencia ($+$), es decir, $v_4 = -2\,\text{V}$.

*Verificación.*
Las ecuaciones de malla del original,

$$
10i_1 + 20(i_1 - i_2) = 60,
\qquad
20(i_2 - i_1) + 30i_2 = -120,
\qquad
4\,\frac{di_3}{dt} + \int (i_3 - i_4)\,dt = -60,
\qquad
i_4 = -2
$$

coinciden con las de nodo del dual,

$$
\frac{v_1}{0.1} + \frac{v_1 - v_2}{0.05} = 60,
\qquad
\frac{v_2 - v_1}{0.05} + \frac{v_2}{1/30} = -120,
\qquad
4\,\frac{dv_3}{dt} + \frac{1}{1}\int (v_3 - v_4)\,dt = -60,
\qquad
v_4 = -2
$$

con $v_k$ en lugar de $i_k$.
La prueba de la solución lo comprueba resolviendo los dos circuitos en el dominio de $s$ para tres valores de $s$.
