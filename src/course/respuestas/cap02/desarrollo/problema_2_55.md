*Planteo.*
La fuente de 24 V tiene su terminal $+$ en el nodo superior $T$; $I_o$ es la corriente que sale de ese terminal.
Se llaman $L$ y $R$ a los extremos izquierdo y derecho del resistor de 40 Ω, y $B$ al nodo inferior derecho.
Las ramas son: 20 Ω de $T$ a $L$, 60 Ω de $T$ a $R$, 40 Ω de $L$ a $R$, 10 Ω de $L$ a la línea inferior, 50 Ω de $R$ a $B$ y 20 Ω de $B$ a la línea inferior.

*Ecuaciones.*
La delta $T$–$L$–$R$ ($R_a = 40\,\Omega$ entre $L$ y $R$, $R_b = 60\,\Omega$ entre $R$ y $T$, $R_c = 20\,\Omega$ entre $T$ y $L$; suma 120 Ω) pasa a una estrella:

$$
R_T = \frac{60 \cdot 20}{120},
\qquad
R_L = \frac{20 \cdot 40}{120},
\qquad
R_R = \frac{40 \cdot 60}{120}
$$

Desde el centro de la estrella bajan dos ramas, $R_L + 10$ y $R_R + 50 + 20$:

$$
R_\text{eq} = R_T + (R_L + 10) \parallel (R_R + 70),
\qquad
I_o = \frac{24}{R_\text{eq}}
$$

*Solución.*
$R_T = 10\,\Omega$, $R_L = 6.667\,\Omega$ y $R_R = 20\,\Omega$; las ramas valen 16.667 Ω y 90 Ω, en paralelo $1500/106.667 = 14.0625\,\Omega$:

$$
R_\text{eq} = 10 + 14.0625 = 24.0625\,\Omega,
\qquad
I_o = \frac{24}{24.0625} = 0.9974\,\text{A}
$$

*Verificación.*
Por análisis nodal en el circuito original, con $v_T = 24\,\text{V}$ y la línea inferior como referencia (la rama $R$–$B$–referencia vale 70 Ω):

$$
\Big(\frac{1}{20} + \frac{1}{40} + \frac{1}{10}\Big) v_L - \frac{v_R}{40} = \frac{24}{20},
\qquad
-\frac{v_L}{40} + \Big(\frac{1}{60} + \frac{1}{40} + \frac{1}{70}\Big) v_R = \frac{24}{60}
$$

da $v_L = 8.4156\,\text{V}$ y $v_R = 10.9091\,\text{V}$, y la corriente que sale de $T$ por los resistores de 20 Ω y 60 Ω es

$$
I_o = \frac{24 - 8.4156}{20} + \frac{24 - 10.9091}{60} = 0.7792 + 0.2182 = 0.9974\,\text{A}
$$
