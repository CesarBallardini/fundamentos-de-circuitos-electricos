*Planteo.*
El lazo $i_1$ (izquierda) pasa por la fuente de 12 V (terminal $+$ arriba) y la rama central, con el resistor de 2 Ω arriba, sobre el que se mide $v_o$ ($+$ arriba), y el de 4 Ω abajo.
El lazo $i_2$ (arriba a la derecha) pasa por el resistor de 2 Ω, el de 8 Ω y la fuente de 3 A, que apunta a la derecha.
El lazo $i_3$ (abajo a la derecha) pasa por la fuente de 3 A, el resistor de 4 Ω y la fuente dependiente $2v_o$ (terminal $+$ arriba).
Los tres giran en sentido horario, como en la figura; por el resistor de 2 Ω $i_1$ baja e $i_2$ sube, así que $v_o = 2 (i_1 - i_2)$.

*Ecuaciones.*
Por la fuente de 3 A, $i_2$ va hacia la izquierda e $i_3$ hacia la derecha: $i_3 - i_2 = 3$, y los lazos 2 y 3 forman un superlazo.
LTK en el lazo 1 y en el superlazo (2 Ω, 8 Ω, fuente dependiente y 4 Ω), con las caídas en el sentido del lazo; $i_3$ baja por la fuente dependiente de $+$ a $-$:

$$
\begin{aligned}
\text{lazo 1:}\quad & -12 + 2 (i_1 - i_2) + 4 (i_1 - i_3) = 0 \\
\text{superlazo:}\quad & 2 (i_2 - i_1) + 8 i_2 + 2 v_o + 4 (i_3 - i_1) = 0
\end{aligned}
$$

Con $2 v_o = 4 (i_1 - i_2)$, el superlazo queda $-2 i_1 + 6 i_2 + 4 i_3 = 0$.

*Solución.*
Con $i_3 = i_2 + 3$, el lazo 1 queda $6 i_1 - 6 i_2 = 24$, es decir $i_1 = i_2 + 4$.
En el superlazo: $-2 (i_2 + 4) + 6 i_2 + 4 (i_2 + 3) = 8 i_2 + 4 = 0$:

$$
i_1 = 3.5\,\text{A},
\qquad
i_2 = -0.5\,\text{A},
\qquad
i_3 = 2.5\,\text{A}
$$

La variable de control vale $v_o = 2 (3.5 + 0.5) = 8\,\text{V}$.

*Verificación.*
Por análisis nodal, con la línea inferior como referencia: la fuente de 12 V fija el conductor superior en 12 V, y se llama $v_M$ al nodo entre los resistores de 2 Ω y 4 Ω, del que sale la fuente de 3 A.
LCK en $v_M$: $(v_M - 12)/2 + v_M/4 + 3 = 0$, es decir $3 v_M = 12$ y $v_M = 4\,\text{V}$; entonces $v_o = 12 - 4 = 8\,\text{V}$ y la fuente dependiente fija el nodo derecho en $2 v_o = 16\,\text{V}$.
Las corrientes de rama coinciden con las de lazo: por el resistor de 8 Ω bajan $(12 - 16)/8 = -0.5\,\text{A} = i_2$, por el de 2 Ω $(12 - 4)/2 = 4\,\text{A} = i_1 - i_2$, por el de 4 Ω $4/4 = 1\,\text{A} = i_1 - i_3$, y por la fuente dependiente $3 - 0.5 = 2.5\,\text{A} = i_3$.
