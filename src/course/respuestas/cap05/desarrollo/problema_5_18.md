*Planteo.*
En la figura 5.57 la fuente de 2 mV llega por 2 kΩ a la entrada inversora, que se une a la salida por 10 kΩ; la entrada no inversora está a tierra.
De la salida bajan una carga de 8 kΩ a tierra y un resistor de 12 kΩ hasta el terminal $a$; el terminal $b$ es tierra, y entre $a$ y $b$ se conecta un resistor de 20 kΩ.
Se pide el equivalente de Thevenin a la izquierda de $a$-$b$ y la potencia que absorbe el resistor de 20 kΩ, con el amplificador ideal.

*Ecuaciones.*
Con $v_n = 0$, el inversor fija

$$
v_o = -\frac{10\,\text{k}\Omega}{2\,\text{k}\Omega} \cdot 2\,\text{mV}
$$

La salida ideal se comporta como una fuente de tensión: el resistor de 8 kΩ no cambia $v_o$, y entre la salida y $a$ sólo queda el resistor de 12 kΩ.

*Solución.*
$v_o = -10\,\text{mV}$.
A circuito abierto no circula corriente por el resistor de 12 kΩ, y al apagar la fuente de 2 mV la salida queda en 0 V con resistencia nula:

$$
V_{Th} = -10\,\text{mV},
\qquad
R_{Th} = 12\,\text{k}\Omega
$$

Con el resistor de 20 kΩ en $a$-$b$:

$$
p = \left(\frac{V_{Th}}{R_{Th} + 20\,\text{k}\Omega}\right)^2 \cdot 20\,\text{k}\Omega = \left(\frac{10\,\text{mV}}{32\,\text{k}\Omega}\right)^2 \cdot 20\,\text{k}\Omega = 1.953125\,\text{nW}
$$

*Verificación.*
Directamente en el circuito: la salida, a −10 mV, alimenta 12 kΩ y 20 kΩ en serie, y el divisor da $v_{ab} = -10 \cdot 20/32 = -6.25\,\text{mV}$; $p = (6.25\,\text{mV})^2/20\,\text{k}\Omega = 1.953125\,\text{nW}$.
Con $a$ unido a $b$ circulan $-10\,\text{mV}/12\,\text{k}\Omega = -0.833333\,\mu\text{A}$, y $V_{Th}/I_{cc} = 12\,\text{k}\Omega$.
