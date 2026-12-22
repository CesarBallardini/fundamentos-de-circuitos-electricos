*Planteo.*
La figura 5.84 tiene tres etapas.
La primera es un inversor de $v_{s1}$, con 25 kΩ de entrada y 50 kΩ de realimentación; la segunda, un sumador inversor con 100 kΩ de realimentación que recibe la salida $v_{o1}$ de la primera por 100 kΩ y $v_{s2}$ por 50 kΩ.
La tercera es un no inversor: la salida $v_{o2}$ del sumador va a su entrada no inversora, y tiene 50 kΩ de la entrada inversora a tierra y 100 kΩ de la salida a esa entrada.
Se pide $v_o$ en función de $v_{s1}$ y $v_{s2}$, con amplificadores ideales.

*Ecuaciones.*
Inversor y sumador, con sus entradas inversoras como tierra virtual:

$$
v_{o1} = -\frac{50}{25}\,v_{s1} = -2v_{s1},
\qquad
v_{o2} = -100\left(\frac{v_{o1}}{100} + \frac{v_{s2}}{50}\right) = -(v_{o1} + 2v_{s2})
$$

No inversor:

$$
v_o = \left(1 + \frac{100}{50}\right) v_{o2} = 3\,v_{o2}
$$

*Solución.*

$$
v_{o2} = 2v_{s1} - 2v_{s2}
\quad\Rightarrow\quad
v_o = 6v_{s1} - 6v_{s2}
$$

*Verificación.*
Con $v_{s1} = 1\,\text{V}$ y $v_{s2} = 0.25\,\text{V}$: $v_{o1} = -2\,\text{V}$; al sumador llegan $-2/100 + 0.25/50 = -0.015\,\text{mA}$, que en 100 kΩ dan $v_{o2} = 1.5\,\text{V}$, y la salida es $3 \cdot 1.5 = 4.5\,\text{V} = 6 - 1.5$.
La prueba de la respuesta simula el circuito en ngspice con esas fuentes y obtiene 4.5 V.
