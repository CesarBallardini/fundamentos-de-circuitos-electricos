*Planteo.*
Se pide un circuito con amplificadores operacionales que realice $v_o = 3v_1 - 2v_2$, con resistores de 100 kΩ o menos.
El esquema muestra el circuito elegido, de un solo amplificador: $v_1$ va directo a la entrada no inversora, $v_2$ llega por 10 kΩ a la inversora y 20 kΩ unen la entrada inversora con la salida.

*Ecuaciones.*
Con $v_n = v_p = v_1$, la LCK en la entrada inversora es

$$
\frac{v_2 - v_1}{R_1} = \frac{v_1 - v_o}{R_f}
\quad\Rightarrow\quad
v_o = \left(1 + \frac{R_f}{R_1}\right) v_1 - \frac{R_f}{R_1}\,v_2
$$

*Solución.*
El coeficiente de $v_2$ pide $R_f/R_1 = 2$, y entonces el de $v_1$ vale $1 + 2 = 3$, el pedido.
Con $R_1 = 10\,\text{k}\Omega$ y $R_f = 20\,\text{k}\Omega$:

$$
v_o = 3v_1 - 2v_2
$$

Los dos resistores cumplen el límite de 100 kΩ; hay otros diseños válidos, por ejemplo uno de dos etapas con sumadores inversores.

*Verificación.*
Por superposición: con $v_2 = 0$ el circuito es un no inversor de ganancia $1 + 20/10 = 3$, y con $v_1 = 0$ un inversor de ganancia $-20/10 = -2$.
La netlist de la caja simula el circuito con $v_1 = v_2 = 1\,\text{V}$ y da $v_o = 1\,\text{V} = 3 - 2$.
