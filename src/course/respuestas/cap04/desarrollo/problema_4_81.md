*Planteo.*
Es el circuito de la figura 4.126 (problema 4.60), dibujado sobre un círculo entre los terminales $a$ y $b$: arriba, la fuente de 2 A de $a$ hacia $b$; en el medio, la fuente de 18 V (con el $+$ del lado de $a$) hasta $n_1$, el resistor de 4 Ω de $n_1$ a $n_2$ con la fuente de 3 A en paralelo (de $n_2$ a $n_1$) y el de 6 Ω de $n_2$ a $b$; abajo, la fuente de 10 V (con el $+$ del lado de $a$) hasta $n_3$ y el de 5 Ω de $n_3$ a $b$.
Se toma $b$ como referencia.
El libro pide PSpice; se usa ngspice, con $V_{Th}$ de circuito abierto y $R_{Th} = v_{ca}/i_{cc}$.

*Ecuaciones.*
Las fuentes de tensión fijan $v_{n1} = v_a - 18$ y $v_{n3} = v_a - 10$; la LCK en el supernodo $\{a, n_1, n_3\}$ (con la corriente $i_x$ que sale por el terminal $a$) y en $n_2$:

$$
2 + \frac{v_{n1} - v_{n2}}{4} - 3 + \frac{v_{n3}}{5} + i_x = 0,
\qquad
\frac{v_{n1} - v_{n2}}{4} = 3 + \frac{v_{n2}}{6}
$$

A circuito abierto $i_x = 0$; en cortocircuito $v_a = 0$ e $i_{cc} = i_x$.

*Solución.*
A circuito abierto, $v_a = 10\,\text{V}$ y $v_{n2} = -12\,\text{V}$.
En cortocircuito, $v_{n1} = -18\,\text{V}$, $v_{n3} = -10\,\text{V}$, la LCK en $n_2$ da $v_{n2} = -18\,\text{V}$ y la del supernodo, $2 + 0 - 3 - 2 + i_x = 0$, da $i_{cc} = 3\,\text{A}$:

$$
V_{Th} = 10\,\text{V},
\qquad
R_{Th} = \frac{10}{3} = 3.33333\,\Omega
$$

*Verificación con ngspice.*
La copia abierta de la netlist de la caja da $v(a) = 10\,\text{V}$, con $v(n_1) = -8\,\text{V}$, $v(n_2) = -12\,\text{V}$ y $v(n_3) = 0$; la que inyecta 1 A en $a$ da $v(a) = 13.3333\,\text{V}$, y el aumento, $3.33333\,\Omega$, es $R_{Th}$, igual a $(4 + 6) \parallel 5$.
