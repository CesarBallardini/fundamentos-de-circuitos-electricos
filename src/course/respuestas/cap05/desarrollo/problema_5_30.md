*Planteo.*
En la figura 5.68 la fuente de 1.2 V va a la entrada no inversora de un seguidor de tensión, cuya salida alimenta un resistor de 60 kΩ hasta un nodo con 30 kΩ y 20 kΩ en paralelo a tierra; $i_x$ baja por el de 20 kΩ.
Se piden $i_x$ y la potencia que absorbe el resistor de 20 kΩ, con el amplificador ideal.

*Ecuaciones.*
El seguidor fija 1.2 V en su salida.
El paralelo vale $30 \parallel 20 = 12\,\text{k}\Omega$, y la tensión $v_x$ del nodo sale del divisor:

$$
v_x = 1.2 \cdot \frac{12}{60 + 12},
\qquad
i_x = \frac{v_x}{20\,\text{k}\Omega},
\qquad
p = \frac{v_x^2}{20\,\text{k}\Omega}
$$

*Solución.*

$$
v_x = 0.2\,\text{V},
\qquad
i_x = \frac{0.2}{20\,\text{k}\Omega} = 10\,\mu\text{A},
\qquad
p = \frac{0.2^2}{20\,\text{k}\Omega} = 2\,\mu\text{W}
$$

*Verificación.*
Otro método: la salida entrega $1.2/72\,\text{k}\Omega = 16.6667\,\mu\text{A}$, y el divisor de corriente da al de 20 kΩ la fracción $30/50$: $16.6667 \cdot 0.6 = 10\,\mu\text{A}$.
La potencia también es $i_x^2 \cdot 20\,\text{k}\Omega = (10^{-5})^2 \cdot 2 \times 10^4 = 2\,\mu\text{W}$.
