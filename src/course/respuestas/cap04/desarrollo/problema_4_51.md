*Planteo.*
La fuente de 120 V (con el $+$ arriba) alimenta, por el resistor de 6 Ω, el nodo $a$, del que baja el resistor de 3 Ω.
De $a$ sale el resistor de 4 Ω hacia el nodo $b$; en $b$ entra la fuente de 6 A, que sube desde la línea inferior, y de $b$ baja el resistor de 2 Ω.
El terminal $c$ es el mismo nodo que $b$, y $d$ es la línea inferior, que se toma como referencia.
En cada caso, $I_N$ es la corriente que circula por un cortocircuito entre los dos terminales, del primero al segundo, y $R_N$ la resistencia entre ellos con la fuente de 120 V en cortocircuito y la de 6 A abierta.

*Ecuaciones.*
a) Con $a$ unido a $b$, el resistor de 4 Ω queda anulado; la LCK en el nodo común, de tensión $v$, es

$$
\frac{120 - v}{6} + 6 = \frac{v}{3} + \frac{v}{2}
$$

y la corriente del cortocircuito es la que llega a $a$ por el de 6 Ω menos la que baja por el de 3 Ω.
Con las fuentes apagadas, desde $a$-$b$ se ve el de 4 Ω en paralelo con el camino $6 \parallel 3$ más el de 2 Ω:

$$
R_N = 4 \parallel (6 \parallel 3 + 2)
$$

b) Con $c$ unido a $d$, $v_b = 0$ y el resistor de 2 Ω queda anulado; la LCK en $a$ es

$$
\frac{120 - v_a}{6} = \frac{v_a}{3} + \frac{v_a}{4}
$$

y por el cortocircuito circulan la corriente del de 4 Ω y los 6 A.
Desde $c$-$d$ se ve el de 2 Ω en paralelo con el de 4 Ω más $6 \parallel 3$:

$$
R_N = 2 \parallel (4 + 6 \parallel 3)
$$

*Solución.*
a) $26 - v/6 = 5v/6$, así que $v = 26\,\text{V}$; llegan $(120 - 26)/6 = 15.667\,\text{A}$ y bajan $26/3 = 8.667\,\text{A}$:

$$
I_N = 7\,\text{A},
\qquad
R_N = 4 \parallel 4 = 2\,\Omega
$$

b) $20 = 0.75\,v_a$, así que $v_a = 26.667\,\text{V}$ y por el de 4 Ω pasan $26.667/4 = 6.667\,\text{A}$:

$$
I_N = 6.667 + 6 = 12.667\,\text{A},
\qquad
R_N = 2 \parallel 6 = 1.5\,\Omega
$$

*Verificación.*
Análisis nodal a circuito abierto: la LCK en $a$, $(120 - v_a)/6 = v_a/3 + (v_a - v_b)/4$, y en $b$, $6 + (v_a - v_b)/4 = v_b/2$, dan $v_a = 33\,\text{V}$ y $v_b = 19\,\text{V}$.
a) $V_{Th} = v_a - v_b = 14\,\text{V} = I_N R_N = 7 \cdot 2$.
b) $V_{Th} = v_b = 19\,\text{V} = I_N R_N = 12.667 \cdot 1.5$.
