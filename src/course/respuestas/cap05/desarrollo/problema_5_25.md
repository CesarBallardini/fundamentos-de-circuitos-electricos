*Planteo.*
En la figura 5.63 la fuente de 2 V va a la entrada no inversora de un seguidor de tensión, cuya salida alimenta un resistor de 12 kΩ en serie con uno de 20 kΩ a tierra.
Se pide $v_o$, la tensión del resistor de 20 kΩ, con el amplificador ideal.

*Ecuaciones.*
El seguidor fija su salida en la tensión de entrada, 2 V, sin tomar corriente de la fuente.
Los dos resistores forman un divisor de esa tensión:

$$
v_o = 2 \cdot \frac{20\,\text{k}\Omega}{12\,\text{k}\Omega + 20\,\text{k}\Omega}
$$

*Solución.*

$$
v_o = 2 \cdot \frac{20}{32} = 1.25\,\text{V}
$$

*Verificación.*
Por los dos resistores circulan $2/32 = 0.0625\,\text{mA}$; el de 12 kΩ cae $0.75\,\text{V}$, y $2 - 0.75 = 1.25\,\text{V}$.
La corriente la entrega la salida del amplificador; la fuente de 2 V no entrega ninguna.
