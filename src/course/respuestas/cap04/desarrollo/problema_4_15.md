*Planteo.*
El conductor superior es el nodo $T$; de él bajan tres ramas hasta la línea inferior.
A la izquierda, la fuente de 20 V (con el $+$ en $T$) y el resistor de 2 Ω; a la derecha, el resistor de 4 Ω y la fuente de 16 V, con el $+$ abajo, así que el extremo inferior del resistor de 4 Ω está a $-16\,\text{V}$.
Al centro, el resistor de 1 Ω y la fuente de 2 A (con la flecha hacia abajo) van en paralelo de $T$ al nodo $m$, del que baja el resistor de 3 Ω con $i$ hacia abajo.
Por superposición se suman los aportes de las tres fuentes a $i$; la potencia se calcula con la corriente total.

*Ecuaciones.*
Fuente de 20 V sola: entre $T$ y tierra quedan las ramas de $1 + 3 = 4\,\Omega$ y de 4 Ω, en paralelo 2 Ω, y el divisor con el de 2 Ω da $v_T' = 20 \cdot 2/(2 + 2) = 10\,\text{V}$:

$$
i' = \frac{v_T'}{1 + 3}
$$

Fuente de 2 A sola: entra a $m$ y vuelve a $T$ por el resistor de 1 Ω o por el de 3 Ω y $2 \parallel 4 = 4/3\,\Omega$:

$$
i'' = 2 \cdot \frac{1}{1 + 3 + 4/3}
$$

Fuente de 16 V sola: $T$ ve a tierra $2 \parallel 4 = 4/3\,\Omega$, en divisor con el resistor de 4 Ω que va a $-16\,\text{V}$: $v_T''' = -16 \cdot (4/3)/(4 + 4/3) = -4\,\text{V}$, y

$$
i''' = \frac{v_T'''}{1 + 3}
$$

*Solución.*
$i' = 2.5\,\text{A}$, $i'' = 0.375\,\text{A}$ e $i''' = -1\,\text{A}$, así que

$$
i = 2.5 + 0.375 - 1 = 1.875\,\text{A},
\qquad
p_{3\Omega} = 3 \cdot 1.875^2 = 10.547\,\text{W}
$$

La potencia no se superpone: la suma de las potencias de cada aporte, $3(2.5^2 + 0.375^2 + 1^2) = 22.17\,\text{W}$, no es la potencia real.

*Verificación.*
Por análisis nodal con las tres fuentes, LCK en $T$ y en $m$:

$$
\begin{aligned}
\frac{v_T - 20}{2} + \frac{v_T - v_m}{1} + 2 + \frac{v_T + 16}{4} &= 0 \\
\frac{v_m - v_T}{1} - 2 + \frac{v_m}{3} &= 0
\end{aligned}
$$

La solución es $v_T = 5.5\,\text{V}$ y $v_m = 5.625\,\text{V}$, así que $i = 5.625/3 = 1.875\,\text{A}$.
