*Planteo.*
En la figura 5.60 la fuente de 3 V llega por 4 kΩ a la entrada inversora, que se une a la salida por 10 kΩ; una fuente de 1 V (con el $+$ arriba) fija la entrada no inversora.
Se pide $v_o$ con el amplificador ideal.

*Ecuaciones.*
Con la realimentación negativa, $v_n = v_p = 1\,\text{V}$, y la LCK en la entrada inversora es

$$
\frac{3 - 1}{4\,\text{k}\Omega} = \frac{1 - v_o}{10\,\text{k}\Omega}
$$

*Solución.*
Por el resistor de 4 kΩ circulan 0.5 mA, que en el de 10 kΩ producen 5 V:

$$
v_o = 1 - 5 = -4\,\text{V}
$$

*Verificación.*
Por superposición: la fuente de 3 V sola ve un inversor, $-(10/4) \cdot 3 = -7.5\,\text{V}$, y la de 1 V sola ve un no inversor, $(1 + 10/4) \cdot 1 = 3.5\,\text{V}$; la suma es $-4\,\text{V}$.
