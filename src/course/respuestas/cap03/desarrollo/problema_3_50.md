*Planteo.*
Es el circuito del problema 3.17, resuelto ahora por lazos; se llaman $T$ al conductor superior, $A$ al nodo entre el resistor de 4 Ω y la fuente de 60 V (terminal $+$ arriba) y $B$ al nodo entre el resistor de 10 Ω, el de 2 Ω y la fuente dependiente $3i_o$, que apunta hacia arriba.
Los lazos giran en sentido horario: $i_1$ arriba a la izquierda (4 Ω, 2 Ω y 10 Ω), $i_2$ abajo a la izquierda (60 V, 10 Ω y la fuente dependiente) e $i_3$ a la derecha (la fuente dependiente, 2 Ω y 8 Ω).
La corriente $i_o$ sube por el resistor de 4 Ω y recorre el conductor superior hacia la derecha; sólo el lazo 1 pasa por ese resistor, así que $i_o = i_1$.

*Ecuaciones.*
Por la fuente dependiente $i_2$ baja e $i_3$ sube: $i_3 - i_2 = 3 i_o = 3 i_1$, y los lazos 2 y 3 forman un superlazo.
LTK en el lazo 1 y en el superlazo (60 V, 10 Ω, 2 Ω y 8 Ω), con las caídas en el sentido del lazo:

$$
\begin{aligned}
\text{lazo 1:}\quad & 4 i_1 + 2 (i_1 - i_3) + 10 (i_1 - i_2) = 0 \\
\text{superlazo:}\quad & -60 + 10 (i_2 - i_1) + 2 (i_3 - i_1) + 8 i_3 = 0
\end{aligned}
$$

es decir $16 i_1 - 10 i_2 - 2 i_3 = 0$ y $-12 i_1 + 10 i_2 + 10 i_3 = 60$.

*Solución.*
Con $i_3 = i_2 + 3 i_1$, el lazo 1 queda $10 i_1 - 12 i_2 = 0$, es decir $i_2 = \frac{5}{6} i_1$, y el superlazo, $18 i_1 + 20 i_2 = 60$.
Al reemplazar: $\left(18 + \frac{50}{3}\right) i_1 = \frac{104}{3} i_1 = 60$:

$$
i_o = i_1 = \frac{180}{104} = \frac{45}{26} = 1.731\,\text{A}
$$

Las otras corrientes de lazo son $i_2 = 75/52 = 1.4423\,\text{A}$ e $i_3 = 345/52 = 6.6346\,\text{A}$.

*Verificación.*
El problema 3.17 obtiene el mismo valor por análisis nodal, con $v_T = 690/13 = 53.077\,\text{V}$.
Por lazos, el resistor de 8 Ω sólo lleva $i_3$, así que $v_T = 8 \cdot 345/52 = 53.077\,\text{V}$, y la corriente que sube por el de 4 Ω es $(60 - 53.077)/4 = 1.731\,\text{A}$.
