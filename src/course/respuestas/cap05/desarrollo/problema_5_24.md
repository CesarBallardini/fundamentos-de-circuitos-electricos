*Planteo.*
En la figura 5.62 un puente de cuatro resistores tiene su vértice izquierdo a tierra y la fuente $v_s$ entre el vértice izquierdo ($-$) y el derecho ($+$), así que el vértice derecho está a $v_s$.
$R_1$ va del vértice izquierdo al superior y $R_2$ del superior al derecho; $R_3$ va del izquierdo al inferior y $R_4$ del inferior al derecho.
El vértice superior es la entrada inversora, que se une a la salida por $R_f$; el inferior es la entrada no inversora.
Se pide $k$ en $v_o = k v_s$, con el amplificador ideal.

*Ecuaciones.*
La entrada no inversora no toma corriente, así que $R_3$ y $R_4$ forman un divisor:

$$
v_p = \frac{R_3}{R_3 + R_4}\,v_s = v_n
$$

LCK en el vértice superior (corrientes que salen):

$$
\frac{v_n}{R_1} + \frac{v_n - v_s}{R_2} + \frac{v_n - v_o}{R_f} = 0
$$

*Solución.*
Al multiplicar por $R_f$ y despejar:

$$
v_o = v_n\left(1 + \frac{R_f}{R_1} + \frac{R_f}{R_2}\right) - \frac{R_f}{R_2}\,v_s
$$

y con el valor de $v_n$:

$$
k = \frac{R_3}{R_3 + R_4}\left(1 + \frac{R_f}{R_1} + \frac{R_f}{R_2}\right) - \frac{R_f}{R_2}
$$

*Verificación.*
Con $R_f = 0$ el amplificador es un seguidor de $v_p$ y la fórmula da $k = R_3/(R_3 + R_4)$.
Con el puente equilibrado de cuatro resistores iguales $R$, el vértice superior ya está a $v_s/2$ sin corriente por $R_f$, y la fórmula da $k = \tfrac{1}{2}(1 + 2R_f/R) - R_f/R = \tfrac{1}{2}$.
Con $R_1 = 1$, $R_2 = 2$, $R_3 = 3$, $R_4 = 4$ y $R_f = 5\,\text{k}\Omega$, la fórmula da $k = (3/7)(8.5) - 2.5 = 1.142857$, y el análisis nodal del circuito, $v_o = 1.142857\,\text{V}$ con $v_s = 1\,\text{V}$.
