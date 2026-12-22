*Planteo.*
En la figura 5.82 los cinco resistores valen $R = 10\,\text{k}\Omega$.
El primer amplificador es un inversor: $v_s$ llega por $R$ a su entrada inversora $n_1$, otro $R$ une $n_1$ con su salida $v_{o1}$ y su entrada no inversora va a tierra.
$v_{o1}$ alimenta la entrada no inversora del segundo amplificador, que tiene $R$ de la entrada inversora a tierra y $R$ de la salida $v_o$ a esa entrada; un último $R$ vuelve de $v_o$ a $n_1$.
Se pide $v_o/v_s$, con amplificadores ideales.

*Ecuaciones.*
El segundo amplificador es un no inversor de ganancia $1 + R/R = 2$:

$$
v_o = 2\,v_{o1}
$$

$n_1$ es una tierra virtual; la LCK en ese nodo suma las corrientes que llegan por los tres resistores $R$:

$$
\frac{v_s}{R} + \frac{v_{o1}}{R} + \frac{v_o}{R} = 0
\quad\Rightarrow\quad
v_s + v_{o1} + v_o = 0
$$

*Solución.*
Con $v_{o1} = v_o/2$:

$$
v_s + \frac{3}{2}\,v_o = 0
\quad\Rightarrow\quad
\frac{v_o}{v_s} = -\frac{2}{3} = -0.666667
$$

El resultado no depende del valor de $R$, porque todos los resistores son iguales.

*Verificación.*
Con $v_s = 3\,\text{V}$: $v_o = -2\,\text{V}$ y $v_{o1} = -1\,\text{V}$.
En $n_1$ llegan $0.3 - 0.1 - 0.2 = 0\,\text{mA}$, y en la entrada inversora del segundo amplificador, a $-1\,\text{V}$, la corriente que baja a tierra por $R$, $-0.1\,\text{mA}$, es la que llega desde la salida, $(-2 + 1)/10 = -0.1\,\text{mA}$.
La netlist de la caja simula el circuito con $v_s = 1\,\text{V}$ y da la misma ganancia.
