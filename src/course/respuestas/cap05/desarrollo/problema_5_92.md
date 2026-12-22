*Planteo.*
La figura 5.109 es un puente amplificador: $v_i$ alimenta la entrada no inversora de un no inversor (30 kΩ de la entrada inversora a tierra y 60 kΩ de realimentación) y, por 20 kΩ, la entrada inversora de un inversor con 50 kΩ de realimentación.
La carga $R_L$ va entre las dos salidas, $v_{o1}$ (arriba) y $v_{o2}$ (abajo), y $v_o = v_{o1} - v_{o2}$ es su tensión.
Se pide la ganancia $v_o/v_i$, con amplificadores ideales.

*Ecuaciones.*
No inversor e inversor:

$$
v_{o1} = \left(1 + \frac{60}{30}\right) v_i = 3v_i,
\qquad
v_{o2} = -\frac{50}{20}\,v_i = -2.5v_i
$$

Cada salida ideal es una fuente de tensión, así que $R_L$ no cambia $v_{o1}$ ni $v_{o2}$.

*Solución.*

$$
v_o = v_{o1} - v_{o2} = 3v_i + 2.5v_i
\quad\Rightarrow\quad
\frac{v_o}{v_i} = 5.5
$$

*Verificación.*
Con $v_i = 1\,\text{V}$: en la entrada inversora del no inversor, a 1 V, bajan a tierra $1/30\,\text{mA}$, que llegan por 60 kΩ desde la salida, $v_{o1} = 1 + 2 = 3\,\text{V}$; por el 20 kΩ del inversor circulan 0.05 mA, que en 50 kΩ dan $v_{o2} = -2.5\,\text{V}$.
La carga ve la suma de los módulos de las dos salidas, $3 + 2.5 = 5.5\,\text{V}$, más que cualquiera de ellas contra tierra; ésa es la ventaja del puente.
La netlist de la caja simula el circuito con $R_L = 10\,\text{k}\Omega$ y da la misma ganancia.
