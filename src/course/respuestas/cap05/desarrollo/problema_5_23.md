*Planteo.*
La figura 5.61 es un inversor con $R_1$ de entrada y $R_f$ de realimentación, al que se agrega $R_2$ de la entrada inversora a tierra; la entrada no inversora está a tierra.
Se pide la ganancia $v_o/v_s$ con el amplificador ideal.

*Ecuaciones.*
Con la realimentación negativa, $v_n = v_p = 0$: los dos extremos de $R_2$ están a 0 V, así que $R_2$ no lleva corriente.
La LCK en la entrada inversora queda

$$
\frac{v_s - 0}{R_1} = \frac{0}{R_2} + \frac{0 - v_o}{R_f}
$$

*Solución.*

$$
\frac{v_o}{v_s} = -\frac{R_f}{R_1}
$$

$R_2$ no cambia la ganancia.

*Verificación.*
Otro método: la fuente con $R_1$ y $R_2$ se reemplaza por su equivalente de Thevenin visto desde la entrada inversora, $v_s R_2/(R_1 + R_2)$ detrás de $R_1 R_2/(R_1 + R_2)$.
El inversor con esa resistencia de entrada da

$$
v_o = -\frac{R_f\,(R_1 + R_2)}{R_1 R_2} \cdot \frac{R_2\,v_s}{R_1 + R_2} = -\frac{R_f}{R_1}\,v_s
$$

que coincide.
