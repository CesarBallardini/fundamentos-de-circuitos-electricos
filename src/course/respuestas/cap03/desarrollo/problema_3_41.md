*Planteo.*
El lazo $i_1$ (arriba) pasa por el resistor de 10 Ω y, por debajo, por el de 2 Ω y la fuente de 6 V (terminal $+$ a la izquierda) de la fila media.
El lazo $i_2$ (abajo a la izquierda) pasa por el resistor de 2 Ω, la rama central (resistor de 1 Ω sobre la fuente de 8 V, terminal $+$ arriba) y el resistor de 4 Ω.
El lazo $i_3$ (abajo a la derecha) pasa por la fuente de 6 V, el resistor de 5 Ω y la rama central.
Los tres giran en sentido horario: por la rama central $i_2$ baja e $i_3$ sube, así que la corriente pedida, que sube por el resistor de 1 Ω, es $i = i_3 - i_2$.

*Ecuaciones.*
LTK en cada lazo, con las caídas en el sentido del lazo; $i_1$ cruza la fuente de 6 V de $-$ a $+$, e $i_3$ de $+$ a $-$:

$$
\begin{aligned}
\text{lazo 1:}\quad & 10 i_1 - 6 + 2 (i_1 - i_2) = 0 \\
\text{lazo 2:}\quad & 2 (i_2 - i_1) + 1 \cdot (i_2 - i_3) + 8 + 4 i_2 = 0 \\
\text{lazo 3:}\quad & 6 + 5 i_3 - 8 + 1 \cdot (i_3 - i_2) = 0
\end{aligned}
$$

es decir

$$
\begin{bmatrix} 12 & -2 & 0 \\ -2 & 7 & -1 \\ 0 & -1 & 6 \end{bmatrix}
\begin{bmatrix} i_1 \\ i_2 \\ i_3 \end{bmatrix}
=
\begin{bmatrix} 6 \\ -8 \\ 2 \end{bmatrix}
$$

*Solución.*
El determinante de la matriz es $\Delta = 12(42 - 1) + 2(-12) = 468$.
Por Cramer, reemplazando la columna 2 y la 3 por el vector de fuentes:

$$
\Delta_2 = 12(-48 + 2) - 6(-12) = -480,
\qquad
\Delta_3 = 12(14 - 8) + 2(-4) + 6 \cdot 2 = 76
$$

$$
i_2 = -\frac{480}{468} = -1.0256\,\text{A},
\qquad
i_3 = \frac{76}{468} = 0.16239\,\text{A},
\qquad
i_1 = \frac{6 + 2 i_2}{12} = 0.32906\,\text{A}
$$

$$
i = i_3 - i_2 = \frac{556}{468} = \frac{139}{117} = 1.188\,\text{A}
$$

*Verificación.*
Por análisis nodal, con la línea inferior como referencia: $v_L$ en el nodo izquierdo de la fila media (unido por el lateral al resistor de 10 Ω), $v_C$ en el nodo central y $v_R = v_C - 6$ en el derecho, que forma un supernodo con $v_C$ por la fuente de 6 V.
Por la rama central bajan $(v_C - 8)/1$.
LCK en $v_L$ y en el supernodo, con las corrientes que salen:

$$
\begin{aligned}
& \frac{v_L}{4} + \frac{v_L - v_C}{2} + \frac{v_L - v_R}{10} = 0
&&\Rightarrow\quad 0.85\,v_L - 0.6\,v_C = -0.6 \\
& \frac{v_C - v_L}{2} + (v_C - 8) + \frac{v_R - v_L}{10} + \frac{v_R}{5} = 0
&&\Rightarrow\quad -0.6\,v_L + 1.8\,v_C = 9.8
\end{aligned}
$$

El determinante es $0.85 \cdot 1.8 - 0.36 = 1.17$, y $v_C = (0.85 \cdot 9.8 - 0.6 \cdot 0.6)/1.17 = 7.97/1.17 = 6.8120\,\text{V}$.
La corriente que sube por la rama central es $i = 8 - v_C = 1.188\,\text{A}$, igual a la obtenida por lazos.
