*Planteo.*
En la figura 5.70 la fuente de 4 mV fija la entrada no inversora de un amplificador no inversor, con 10 kΩ de la entrada inversora a tierra y 50 kΩ de realimentación.
La salida del amplificador alimenta, por 20 kΩ, con $i_x$ hacia la derecha, un nodo con 60 kΩ y 30 kΩ en paralelo a tierra; $v_o$ es la tensión de ese nodo.
Se piden $i_x$, $v_o$ y la potencia del resistor de 60 kΩ, con el amplificador ideal.

*Ecuaciones.*
La salida del amplificador vale

$$
v_a = \left(1 + \frac{50}{10}\right) \cdot 4\,\text{mV}
$$

El paralelo de 60 kΩ y 30 kΩ vale 20 kΩ, y el divisor con el resistor de 20 kΩ en serie da

$$
v_o = v_a \cdot \frac{20}{20 + 20},
\qquad
i_x = \frac{v_a - v_o}{20\,\text{k}\Omega},
\qquad
p = \frac{v_o^2}{60\,\text{k}\Omega}
$$

*Solución.*

$$
v_a = 24\,\text{mV},
\qquad
v_o = 12\,\text{mV},
\qquad
i_x = \frac{12\,\text{mV}}{20\,\text{k}\Omega} = 0.6\,\mu\text{A}
$$

$$
p = \frac{(12\,\text{mV})^2}{60\,\text{k}\Omega} = 2.4\,\text{nW}
$$

*Verificación.*
LCK en el nodo de salida: por el de 60 kΩ bajan $12/60 = 0.2\,\mu\text{A}$ y por el de 30 kΩ $12/30 = 0.4\,\mu\text{A}$, que suman $i_x = 0.6\,\mu\text{A}$.
La potencia también es $(0.2\,\mu\text{A})^2 \cdot 60\,\text{k}\Omega = 2.4\,\text{nW}$.
