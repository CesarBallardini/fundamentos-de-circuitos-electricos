*Planteo.*
En la figura 5.86, con $R = 10\,\text{k}\Omega$, el primer amplificador es un no inversor: $v_s$ está en su entrada no inversora, $R$ va de su entrada inversora a tierra y $2R$ de la salida a esa entrada.
Su salida $v_{o1}$ llega por $R$ a un inversor con $4R$ de realimentación.
Se pide $v_o/v_s$, con amplificadores ideales.

*Ecuaciones.*
No inversor e inversor:

$$
\frac{v_{o1}}{v_s} = 1 + \frac{2R}{R} = 3,
\qquad
\frac{v_o}{v_{o1}} = -\frac{4R}{R} = -4
$$

*Solución.*

$$
\frac{v_o}{v_s} = 3 \cdot (-4) = -12
$$

El valor de $R$ no interviene: sólo cuentan los cocientes.

*Verificación.*
Con $v_s = 1\,\text{V}$ y $R = 10\,\text{k}\Omega$: en la entrada inversora del primer amplificador, a 1 V, bajan a tierra 0.1 mA, que llegan por $2R$ desde la salida, así que $v_{o1} = 1 + 0.1 \cdot 20 = 3\,\text{V}$; por el $R$ del inversor circulan 0.3 mA, que en $4R$ dan $v_o = -12\,\text{V}$.
La netlist de la caja simula el circuito y da la misma ganancia.
