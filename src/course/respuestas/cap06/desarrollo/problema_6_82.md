*Planteo.*
Se pide un circuito con amplificador operacional que dé $v_o = 10v_s + 2\int v_s\,dt$.
La respuesta es el amplificador no inversor del esquema: $v_s$ entra por la entrada no inversora; de la entrada inversora $n$ a tierra va $R_i$, y de la salida a $n$, $R_f$ en serie con $C$.
Es un diseño posible; hay otros.

*Ecuaciones.*
Con el amplificador ideal, $v_n = v_s$; la corriente $v_s/R_i$ que baja por $R_i$ llega desde la salida por $R_f$ y $C$ (la entrada no toma corriente):

$$
v_o - v_s = R_f\,\frac{v_s}{R_i} + \frac{1}{C}\int \frac{v_s}{R_i}\,dt
\quad\Rightarrow\quad
v_o = \left(1 + \frac{R_f}{R_i}\right)v_s + \frac{1}{R_iC}\int v_s\,dt
$$

Hace falta $1 + R_f/R_i = 10$ y $1/(R_iC) = 2\,\text{s}^{-1}$.

*Solución.*
Con $R_i = 100\,\text{k}\Omega$:

$$
R_f = 9R_i = 900\,\text{k}\Omega,
\qquad
C = \frac{1}{2 \cdot 100 \times 10^{3}} = 5 \times 10^{-6}\,\text{F} = 5\,\mu\text{F}
$$

con el capacitor descargado al comienzo.

*Verificación.*
Con $v_s = \operatorname{sen}2t$, la fórmula da $v_o = 10\operatorname{sen}2t + 2 \cdot \tfrac{1}{2}(1 - \cos 2t) = 10\operatorname{sen}2t + 1 - \cos 2t$.
La prueba de la solución simula el circuito con esa entrada (netlist `problema-6-82.cir`) y compara la salida en 0.5, 1, 2.5 y 4 s con esa expresión.
