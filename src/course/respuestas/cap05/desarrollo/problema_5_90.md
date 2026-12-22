*Planteo.*
La figura 5.107 es un amplificador de corriente: la fuente $i_s$ inyecta su corriente en el nodo $A$, la entrada inversora, que tiene 5 kΩ a tierra y 20 kΩ a la salida $v_o$.
De la salida bajan 4 kΩ hasta el nodo $B$ y 2 kΩ de $B$ a tierra; $B$ va a la entrada no inversora, e $i_o$ es la corriente que baja por el resistor de 2 kΩ.
Se pide la ganancia de corriente $i_o/i_s$, con el amplificador ideal.

*Ecuaciones.*
Con $v_A = v_B$ y sin corriente por las entradas, la LCK en $B$ y en $A$ da (corrientes en mA, resistencias en kΩ)

$$
\frac{v_o - v_B}{4} = \frac{v_B}{2},
\qquad
i_s = \frac{v_A}{5} + \frac{v_A - v_o}{20}
$$

e $i_o = v_B/2$.

*Solución.*
La primera da $v_o = 3v_B$; en la segunda, con $v_A = v_B$:

$$
i_s = \frac{v_B}{5} + \frac{v_B - 3v_B}{20} = \frac{v_B}{10}
\quad\Rightarrow\quad
v_B = 10\,i_s,
\qquad
i_o = \frac{v_B}{2} = 5\,i_s
$$

$$
\frac{i_o}{i_s} = 5
$$

*Verificación.*
Con $i_s = 1\,\text{mA}$: $v_A = v_B = 10\,\text{V}$ y $v_o = 30\,\text{V}$; en $A$ bajan 2 mA por 5 kΩ y llegan $(30 - 10)/20 = 1\,\text{mA}$ desde la salida, de modo que la fuente aporta $2 - 1 = 1\,\text{mA}$; por el de 4 kΩ circulan $(30 - 10)/4 = 5\,\text{mA}$, iguales a $i_o = 10/2 = 5\,\text{mA}$.
La netlist de la caja simula el circuito con $i_s = 1\,\text{A}$ y da la misma ganancia.
