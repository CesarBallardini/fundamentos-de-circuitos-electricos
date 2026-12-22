*Planteo.*
En la figura 5.51 la fuente $v_s$ llega por 5 kΩ a la entrada inversora, que se une a la salida por 25 kΩ; la entrada no inversora va a tierra por un resistor de 10 kΩ.
Se pide la ganancia $v_o/v_s$ con el amplificador ideal.

*Ecuaciones.*
Por el resistor de 10 kΩ no circula corriente, porque la entrada no inversora no la toma: $v_p = 0$ y, con la realimentación negativa, $v_n = 0$.
La LCK en la entrada inversora es

$$
\frac{v_s - 0}{5\,\text{k}\Omega} = \frac{0 - v_o}{25\,\text{k}\Omega}
$$

*Solución.*

$$
\frac{v_o}{v_s} = -\frac{25\,\text{k}\Omega}{5\,\text{k}\Omega} = -5
$$

Es un amplificador inversor; el resistor de 10 kΩ no cambia la ganancia.

*Verificación.*
Con ganancia de lazo abierto finita $A$, $v_n = (25 v_s + 5 v_o)/30$ y $v_o = -A v_n$, de donde $v_o/v_s = -5/(1 + 6/A)$, que tiende a −5 cuando $A \to \infty$.
La netlist de la caja simula el circuito con $v_s = 1\,\text{V}$ y da $v_o = -5\,\text{V}$.
