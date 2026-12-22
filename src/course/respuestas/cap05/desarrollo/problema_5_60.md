*Planteo.*
En la figura 5.87 el primer amplificador es un inversor: $v_i$ llega por 5 kΩ a su entrada inversora $n_1$, con 10 kΩ a su salida $v_{o1}$.
$v_{o1}$ va a la entrada no inversora del segundo amplificador, que tiene 10 kΩ de la entrada inversora a tierra y 2 kΩ de la salida $v_o$ a esa entrada; además, 4 kΩ vuelven de $v_o$ a $n_1$.
Se pide $v_o/v_i$, con amplificadores ideales.

*Ecuaciones.*
El segundo amplificador es un no inversor:

$$
v_o = \left(1 + \frac{2}{10}\right) v_{o1} = 1.2\,v_{o1}
$$

$n_1$ es una tierra virtual; la LCK en ese nodo suma las corrientes que llegan por 5 kΩ, 10 kΩ y 4 kΩ:

$$
\frac{v_i}{5} + \frac{v_{o1}}{10} + \frac{v_o}{4} = 0
$$

*Solución.*
Con $v_{o1} = v_o/1.2$:

$$
\frac{v_i}{5} + \frac{v_o}{12} + \frac{3v_o}{12} = 0
\quad\Rightarrow\quad
\frac{v_i}{5} = -\frac{v_o}{3}
\quad\Rightarrow\quad
\frac{v_o}{v_i} = -\frac{3}{5} = -0.6
$$

*Verificación.*
Con $v_i = 5\,\text{V}$: $v_o = -3\,\text{V}$ y $v_{o1} = -2.5\,\text{V}$; en $n_1$ llegan $1 - 0.25 - 0.75 = 0\,\text{mA}$.
En la entrada inversora del segundo amplificador, a $-2.5\,\text{V}$, bajan a tierra $-0.25\,\text{mA}$, que son los que llegan desde la salida, $(-3 + 2.5)/2 = -0.25\,\text{mA}$.
La netlist de la caja simula el circuito y da la misma ganancia.
