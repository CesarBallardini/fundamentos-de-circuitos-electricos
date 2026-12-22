*Planteo.*
La fuente de 50 V (con el $+$ arriba) alimenta, por el resistor de 3 Ω, el nodo $m$, del que baja el resistor de 6 Ω con $v_x$ ($+$ arriba); $v_x = v_m$.
De $m$ sale el resistor de 2 Ω hacia el terminal $a$; la fuente dependiente $0.5v_x$ sube desde la línea inferior hasta $a$, y de $a$ baja el resistor de 10 Ω.
La línea inferior es el terminal $b$ y la referencia.

*Ecuaciones.*
A circuito abierto, la LCK en $m$ y en $a$:

$$
\frac{50 - v_m}{3} = \frac{v_m}{6} + \frac{v_m - v_a}{2},
\qquad
\frac{v_m - v_a}{2} + 0.5v_m = \frac{v_a}{10}
$$

Para $R_{Th}$, con la fuente de 50 V en cortocircuito se inyecta 1 A de prueba en $a$:

$$
0 = \frac{v_m}{3} + \frac{v_m}{6} + \frac{v_m - v_a}{2},
\qquad
1 + \frac{v_m - v_a}{2} + 0.5v_m = \frac{v_a}{10}
$$

*Solución.*
A circuito abierto, la segunda ecuación multiplicada por 10 da $10v_m = 6v_a$, es decir $v_a = 5v_m/3$; la primera, multiplicada por 6, da $100 - 2v_m = 4v_m - 3v_a = -v_m$, así que $v_m = 100\,\text{V}$ y

$$
V_{Th} = v_a = \frac{500}{3} = 166.667\,\text{V}
$$

Con la fuente de prueba, la primera da $v_a = 2v_m$ y la segunda $1 + 0.5v_m - v_m + 0.5v_m = 0.2v_m$, así que $v_m = 5\,\text{V}$, $v_a = 10\,\text{V}$ y

$$
R_{Th} = R_N = 10\,\Omega,
\qquad
I_N = \frac{V_{Th}}{R_{Th}} = 16.667\,\text{A}
$$

*Verificación.*
Con $a$ unido a $b$, la LCK en $m$, $(50 - v_m)/3 = v_m/6 + v_m/2$, da $v_m = 50/3 = 16.667\,\text{V}$.
Al cortocircuito llegan la corriente del resistor de 2 Ω, $v_m/2$, y la de la fuente, $0.5v_m$: en total $v_m = 16.667\,\text{A} = I_N$.
