*Planteo.*
Un amplificador promediador es un sumador inversor que entrega el promedio de sus entradas cambiado de signo: $-v_o = \tfrac{1}{4}(v_1 + v_2 + v_3 + v_4)$.
Se pide diseñarlo para cuatro entradas con un resistor de realimentación $R_f = 10\,\text{k}\Omega$.
El esquema muestra el circuito elegido: cada entrada llega por su resistor $R$ a la entrada inversora, $R_f$ une esa entrada con la salida y la entrada no inversora va a tierra.

*Ecuaciones.*
Con la entrada inversora como tierra virtual, el sumador con entradas iguales $R$ da

$$
v_o = -\frac{R_f}{R}\,(v_1 + v_2 + v_3 + v_4)
$$

y para promediar hace falta $R_f/R = 1/4$.

*Solución.*

$$
R = 4R_f = 40\,\text{k}\Omega
$$

Las cuatro entradas llevan 40 kΩ y la realimentación 10 kΩ.

*Verificación.*
Con entradas de 1, 2, 3 y 4 V, llegan a la tierra virtual $25 + 50 + 75 + 100 = 250\,\mu\text{A}$, que en 10 kΩ dan $v_o = -2.5\,\text{V}$, el promedio $(1 + 2 + 3 + 4)/4 = 2.5\,\text{V}$ cambiado de signo.
Con las cuatro entradas iguales a $v$, la salida es $-v$, como debe dar un promedio.
La netlist de la caja simula el promediador con esas entradas y da −2.5 V.
