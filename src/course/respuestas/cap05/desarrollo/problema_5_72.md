*Planteo.*
En la figura 5.98 la fuente de 0.4 V llega por 20 kΩ a la entrada no inversora de un seguidor.
La salida del seguidor llega por 100 kΩ a un inversor con 250 kΩ de realimentación, cuya salida tiene la carga de 2 kΩ con la tensión $v_L$.
Se pide $v_L$, con amplificadores ideales.

*Ecuaciones.*
La entrada no inversora del seguidor no toma corriente: el resistor de 20 kΩ no tiene caída y el seguidor entrega 0.4 V.
El inversor tiene su entrada inversora como tierra virtual:

$$
v_L = -\frac{250}{100} \cdot 0.4
$$

*Solución.*

$$
v_L = -2.5 \cdot 0.4 = -1\,\text{V}
$$

La carga de 2 kΩ no cambia $v_L$: la salida de un amplificador ideal es una fuente de tensión.

*Verificación.*
Por el resistor de 100 kΩ circulan $0.4/100 = 4\,\mu\text{A}$ hacia la tierra virtual, que siguen por 250 kΩ: $v_L = 0 - 4 \cdot 0.25 = -1\,\text{V}$.
Por la carga circulan $-1/2 = -0.5\,\text{mA}$, que entrega el amplificador junto con los 4 µA de la realimentación.
La netlist de la caja simula el circuito y da el mismo valor.
