*Planteo.*
Se pide un circuito de un solo amplificador operacional que dé $v_o = -\int_0^t (v_1 + 4v_2 + 10v_3)\,dt$, con capacitor de integración $C = 2\,\mu\text{F}$, y los valores de los demás elementos.
La respuesta es el integrador sumador del esquema: cada entrada $v_k$ llega por su resistor $R_k$ a la entrada inversora $n$, el capacitor $C$ va de la salida a $n$ y la entrada no inversora va a tierra.
Es un diseño posible; hay otros.

*Ecuaciones.*
La LCK en la tierra virtual $n$:

$$
\frac{v_1}{R_1} + \frac{v_2}{R_2} + \frac{v_3}{R_3} + C\,\frac{dv_o}{dt} = 0
\quad\Rightarrow\quad
v_o = -\int_0^t \left(\frac{v_1}{R_1C} + \frac{v_2}{R_2C} + \frac{v_3}{R_3C}\right)dt
$$

Cada peso $k$ pide $R = 1/(kC)$.

*Solución.*

$$
R_1 = \frac{1}{1 \cdot 2 \times 10^{-6}} = 500\,\text{k}\Omega,
\qquad
R_2 = \frac{1}{4 \cdot 2 \times 10^{-6}} = 125\,\text{k}\Omega,
\qquad
R_3 = \frac{1}{10 \cdot 2 \times 10^{-6}} = 50\,\text{k}\Omega
$$

*Verificación.*
Los productos $R_kC$ valen 1 s, 0.25 s y 0.1 s, cuyas inversas son los pesos 1, 4 y 10.
Con $v_1 = v_2 = v_3 = 1\,\text{V}$ de cd, las corrientes de entrada son 2, 8 y 20 µA, que suman 30 µA y cargan el capacitor a $30\,\mu\text{A}/2\,\mu\text{F} = 15\,\text{V/s}$: $v_o = -15t = -(1 + 4 + 10)\,t$.
La prueba de la solución lo simula con la netlist `problema-6-71.cir`.
