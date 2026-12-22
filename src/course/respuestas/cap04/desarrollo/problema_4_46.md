*Planteo.*
Se usa la figura 4.113, que cita el enunciado; el pie de la figura 4.101 también nombra este problema.
La fuente de 4 A sube hasta el nodo $T$, del que baja un resistor de 10 Ω y sale otro de 10 Ω hacia el terminal $a$; de $a$ baja el resistor de 20 Ω hasta la línea inferior, que es el terminal $b$.
$I_N$ es la corriente de cortocircuito de $a$ a $b$ y $R_N$ la resistencia entre $a$ y $b$ con la fuente abierta.

*Ecuaciones.*
Con $a$ unido a $b$, el resistor de 20 Ω queda anulado y los 4 A se reparten entre los dos resistores de 10 Ω:

$$
I_N = 4 \cdot \frac{10}{10 + 10}
$$

Con la fuente abierta, los dos resistores de 10 Ω quedan en serie y en paralelo con el de 20 Ω:

$$
R_N = 20 \parallel (10 + 10)
$$

*Solución.*

$$
I_N = 2\,\text{A},
\qquad
R_N = 10\,\Omega
$$

*Verificación.*
A circuito abierto, la fuente ve $10 \parallel (10 + 20) = 7.5\,\Omega$: $v_T = 4 \cdot 7.5 = 30\,\text{V}$ y el divisor da $v_a = 30 \cdot 20/30 = 20\,\text{V}$, igual a $I_N R_N = 2 \cdot 10$.
