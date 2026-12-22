*Planteo.*
La fuente de 40 V (con el $+$ arriba) alimenta, a través del resistor de 10 Ω, el nodo central $m$, del que baja el resistor de 40 Ω a la línea inferior, que es el terminal $b$.
De $m$ salen hacia el terminal $a$ el resistor de 20 Ω y, por arriba, la fuente de 3 A, con la flecha hacia $a$.
$V_{Th}$ es $v_a$ a circuito abierto y $R_{Th}$ la resistencia entre $a$ y $b$ con las fuentes apagadas.

*Ecuaciones.*
Con $a$ abierto, los 3 A que la fuente lleva a $a$ vuelven a $m$ por el resistor de 20 Ω, así que $v_a = v_m + 20 \cdot 3$, y en la LCK de $m$ esas dos corrientes se cancelan:

$$
\frac{v_m - 40}{10} + \frac{v_m}{40} = 0
$$

Con la fuente de 40 V en cortocircuito y la de 3 A abierta, $R_{Th}$ es el resistor de 20 Ω en serie con el paralelo de 10 Ω y 40 Ω:

$$
R_{Th} = 20 + 10 \parallel 40
$$

*Solución.*
$0.125\, v_m = 4$, así que $v_m = 32\,\text{V}$ y

$$
V_{Th} = 32 + 60 = 92\,\text{V},
\qquad
R_{Th} = 20 + 8 = 28\,\Omega
$$

*Verificación.*
Con $a$ en cortocircuito con $b$, la LCK en $m$ es $(v_m - 40)/10 + v_m/40 + v_m/20 + 3 = 0$, es decir $0.175\, v_m = 1$ y $v_m = 5.7143\,\text{V}$.
Por el corto bajan los 3 A de la fuente más $5.7143/20 = 0.28571\,\text{A}$: $I_{sc} = 3.28571\,\text{A}$, igual a $V_{Th}/R_{Th} = 92/28$.
