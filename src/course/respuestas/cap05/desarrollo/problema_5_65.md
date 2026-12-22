*Planteo.*
En la figura 5.92 la fuente de 6 mV llega por 50 kΩ a la entrada no inversora de un seguidor.
La salida del seguidor alimenta un inversor con 10 kΩ de entrada y 30 kΩ de realimentación, y la salida del inversor llega por 20 kΩ a la entrada no inversora de un no inversor con 40 kΩ de la entrada inversora a tierra y 8 kΩ de la salida a esa entrada.
Se pide $v_o$, con amplificadores ideales.

*Ecuaciones.*
Las entradas no inversoras no toman corriente, así que los resistores de 50 kΩ y de 20 kΩ no tienen caída.
Ganancias de las tres etapas:

$$
1,
\qquad
-\frac{30}{10} = -3,
\qquad
1 + \frac{8}{40} = 1.2
$$

*Solución.*

$$
v_o = 6\,\text{mV} \cdot 1 \cdot (-3) \cdot 1.2 = -21.6\,\text{mV}
$$

*Verificación.*
Etapa por etapa: el seguidor entrega 6 mV; por el resistor de 10 kΩ circulan 0.6 µA, que en 30 kΩ dejan la salida del inversor en −18 mV; el no inversor tiene −18 mV en las dos entradas, bajan a tierra $-18/40 = -0.45\,\mu\text{A}$ y $v_o = -18 - 0.45 \cdot 8 = -21.6\,\text{mV}$.
La netlist de la caja simula el circuito y da el mismo valor.
