*Planteo.*
En la figura 5.49 la fuente $v_s$ llega por un resistor de 20 kΩ a la entrada no inversora; dos resistores de 10 kΩ forman un divisor entre la salida y tierra, y su punto medio va a la entrada inversora.
Con el amplificador ideal, por el resistor de 20 kΩ no circula corriente y $v_n = v_p$.
Se pide la ganancia $v_o/v_s$.

*Ecuaciones.*
Sin corriente en el resistor de 20 kΩ, $v_p = v_s$.
La entrada inversora no toma corriente, así que la LCK en el punto medio del divisor es

$$
\frac{v_o - v_n}{10\,\text{k}\Omega} = \frac{v_n}{10\,\text{k}\Omega},
\qquad
v_n = v_p = v_s
$$

*Solución.*
De la LCK, $v_o = 2v_n = 2v_s$:

$$
\frac{v_o}{v_s} = 1 + \frac{10\,\text{k}\Omega}{10\,\text{k}\Omega} = 2
$$

Es un amplificador no inversor; el resistor de 20 kΩ no cambia la ganancia.

*Verificación.*
Con ganancia de lazo abierto finita $A$: $v_o = A\,(v_s - v_o/2)$, de donde $v_o/v_s = A/(1 + A/2)$, que tiende a 2 cuando $A \to \infty$.
La netlist de la caja simula el circuito con $v_s = 1\,\text{V}$ y da $v_o = 2\,\text{V}$.
