*Planteo.*
En la figura 5.96 el amplificador A es un sumador inversor de 1 V y 2 V, cada una por 10 kΩ, con 30 kΩ de realimentación, y B, uno de 3 V y 4 V, cada una por 10 kΩ, con 20 kΩ.
C es un amplificador de diferencia: la salida $v_{oA}$ llega por 20 kΩ a su entrada inversora, con 40 kΩ de realimentación, y la salida $v_{oB}$ pasa por el divisor de 60 kΩ y 10 kΩ a su entrada no inversora.
Se pide $v_o$, con amplificadores ideales.

*Ecuaciones.*
Sumadores A y B:

$$
v_{oA} = -\frac{30}{10}\,(1 + 2) = -9\,\text{V},
\qquad
v_{oB} = -\frac{20}{10}\,(3 + 4) = -14\,\text{V}
$$

En C el divisor fija $v_p$, y la LCK en la entrada inversora, con $v_n = v_p$, da

$$
v_p = v_{oB}\,\frac{10}{60 + 10},
\qquad
v_o = \left(1 + \frac{40}{20}\right) v_p - \frac{40}{20}\,v_{oA}
$$

*Solución.*

$$
v_p = -14 \cdot \frac{1}{7} = -2\,\text{V},
\qquad
v_o = 3 \cdot (-2) - 2 \cdot (-9) = -6 + 18 = 12\,\text{V}
$$

*Verificación.*
LCK en la entrada inversora de C, a −2 V: llegan por 20 kΩ $(-9 + 2)/20 = -0.35\,\text{mA}$, que siguen por 40 kΩ: $v_o = -2 + 0.35 \cdot 40 = 12\,\text{V}$.
La netlist de la caja simula el circuito y da el mismo valor.
