*Planteo.*
Se resuelve por simulación el problema 5.61 (figura 5.88): la fuente de 0.4 V llega por 10 kΩ a un inversor con 20 kΩ de realimentación, y su salida $v_{o1}$ llega por 20 kΩ a un sumador inversor con 40 kΩ de realimentación, que recibe además −0.2 V por 10 kΩ.
El libro pide PSpice; aquí se usa ngspice, con cada amplificador ideal modelado como una fuente controlada de ganancia $10^6$.
Se pide $v_o$.

*Ecuaciones.*
A mano, con las entradas inversoras como tierra virtual:

$$
v_{o1} = -\frac{20}{10} \cdot 0.4 = -0.8\,\text{V},
\qquad
v_o = -40\left(\frac{v_{o1}}{20} + \frac{-0.2}{10}\right)
$$

*Solución.*

$$
v_o = -40\,(-0.04 - 0.02) = 2.4\,\text{V}
$$

*Verificación.*
La netlist de la caja simula el circuito en ngspice y da $v_o = 2.4\,\text{V}$, con una diferencia de una parte en $10^5$ o menos por la ganancia finita de las fuentes controladas.
Por superposición: la fuente de 0.4 V pasa por dos inversiones, $(-2)(-2) \cdot 0.4 = 1.6\,\text{V}$, y la de −0.2 V por una, $-4 \cdot (-0.2) = 0.8\,\text{V}$; la suma es 2.4 V.
