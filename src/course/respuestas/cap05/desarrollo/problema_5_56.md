*Planteo.*
La figura 5.83 tiene dos inversores en cascada: el primero con 1 kΩ de entrada y 10 kΩ de realimentación, y el segundo, que toma la salida del primero, con 20 kΩ de entrada y 40 kΩ de realimentación.
Se pide la ganancia $v_o/v_i$, con amplificadores ideales.

*Ecuaciones.*
Cada inversor tiene su entrada inversora como tierra virtual, así que su ganancia es $-R_f/R_1$:

$$
\frac{v_{o1}}{v_i} = -\frac{10}{1} = -10,
\qquad
\frac{v_o}{v_{o1}} = -\frac{40}{20} = -2
$$

La salida de un amplificador ideal es una fuente de tensión, de modo que el resistor de 20 kΩ de la segunda etapa no cambia $v_{o1}$.

*Solución.*

$$
\frac{v_o}{v_i} = (-10)(-2) = 20
$$

*Verificación.*
Con $v_i = 1\,\text{mV}$: por el resistor de 1 kΩ circula 1 µA, que en 10 kΩ deja $v_{o1} = -10\,\text{mV}$; por el de 20 kΩ circulan $-0.5\,\mu\text{A}$, que en 40 kΩ dan $v_o = 20\,\text{mV}$.
La netlist de la caja simula el circuito y da la misma ganancia.
