*Planteo.*
En la figura 5.99 la fuente de 1.8 V llega por 5 kΩ a la entrada no inversora de un no inversor con 10 kΩ de la entrada inversora a tierra y 50 kΩ de realimentación.
Su salida alimenta un seguidor, cuya salida tiene la carga de 4 kΩ con la tensión $v_L$.
Se pide $v_L$, con amplificadores ideales.

*Ecuaciones.*
La entrada no inversora no toma corriente, así que el resistor de 5 kΩ no tiene caída y $v_p = 1.8\,\text{V}$.
No inversor y seguidor:

$$
v_{o1} = \left(1 + \frac{50}{10}\right) \cdot 1.8,
\qquad
v_L = v_{o1}
$$

*Solución.*

$$
v_L = 6 \cdot 1.8 = 10.8\,\text{V}
$$

*Verificación.*
En la entrada inversora del primer amplificador, a 1.8 V, bajan a tierra $1.8/10 = 0.18\,\text{mA}$, que llegan por 50 kΩ desde la salida: $v_{o1} = 1.8 + 0.18 \cdot 50 = 10.8\,\text{V}$.
El seguidor entrega a la carga $10.8/4 = 2.7\,\text{mA}$ sin cargar al primer amplificador.
La netlist de la caja simula el circuito y da el mismo valor.
