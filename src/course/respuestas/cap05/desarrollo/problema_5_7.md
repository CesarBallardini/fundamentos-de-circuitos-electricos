*Planteo.*
La figura 5.46 es un inversor: la fuente de 1 mV llega por 10 kΩ a la entrada inversora $n$, un resistor de 100 kΩ une $n$ con la salida y la entrada no inversora está a tierra.
Se usa el modelo no ideal: $R_i = 100\,\text{k}\Omega$ entre las entradas (de $n$ a tierra), la fuente controlada $A\,(v_p - v_n) = -A v_n$ con $A = 10^5$ y $R_o = 100\,\Omega$ en serie con la salida.
La figura marca $v_d$ con el $+$ en la entrada inversora, así que $v_d = v_n$.
Se piden $v_d$ y $v_o$.

*Ecuaciones.*
LCK en $n$ (corrientes que salen) y en la salida $o$, que no tiene carga:

$$
\frac{v_n - 10^{-3}}{10\,\text{k}\Omega} + \frac{v_n}{100\,\text{k}\Omega} + \frac{v_n - v_o}{100\,\text{k}\Omega} = 0,
\qquad
\frac{v_o - v_n}{100\,\text{k}\Omega} + \frac{v_o + A v_n}{100\,\Omega} = 0
$$

*Solución.*
De la segunda ecuación:

$$
\frac{v_o}{v_n} = \frac{10^{-5} - 1000}{10^{-5} + 0.01} = -99\,900.0989
$$

En la primera, multiplicada por $10^5\,\Omega$: $10\,v_n + v_n + v_n - v_o = 10^{-2}$, es decir $v_n\,(12 + 99\,900.0989) = 10^{-2}\,\text{V}$:

$$
v_d = v_n = 0.100088\,\mu\text{V},
\qquad
v_o = -99\,900.0989 \cdot 0.100088\,\mu\text{V} = -9.99880\,\text{mV}
$$

Con la definición del capítulo, $v_d = v_2 - v_1 = v_p - v_n = -0.100088\,\mu\text{V}$; esa es la lectura de los −100 nV que imprime el apéndice G.

*Verificación.*
Con el amplificador ideal, $v_n = 0$ y $v_o = -(100/10) \cdot 1\,\text{mV} = -10\,\text{mV}$; el modelo da una ganancia 0.012 % menor, del orden de $(1 + R_f/R_1)/A = 11 \times 10^{-5}$, como corresponde a una ganancia de lazo finita.
LCK en $n$ con los valores hallados: llegan $(1 - 0.000100)\,\text{mV}/10\,\text{k}\Omega = 99.98999\,\text{nA}$ y salen $99.98899\,\text{nA}$ por el de 100 kΩ y $0.0010\,\text{nA}$ por $R_i$.
La netlist de la caja da los mismos $v_d$ y $v_o$.
