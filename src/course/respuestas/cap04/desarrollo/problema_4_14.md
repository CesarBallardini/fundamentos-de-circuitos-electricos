*Planteo.*
El conductor vertical de la izquierda es el nodo $L$, fijado a 20 V por la fuente (con el $+$ arriba); el de la derecha es el nodo $R$, del que baja el resistor de 3 Ω con $v_o$ y el $+$ arriba.
Entre $L$ y $R$ están, de arriba abajo, el resistor de 6 Ω, la fuente de 2 A (con la flecha de $R$ hacia $L$) y la serie del resistor de 4 Ω y el de 2 Ω, cuyo nodo intermedio $M$ recibe la fuente de 1 A desde abajo.
Por superposición se suman los aportes de las tres fuentes.

*Ecuaciones.*
Fuente de 20 V sola: de $L$ a $R$ hay $6 \parallel (4 + 2) = 3\,\Omega$, en serie con el de 3 Ω a tierra, un divisor de tensión:

$$
v_o' = 20 \cdot \frac{3}{3 + 3}
$$

Fuente de 2 A sola: con $L$ a tierra, la corriente sale de $R$, que ve a tierra $3 \parallel 6 \parallel 6 = 1.5\,\Omega$:

$$
v_o'' = -2 \cdot 1.5
$$

Fuente de 1 A sola: entra a $M$, que ve a tierra el resistor de 4 Ω y la rama de 2 Ω más $6 \parallel 3 = 2\,\Omega$; por esa rama pasa la mitad:

$$
v_o''' = 2 \cdot \left(1 \cdot \frac{4}{4 + 4}\right)
$$

*Solución.*
$v_o' = 10\,\text{V}$, $v_o'' = -3\,\text{V}$ y $v_o''' = 1\,\text{V}$, así que

$$
v_o = 10 - 3 + 1 = 8\,\text{V}
$$

*Verificación.*
Por análisis nodal con las tres fuentes y $v_L = 20\,\text{V}$, LCK en $M$ y en $R$ (en $R$ salen los 2 A de la fuente):

$$
\begin{aligned}
\frac{v_M - 20}{4} + \frac{v_M - v_R}{2} &= 1 \\
\frac{v_R - 20}{6} + \frac{v_R - v_M}{2} + \frac{v_R}{3} + 2 &= 0
\end{aligned}
$$

La solución es $v_M = 13.333\,\text{V}$ y $v_R = v_o = 8\,\text{V}$; por ejemplo, la primera ecuación da $-1.6667 + 2.6667 = 1$.
