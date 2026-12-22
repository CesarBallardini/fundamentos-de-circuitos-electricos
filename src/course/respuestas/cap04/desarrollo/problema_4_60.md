*Planteo.*
El circuito está dibujado sobre un círculo entre los terminales $a$ (izquierda) y $b$ (derecha), unidos por tres ramas.
Arriba, la fuente de 2 A lleva su corriente de $a$ hacia $b$.
En el medio, la fuente de 18 V (con el $+$ del lado de $a$) llega al nodo $n_1$; de $n_1$ a $n_2$ va el resistor de 4 Ω, con la fuente de 3 A en paralelo llevando su corriente de $n_2$ a $n_1$, y de $n_2$ a $b$ el resistor de 6 Ω.
Abajo, la fuente de 10 V (con el $+$ del lado de $a$) llega al nodo $n_3$, y el resistor de 5 Ω va de $n_3$ a $b$.
Se toma $b$ como referencia.

*Ecuaciones.*
Las dos fuentes de tensión fijan $v_{n1} = v_a - 18$ y $v_{n3} = v_a - 10$, así que $a$, $n_1$ y $n_3$ forman un supernodo.
A circuito abierto, la LCK en el supernodo (corrientes que salen) y en $n_2$ son

$$
2 + \frac{v_{n1} - v_{n2}}{4} - 3 + \frac{v_{n3}}{5} = 0,
\qquad
\frac{v_{n1} - v_{n2}}{4} = 3 + \frac{v_{n2}}{6}
$$

Con las fuentes de tensión en cortocircuito y las de corriente abiertas, desde $a$-$b$ se ve la rama del medio, $4 + 6$, en paralelo con el resistor de 5 Ω:

$$
R_{Th} = (4 + 6) \parallel 5
$$

*Solución.*
En función de $v_a$ y $v_{n2}$, la primera da $0.45\,v_a - 0.25\,v_{n2} = 7.5$ y la segunda $0.25\,v_a - 0.41667\,v_{n2} = 7.5$; de ahí $v_a = 10\,\text{V}$ y $v_{n2} = -12\,\text{V}$:

$$
V_{Th} = 10\,\text{V},
\qquad
R_{Th} = R_N = \frac{10}{3} = 3.3333\,\Omega,
\qquad
I_N = 3\,\text{A}
$$

*Verificación.*
A circuito abierto $v_{n1} = -8\,\text{V}$ y $v_{n3} = 0$: el resistor de 5 Ω no lleva corriente, por el de 4 Ω pasa $(-8 + 12)/4 = 1\,\text{A}$ y la LCK en $n_2$ se cumple: $1 = 3 - 2$.
Con $a$ unido a $b$, $v_{n1} = -18\,\text{V}$, $v_{n3} = -10\,\text{V}$ y la LCK en $n_2$ da $v_{n2} = -18\,\text{V}$.
A $b$ llegan, por la red, $2\,\text{A}$ de la fuente, $-18/6 = -3\,\text{A}$ por el de 6 Ω y $-10/5 = -2\,\text{A}$ por el de 5 Ω: en total $-3\,\text{A}$, así que por el cortocircuito pasan 3 A de $a$ a $b$, igual a $I_N$.
