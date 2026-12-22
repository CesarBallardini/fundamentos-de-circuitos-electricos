*Planteo.*
La figura 5.101 tiene dos amplificadores en cascada.
El primero tiene 1 V en la entrada no inversora, 10 kΩ de la entrada inversora a tierra y 20 kΩ de la salida $v_{o1}$ a esa entrada.
El segundo tiene 2 V en la entrada no inversora; su entrada inversora $n_2$ recibe $v_{o1}$ por 30 kΩ y tiene 40 kΩ a la salida $v_o$.
Se pide $v_o$; el libro pide PSpice y aquí se usa ngspice, con amplificadores ideales.

*Ecuaciones.*
El primero es un no inversor:

$$
v_{o1} = \left(1 + \frac{20}{10}\right) \cdot 1 = 3\,\text{V}
$$

En el segundo, $v_{n2} = v_{p2} = 2\,\text{V}$, y la LCK en $n_2$ iguala la corriente que llega por 30 kΩ con la que sigue por 40 kΩ:

$$
\frac{3 - 2}{30} = \frac{2 - v_o}{40}
$$

*Solución.*

$$
v_o = 2 - \frac{40}{30} = \frac{2}{3} = 0.666667\,\text{V}
$$

*Verificación.*
El segundo amplificador es uno de diferencia sin divisor en la entrada no inversora: $v_o = (1 + 40/30) \cdot 2 - (40/30) \cdot 3 = 4.666667 - 4 = 0.666667\,\text{V}$.
La netlist de la caja simula el circuito en ngspice y da el mismo valor.
