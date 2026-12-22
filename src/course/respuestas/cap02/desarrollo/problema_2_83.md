*Planteo.*
La batería de 24 V, con el fusible de 60 mA y 2 Ω en serie, alimenta el nodo $F$; de $F$ baja el divisor $R_1$–$R_2$, con el nodo $M$ en el medio.
El dispositivo 2 (24 V, 480 mW) está entre $F$ y la línea inferior, en paralelo con $R_1 + R_2$, y el dispositivo 1 (9 V, 45 mW) entre $M$ y la línea inferior, en paralelo con $R_2$.
Se piden $R_1$ y $R_2$ para que cada dispositivo reciba su tensión nominal.

*Ecuaciones.*
Las corrientes nominales de los dispositivos son $i = p/v$:

$$
i_2 = \frac{0.480}{24} = 20\,\text{mA},
\qquad
i_1 = \frac{0.045}{9} = 5\,\text{mA}
$$

Con $v_F = 24\,\text{V}$ y $v_M = 9\,\text{V}$ hay una ecuación por resistor, y falta un dato: la corriente $i_{R2}$ de $R_2$.
Se elige $i_{R2} = 25\,\text{mA}$, cinco veces la del dispositivo 1, para que la tensión de $M$ dependa poco de la carga:

$$
R_2 = \frac{9}{i_{R2}},
\qquad
R_1 = \frac{24 - 9}{i_{R2} + i_1}
$$

*Solución.*

$$
R_2 = \frac{9}{0.025} = 360\,\Omega,
\qquad
R_1 = \frac{15}{0.030} = 500\,\Omega
$$

La batería entrega $20 + 30 = 50\,\text{mA}$, por debajo de los 60 mA del fusible; es un diseño posible entre muchos, y cualquier $i_{R2}$ de hasta $60 - 25 = 35\,\text{mA}$ respeta el fusible.

*Verificación.*
El diseño despreció los 2 Ω del fusible; con los dispositivos como resistores ($24^2/0.48 = 1200\,\Omega$ y $9^2/0.045 = 1800\,\Omega$), el análisis nodal con el fusible da

$$
\begin{aligned}
F:\quad & \frac{v_F - 24}{2} + \frac{v_F}{1200} + \frac{v_F - v_M}{500} = 0 \\
M:\quad & \frac{v_M - v_F}{500} + \frac{v_M}{360} + \frac{v_M}{1800} = 0
\end{aligned}
$$

De $M$, $v_M \cdot 0.0053333 = v_F \cdot 0.002$, es decir $v_M = 0.375\,v_F$ (sin el fusible, $0.375 \cdot 24 = 9\,\text{V}$).
En $F$, $v_F (0.5 + 0.00083333 + 0.00125) = 12$, así que $v_F = 12/0.50208333 = 23.9004\,\text{V}$ y $v_M = 8.9627\,\text{V}$.
La corriente del fusible es $(24 - 23.9004)/2 = 49.79\,\text{mA}$, y las dos tensiones quedan un 0.41 % por debajo de las nominales.
