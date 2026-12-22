*Planteo.*
En la figura 5.93 la fuente de 4 V llega por 20 kΩ a un inversor con 40 kΩ de realimentación.
Un sumador inversor con 100 kΩ de realimentación recibe la salida $v_{o1}$ del inversor por 20 kΩ, la fuente de 6 V por 25 kΩ y la de 2 V por 10 kΩ.
El cable del 25 kΩ cruza la entrada del sumador sin puente: se toma como un nodo.
Se pide $v_o$, con amplificadores ideales.

*Ecuaciones.*
Inversor y sumador, con sus entradas inversoras como tierra virtual (corrientes en mA, resistencias en kΩ):

$$
v_{o1} = -\frac{40}{20} \cdot 4 = -8\,\text{V},
\qquad
v_o = -100\left(\frac{6}{25} + \frac{v_{o1}}{20} + \frac{2}{10}\right)
$$

*Solución.*

$$
v_o = -100\,(0.24 - 0.4 + 0.2) = -100 \cdot 0.04 = -4\,\text{V}
$$

*Verificación.*
Por superposición: la fuente de 6 V aporta $-4 \cdot 6 = -24\,\text{V}$; la de 4 V pasa por dos inversiones, $(-2)(-5) \cdot 4 = 40\,\text{V}$; y la de 2 V aporta $-10 \cdot 2 = -20\,\text{V}$; la suma es $-4\,\text{V}$.
La netlist de la caja simula el circuito y da el mismo valor.
