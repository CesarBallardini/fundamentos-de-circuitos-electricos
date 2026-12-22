*Planteo.*
En la figura 5.85 la fuente de 0.6 V alimenta, por 1 kΩ, el nodo A, que tiene 3 kΩ a tierra y va a la entrada no inversora de un seguidor de tensión.
Un inversor recibe la salida del seguidor por 2 kΩ y el nodo A por 5 kΩ, con 10 kΩ de realimentación; su salida $v_o$ tiene una carga de 4 kΩ a tierra.
Se pide $i_o$, la corriente que sube por el resistor de 4 kΩ hacia la salida, con amplificadores ideales.

*Ecuaciones.*
El seguidor no toma corriente y su salida vale $v_A$; la entrada inversora del inversor es una tierra virtual, así que el resistor de 5 kΩ saca del nodo A la corriente $v_A/5\,\text{k}\Omega$.
LCK en A (corrientes en mA, resistencias en kΩ):

$$
\frac{0.6 - v_A}{1} = \frac{v_A}{3} + \frac{v_A}{5}
$$

Sumador inversor e $i_o$:

$$
v_o = -10\left(\frac{v_A}{2} + \frac{v_A}{5}\right) = -7\,v_A,
\qquad
i_o = \frac{0 - v_o}{4\,\text{k}\Omega}
$$

*Solución.*

$$
v_A = \frac{0.6}{1 + 1/3 + 1/5} = \frac{0.6}{1.533333} = 0.391304\,\text{V}
$$

$$
v_o = -7 \cdot 0.391304 = -2.739130\,\text{V},
\qquad
i_o = \frac{2.739130}{4} = 0.684783\,\text{mA}
$$

*Verificación.*
Con el equivalente de Thevenin de la fuente, el de 1 kΩ y el de 3 kΩ ($0.6 \cdot 3/4 = 0.45\,\text{V}$ detrás de $1 \parallel 3 = 0.75\,\text{k}\Omega$) cargado por los 5 kΩ que van a la tierra virtual: $v_A = 0.45 \cdot 5/5.75 = 0.391304\,\text{V}$, igual.
Balance de corrientes en A: llegan $0.6 - 0.391304 = 0.208696\,\text{mA}$ y salen $0.130435 + 0.078261 = 0.208696\,\text{mA}$.
La netlist de la caja simula el circuito y da el mismo $i_o$.
