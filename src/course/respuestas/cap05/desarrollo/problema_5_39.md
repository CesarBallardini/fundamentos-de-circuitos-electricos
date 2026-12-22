*Planteo.*
La figura 5.76 es un sumador inversor con 50 kΩ de realimentación y la entrada no inversora a tierra; llegan a la entrada inversora $+2\,\text{V}$ por 10 kΩ, $v_2$ por 20 kΩ y $-1\,\text{V}$ por 50 kΩ.
Se busca el valor de $v_2$ que da $v_o = -16.5\,\text{V}$, con el amplificador ideal.

*Ecuaciones.*
Con $v_n = 0$, la LCK en la tierra virtual iguala las corrientes de entrada con la que sigue por el resistor de 50 kΩ:

$$
\frac{2}{10\,\text{k}\Omega} + \frac{v_2}{20\,\text{k}\Omega} + \frac{-1}{50\,\text{k}\Omega} = \frac{0 - v_o}{50\,\text{k}\Omega}
$$

es decir, $v_o = -(5 \cdot 2 + 2.5\,v_2 + 1 \cdot (-1))$.

*Solución.*
Con $v_o = -16.5\,\text{V}$:

$$
10 + 2.5\,v_2 - 1 = 16.5
\quad\Rightarrow\quad
v_2 = \frac{7.5}{2.5} = 3\,\text{V}
$$

*Verificación.*
Con $v_2 = 3\,\text{V}$, las corrientes de entrada son $0.2 + 0.15 - 0.02 = 0.33\,\text{mA}$, que en 50 kΩ dan $v_o = -16.5\,\text{V}$.
La netlist de la caja lo resuelve en ngspice como problema inverso: fija la salida en −16.5 V y deja que una fuente controlada ajuste $v_2$ hasta que la entrada inversora quede en 0 V; da 3 V.
Una segunda copia, el sumador con $v_2 = 3\,\text{V}$, da la salida de −16.5 V.
