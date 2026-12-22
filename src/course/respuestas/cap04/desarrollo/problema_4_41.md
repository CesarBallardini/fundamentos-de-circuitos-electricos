*Planteo.*
La fuente de 1 A sube hasta el nodo izquierdo $L$, del que baja el resistor de 6 Ω.
De $L$ sale la fuente de 14 V, con el $-$ en $L$, seguida del resistor de 14 Ω hasta el terminal $a$; de $a$ bajan la fuente de 3 A, con la flecha hacia abajo, y el resistor de 5 Ω hasta la línea inferior, que es el terminal $b$.
Se reduce el circuito con transformaciones de fuente hasta una fuente de corriente con un resistor en paralelo entre $a$ y $b$.

*Ecuaciones.*
La fuente de 1 A con 6 Ω en paralelo pasa a 6 V en serie con 6 Ω, con el $+$ hacia $L$; sumadas a los 14 V y al resistor de 14 Ω, queda una rama de 20 V en serie con 20 Ω hasta $a$, que vuelve a ser una fuente de $20/20 = 1\,\text{A}$ hacia $a$ con 20 Ω en paralelo.
En $a$ quedan las dos fuentes de corriente y dos resistores en paralelo:

$$
I_N = 1 - 3 = -2\,\text{A},
\qquad
R_N = 20 \parallel 5 = 4\,\Omega
$$

*Solución.*
El equivalente de Norton tiene $I_N = -2\,\text{A}$ (por el cortocircuito, 2 A van de $b$ a $a$) y $R_N = 4\,\Omega$; el de Thevenin,

$$
V_{Th} = I_N R_N = -8\,\text{V},
\qquad
R_{Th} = 4\,\Omega
$$

*Verificación.*
En el circuito original, con $a$ en cortocircuito con $b$, la LCK en $L$ es $1 = v_L/6 + (v_L + 14)/14$, que da $v_L = 0$; por el resistor de 14 Ω llega a $a$ $14/14 = 1\,\text{A}$ y la fuente de 3 A se lleva 3 A, así que por el corto pasan $-2\,\text{A}$, igual a $I_N$.
A circuito abierto, la LCK en $L$ y en $a$ da $v_L = -2.4\,\text{V}$ y $v_a = -8\,\text{V}$, igual a $V_{Th}$.
