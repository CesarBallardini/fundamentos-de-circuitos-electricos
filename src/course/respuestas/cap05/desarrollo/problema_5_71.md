*Planteo.*
En la figura 5.97 la fuente de 2 V llega por 5 kΩ a un inversor con 20 kΩ de realimentación; su entrada no inversora va a tierra por 10 kΩ.
La fuente de 3 V alimenta un seguidor, cuya salida llega por 10 kΩ a la entrada no inversora de un no inversor con 30 kΩ de la entrada inversora a tierra y 50 kΩ de realimentación.
Un sumador inversor con 100 kΩ de realimentación recibe la salida $v_{o1}$ del inversor por 40 kΩ y la $v_{o2}$ del no inversor por 80 kΩ; su entrada no inversora va a tierra por 20 kΩ.
Se pide $v_o$, con amplificadores ideales.

*Ecuaciones.*
Las entradas no inversoras no toman corriente: los resistores de 10 kΩ y 20 kΩ que llegan a ellas no tienen caída, y esas entradas quedan en 0 V (inversor y sumador) o en 3 V (no inversor).

$$
v_{o1} = -\frac{20}{5} \cdot 2 = -8\,\text{V},
\qquad
v_{o2} = \left(1 + \frac{50}{30}\right) \cdot 3 = 8\,\text{V}
$$

$$
v_o = -100\left(\frac{v_{o1}}{40} + \frac{v_{o2}}{80}\right)
$$

*Solución.*

$$
v_o = -100\,(-0.2 + 0.1) = 10\,\text{V}
$$

*Verificación.*
En el no inversor, la entrada inversora está en 3 V: bajan a tierra $3/30 = 0.1\,\text{mA}$, que llegan por 50 kΩ desde la salida, $v_{o2} = 3 + 0.1 \cdot 50 = 8\,\text{V}$.
Por superposición en el sumador: $-2.5 \cdot (-8) = 20\,\text{V}$ y $-1.25 \cdot 8 = -10\,\text{V}$; la suma es 10 V.
La netlist de la caja simula el circuito y da el mismo valor.
