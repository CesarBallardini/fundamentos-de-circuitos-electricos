*Planteo.*
La fuente de 32 V (con el $+$ arriba) alimenta, por el resistor de 4 Ω, el nodo $m$, del que baja el resistor de 12 Ω; de $m$ sale el resistor de 2 Ω hacia la carga, por la que circula $I_o$ y sobre la que está $V_o$ ($+$ arriba).
La relación entre $V_o$ e $I_o$ es la del equivalente de Thevenin que ve la carga: $V_o = V_{Th} - R_{Th} I_o$.

*Ecuaciones.*
Sin la carga no circula corriente por el resistor de 2 Ω, y el divisor de 4 Ω y 12 Ω da la tensión de circuito abierto; con la fuente en cortocircuito, la carga ve el de 2 Ω en serie con $4 \parallel 12$:

$$
V_{Th} = 32\,\frac{12}{4 + 12},
\qquad
R_{Th} = 2 + 4 \parallel 12
$$

*Solución.*

$$
V_{Th} = 24\,\text{V},
\qquad
R_{Th} = 2 + 3 = 5\,\Omega,
\qquad
V_o = 24 - 5I_o
$$

con $V_o$ en V e $I_o$ en A.

*Verificación.*
Con una carga que toma $I_o = 2\,\text{A}$, la LCK en $m$, $(32 - v_m)/4 = v_m/12 + 2$, da $v_m = 18\,\text{V}$, y $V_o = 18 - 2 \cdot 2 = 14\,\text{V} = 24 - 5 \cdot 2$.
Con la carga en cortocircuito, $V_o = 0$ e $I_o = 24/5 = 4.8\,\text{A}$; en el circuito, $v_m = 32 \cdot (12 \parallel 2)/(4 + 12 \parallel 2) = 9.6\,\text{V}$ e $I_o = 9.6/2 = 4.8\,\text{A}$.
