*Planteo.*
En la figura 5.95 la fuente de 10 mV llega por 5 kΩ a la entrada inversora $n_1$ de un inversor con 15 kΩ de realimentación.
Su salida $v_{o1}$ va a la entrada no inversora de un segundo amplificador con 2 kΩ de la entrada inversora a tierra y 6 kΩ de la salida $v_o$ a esa entrada; la carga es de 1 kΩ.
Aquí $R_f = \infty$: el resistor $R_f$, que uniría $v_o$ con $n_1$, es un circuito abierto.
Se pide $v_o$, con amplificadores ideales.

*Ecuaciones.*
Inversor y no inversor:

$$
\frac{v_{o1}}{v_s} = -\frac{15}{5} = -3,
\qquad
\frac{v_o}{v_{o1}} = 1 + \frac{6}{2} = 4
$$

La carga de 1 kΩ no cambia $v_o$, porque la salida de un amplificador ideal es una fuente de tensión.

*Solución.*

$$
v_o = 10\,\text{mV} \cdot (-3) \cdot 4 = -120\,\text{mV}
$$

*Verificación.*
Etapa por etapa: por el resistor de 5 kΩ circulan 2 µA, que en 15 kΩ dejan $v_{o1} = -30\,\text{mV}$; en la entrada inversora del segundo amplificador, a −30 mV, bajan a tierra $-30/2 = -15\,\mu\text{A}$, que llegan por 6 kΩ desde la salida: $v_o = -30 - 15 \cdot 6 = -120\,\text{mV}$.
La netlist de la caja simula el circuito y da el mismo valor.
