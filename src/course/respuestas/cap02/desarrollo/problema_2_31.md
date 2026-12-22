*Planteo.*
La fuente de 40 V (con el $+$ arriba) alimenta, a través del resistor de 3 Ω (corriente $i_1$), tres resistores conectados entre los mismos dos nodos: el de 4 Ω ($i_2$), el de 1 Ω ($i_4$) y el de 2 Ω ($i_5$), todos con la corriente hacia abajo.
$i_3$ es la corriente que llega a la rama doble de 1 Ω y 2 Ω, así que $i_3 = i_4 + i_5$.
Se llama $v$ a la tensión común de los tres resistores en paralelo.

*Ecuaciones.*

$$
R_p = 4 \parallel 1 \parallel 2 = \frac{1}{1/4 + 1 + 1/2},
\qquad
i_1 = \frac{40}{3 + R_p},
\qquad
v = R_p\,i_1
$$

*Solución.*
$R_p = 1/1.75 = 0.571429\,\Omega$, así que $i_1 = 40/3.571429 = 11.2\,\text{A}$ y $v = 11.2 \cdot 0.571429 = 6.4\,\text{V}$.
Con la ley de Ohm en cada rama:

$$
i_2 = \frac{6.4}{4} = 1.6\,\text{A},
\qquad
i_4 = \frac{6.4}{1} = 6.4\,\text{A},
\qquad
i_5 = \frac{6.4}{2} = 3.2\,\text{A},
\qquad
i_3 = i_4 + i_5 = 9.6\,\text{A}
$$

*Verificación.*
LCK: $i_2 + i_3 = 1.6 + 9.6 = 11.2\,\text{A} = i_1$.
LTK en la malla de la fuente y el resistor de 4 Ω: $3 \cdot 11.2 + 6.4 = 33.6 + 6.4 = 40\,\text{V}$.
Balance de potencia: la fuente entrega $40 \cdot 11.2 = 448\,\text{W}$; el de 3 Ω absorbe $3 \cdot 11.2^2 = 376.32\,\text{W}$ y el paralelo $6.4^2 \cdot 1.75 = 71.68\,\text{W}$: en total, 448 W.
