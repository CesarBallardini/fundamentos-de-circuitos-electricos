*Planteo.*
Es el circuito del problema 4.34: la fuente de 40 V con el resistor de 10 Ω alimenta el nodo $m$, del que baja el de 40 Ω; entre $m$ y el terminal $a$ están el resistor de 20 Ω y la fuente de 3 A, con la flecha hacia $a$; $b$ es la línea inferior.
Aquel problema dio el equivalente de Thevenin, $V_{Th} = 92\,\text{V}$ y $R_{Th} = 28\,\Omega$; el de Norton sale de él por transformación de fuente.

*Ecuaciones.*
Una fuente de tensión $V_{Th}$ en serie con $R_{Th}$ equivale a una fuente de corriente $V_{Th}/R_{Th}$ hacia $a$ con la misma resistencia en paralelo:

$$
I_N = \frac{V_{Th}}{R_{Th}},
\qquad
R_N = R_{Th}
$$

*Solución.*

$$
I_N = \frac{92}{28} = \frac{23}{7} = 3.2857\,\text{A},
\qquad
R_N = 28\,\Omega
$$

*Verificación.*
Se calcula la corriente de cortocircuito sin pasar por el equivalente de Thevenin: con $a$ unido a $b$, la LCK en $m$ es

$$
\frac{v_m - 40}{10} + \frac{v_m}{40} + \frac{v_m}{20} + 3 = 0
$$

es decir $0.175\, v_m = 1$ y $v_m = 40/7 = 5.7143\,\text{V}$.
Por el corto pasan los 3 A de la fuente más $5.7143/20 = 0.2857\,\text{A}$ del resistor de 20 Ω: $3.2857\,\text{A}$, igual a $I_N$.
