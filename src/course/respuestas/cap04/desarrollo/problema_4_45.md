*Planteo.*
La fuente de 4 A sube hasta el nodo $T$, del que baja un resistor de 6 Ω y sale otro de 6 Ω hacia el terminal $a$; de $a$ baja el resistor de 4 Ω hasta la línea inferior, que es el terminal $b$.
$I_N$ es la corriente de cortocircuito de $a$ a $b$ y $R_N$ la resistencia entre $a$ y $b$ con la fuente abierta.

*Ecuaciones.*
Con $a$ unido a $b$, el resistor de 4 Ω queda anulado y los 4 A se reparten entre los dos resistores de 6 Ω:

$$
I_N = 4 \cdot \frac{6}{6 + 6}
$$

Con la fuente abierta, los dos resistores de 6 Ω quedan en serie y en paralelo con el de 4 Ω:

$$
R_N = 4 \parallel (6 + 6)
$$

*Solución.*

$$
I_N = 2\,\text{A},
\qquad
R_N = \frac{4 \cdot 12}{16} = 3\,\Omega
$$

*Verificación.*
A circuito abierto, la fuente ve $6 \parallel (6 + 4) = 3.75\,\Omega$: $v_T = 4 \cdot 3.75 = 15\,\text{V}$ y el divisor da $v_a = 15 \cdot 4/10 = 6\,\text{V}$, igual a $I_N R_N = 2 \cdot 3$.
