*Planteo.*
La fuente de 12 V (con el $+$ arriba) alimenta, a través del resistor de 12 Ω, el nodo central $n$; la tensión $v$ del resistor tiene el $+$ del lado de la fuente.
Del nodo $n$ bajan a la línea inferior el elemento de 2 V (con el $+$ arriba), recorrido por $i_x$ hacia abajo, y la rama de la derecha: el elemento de 8 V (con el $+$ en $n$) en serie con la fuente de tensión controlada $3i_x$ (con el $+$ arriba).
Se escribe la LTK en las dos mallas, en sentido horario.

*Ecuaciones.*

$$
\begin{aligned}
\text{malla izquierda:}\quad & -12 + v + 2 = 0 \\
\text{malla derecha:}\quad & -2 + 8 + 3i_x = 0
\end{aligned}
$$

*Solución.*

$$
v = 12 - 2 = 10\,\text{V},
\qquad
i_x = \frac{2 - 8}{3} = -2\,\text{A}
$$

El signo de $i_x$ indica que por el elemento de 2 V suben 2 A; la fuente controlada vale $3i_x = -6\,\text{V}$.

*Verificación.*
Por el resistor circulan $v/12 = 0.83333\,\text{A}$ hacia $n$, y la LCK en $n$ da la corriente de la rama derecha, que baja por el elemento de 8 V y la fuente controlada: $0.83333 - i_x = 2.83333\,\text{A}$.
Balance de potencia, con la potencia absorbida de cada elemento (convención pasiva):

- fuente de 12 V: $-12 \cdot 0.83333 = -10\,\text{W}$;
- resistor de 12 Ω: $12 \cdot 0.83333^2 = 8.3333\,\text{W}$;
- elemento de 2 V: $2 \cdot i_x = -4\,\text{W}$;
- elemento de 8 V: $8 \cdot 2.83333 = 22.6667\,\text{W}$;
- fuente controlada: $-6 \cdot 2.83333 = -17\,\text{W}$.

La suma es $-10 + 8.3333 - 4 + 22.6667 - 17 = 0$.
