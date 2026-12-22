*Planteo.*
En la figura 5.106 $v_i$ excita un puente cuyo vértice derecho va a tierra: la rama superior tiene 20 kΩ y 30 kΩ, con el vértice superior $T$ entre ellos, y la inferior, 40 kΩ y 80 kΩ, con el vértice inferior $B$.
$T$ y $B$ van a las entradas no inversoras de los dos amplificadores de la primera etapa de un amplificador de instrumentación; sus entradas inversoras, $n_1$ y $n_2$, se unen por 2 kΩ, y cada una tiene 10 kΩ a su salida ($v_{o1}$ arriba, $v_{o2}$ abajo).
La etapa de diferencia recibe $v_{o1}$ por 25 kΩ en su entrada inversora, con 500 kΩ de realimentación, y $v_{o2}$ por 25 kΩ en la no inversora, con 500 kΩ a tierra.
Se pide la ganancia $v_o/v_i$, con amplificadores ideales.

*Ecuaciones.*
Las entradas no inversoras no toman corriente, así que el puente trabaja en vacío:

$$
v_T = v_i\,\frac{30}{20 + 30} = 0.6\,v_i,
\qquad
v_B = v_i\,\frac{80}{40 + 80} = \frac{2}{3}\,v_i
$$

En la primera etapa $v_{n1} = v_T$ y $v_{n2} = v_B$; la corriente $(v_T - v_B)/2\,\text{k}\Omega$ del resistor de 2 kΩ recorre también los dos de 10 kΩ, y la etapa de diferencia tiene ganancia $500/25 = 20$:

$$
v_{o1} - v_{o2} = \left(1 + \frac{2 \cdot 10}{2}\right)(v_T - v_B),
\qquad
v_o = \frac{500}{25}\,(v_{o2} - v_{o1})
$$

*Solución.*

$$
v_o = 20 \cdot 11 \cdot (v_B - v_T) = 220\left(\frac{2}{3} - 0.6\right) v_i = \frac{220}{15}\,v_i
\quad\Rightarrow\quad
\frac{v_o}{v_i} = 14.6667
$$

*Verificación.*
Con $v_i = 15\,\text{mV}$: $v_T = 9\,\text{mV}$ y $v_B = 10\,\text{mV}$; por el resistor de 2 kΩ circulan $(9 - 10)/2 = -0.5\,\mu\text{A}$ de $n_1$ a $n_2$, que vienen de $v_{o1}$ por 10 kΩ, $v_{o1} = 9 - 5 = 4\,\text{mV}$, y siguen hacia $v_{o2}$ por 10 kΩ, $v_{o2} = 10 + 5 = 15\,\text{mV}$.
La etapa de diferencia da $v_o = 20\,(15 - 4) = 220\,\text{mV}$, y $220/15 = 14.6667$.
La netlist de la caja simula el circuito y da la misma ganancia.
