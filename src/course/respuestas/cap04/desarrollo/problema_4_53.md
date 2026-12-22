*Planteo.*
La fuente de 18 V (con el $+$ arriba) alimenta, por el resistor de 6 Ω, el nodo central $m$, del que baja el resistor de 3 Ω con la tensión $v_o$ ($+$ arriba).
De $m$ sale el resistor de 2 Ω hacia el terminal $a$; en paralelo con él, la fuente dependiente $0.25v_o$ lleva su corriente desde $a$ hasta $m$.
La línea inferior es el terminal $b$ y la referencia; $v_o = v_m$.
Hay una fuente dependiente, así que se calculan la tensión de circuito abierto y la corriente de cortocircuito, y $R_N = V_{Th}/I_N$.

*Ecuaciones.*
A circuito abierto, la LCK en $a$ y en $m$ son

$$
\frac{v_m - v_a}{2} = 0.25v_m,
\qquad
\frac{18 - v_m}{6} + 0.25v_m = \frac{v_m}{3} + \frac{v_m - v_a}{2}
$$

Con $a$ unido a $b$, $v_a = 0$; la LCK en $m$ y la corriente que sale por $a$ son

$$
\frac{18 - v_m}{6} + 0.25v_m = \frac{v_m}{3} + \frac{v_m}{2},
\qquad
I_N = \frac{v_m}{2} - 0.25v_m
$$

*Solución.*
A circuito abierto, la primera ecuación da $v_a = 0.5v_m$; en la segunda, el término del resistor de 2 Ω vale $0.25v_m$ y se cancela con el de la fuente: $3 - v_m/6 = v_m/3$, así que $v_m = 6\,\text{V}$ y $V_{Th} = 3\,\text{V}$.
En cortocircuito, $3 = v_m(1/6 + 1/3 + 1/2 - 0.25) = 0.75\,v_m$, así que $v_m = 4\,\text{V}$ e

$$
I_N = 2 - 1 = 1\,\text{A},
\qquad
R_N = \frac{V_{Th}}{I_N} = 3\,\Omega
$$

*Verificación.*
Con la fuente de 18 V en cortocircuito se inyecta 1 A de prueba en $a$.
La LCK en $m$ recibe lo que llega por el resistor de 2 Ω y por la fuente dependiente, que es el mismo amperio: $1 = v_m/6 + v_m/3 = v_m/2$, así que $v_m = 2\,\text{V}$.
La LCK en $a$, $1 = (v_a - 2)/2 + 0.25 \cdot 2$, da $v_a = 3\,\text{V}$: la resistencia vista es $3/1 = 3\,\Omega = R_N$.
