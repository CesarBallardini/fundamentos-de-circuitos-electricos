*Planteo.*
En la figura 5.71 la fuente de 1 mA alimenta un resistor de 4 kΩ a tierra, y esa tensión va a la entrada no inversora; ese conductor pasa con un puente sobre el que une los resistores de 1 kΩ y 2 kΩ, sin unirse a él.
La entrada inversora va a tierra por 2 kΩ y a la salida por 1 kΩ; $i_x$ es la corriente del resistor de 1 kΩ hacia el nodo de salida, que tiene una carga de 3 kΩ.
Se piden $i_x$ y la potencia del resistor de 3 kΩ, con el amplificador ideal.

*Ecuaciones.*
La entrada no inversora no toma corriente, así que todo el miliampere pasa por el resistor de 4 kΩ:

$$
v_p = 1\,\text{mA} \cdot 4\,\text{k}\Omega = 4\,\text{V} = v_n
$$

El resto es un amplificador no inversor:

$$
v_o = \left(1 + \frac{1\,\text{k}\Omega}{2\,\text{k}\Omega}\right) v_p,
\qquad
i_x = \frac{v_n - v_o}{1\,\text{k}\Omega},
\qquad
p = \frac{v_o^2}{3\,\text{k}\Omega}
$$

*Solución.*

$$
v_o = 1.5 \cdot 4 = 6\,\text{V},
\qquad
i_x = \frac{4 - 6}{1\,\text{k}\Omega} = -2\,\text{mA},
\qquad
p = \frac{36}{3\,\text{k}\Omega} = 12\,\text{mW}
$$

El signo negativo indica que la corriente del resistor de 1 kΩ va de la salida hacia la entrada inversora.

*Verificación.*
LCK en la entrada inversora: por el resistor de 2 kΩ bajan $4/2 = 2\,\text{mA}$, que llegan desde la salida por el de 1 kΩ.
Balance de potencia: la fuente entrega $1 \cdot 4 = 4\,\text{mW}$ y el amplificador $6 \cdot (2 + 2) = 24\,\text{mW}$; los resistores absorben $4 + 8 + 4 + 12 = 28\,\text{mW}$ (4 kΩ, 2 kΩ, 1 kΩ y 3 kΩ).
