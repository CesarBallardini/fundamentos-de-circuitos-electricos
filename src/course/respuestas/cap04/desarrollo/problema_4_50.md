*Planteo.*
A la izquierda de $a$-$b$, la fuente de 2 A sube hasta el nodo superior izquierdo $L$, del que baja el resistor de 4 Ω; de $L$ sale el resistor de 6 Ω seguido de la fuente de 12 V, con el $+$ del lado del resistor y el $-$ en el terminal $a$.
La línea inferior es el terminal $b$.
A la derecha quedan el resistor de 5 Ω, con $i$ hacia abajo, y la fuente de 4 A, que sube hasta $a$.
$I_N$ es la corriente de cortocircuito que la parte izquierda entrega de $a$ a $b$, y $R_N$ la resistencia de esa parte con sus fuentes apagadas.

*Ecuaciones.*
La fuente de 2 A con el resistor de 4 Ω en paralelo equivale a una fuente de $2 \cdot 4 = 8\,\text{V}$ en serie con 4 Ω, con el $+$ arriba.
Esa rama queda en serie con el resistor de 6 Ω y con la fuente de 12 V, que se opone a la de 8 V al recorrer el lazo desde $b$ hasta $a$:

$$
V_{Th} = 8 - 12,
\qquad
R_N = 4 + 6,
\qquad
I_N = \frac{V_{Th}}{R_N}
$$

Con el equivalente de Norton conectado, la LCK en $a$ reúne $I_N$, los 4 A y las corrientes del 5 Ω y de $R_N$:

$$
I_N + 4 = \frac{v_a}{R_N} + \frac{v_a}{5}
$$

*Solución.*

$$
V_{Th} = -4\,\text{V},
\qquad
R_N = 10\,\Omega,
\qquad
I_N = -0.4\,\text{A}
$$

La LCK en $a$ da $3.6 = 0.3\,v_a$, es decir $v_a = 12\,\text{V}$, y

$$
i = \frac{v_a}{5} = 2.4\,\text{A}
$$

*Verificación.*
Análisis nodal del circuito completo con $v_a = 12\,\text{V}$: por el resistor de 6 Ω y la fuente de 12 V, la LCK en $L$ es $2 = v_L/4 + (v_L - 24)/6$, que da $v_L = 14.4\,\text{V}$.
Por el resistor de 6 Ω circulan $(14.4 - 24)/6 = -1.6\,\text{A}$ de $L$ hacia $a$; en $a$, $-1.6 + 4 = 2.4\,\text{A}$ bajan por el de 5 Ω, como se obtuvo.
Balance de potencia: las fuentes de 2 A y de 4 A entregan $14.4 \cdot 2 + 12 \cdot 4 = 76.8\,\text{W}$ y la de 12 V, recorrida de $-$ a $+$ por 1.6 A, entrega $19.2\,\text{W}$; los resistores absorben $14.4^2/4 + 6 \cdot 1.6^2 + 12^2/5 = 51.84 + 15.36 + 28.8 = 96\,\text{W}$.
