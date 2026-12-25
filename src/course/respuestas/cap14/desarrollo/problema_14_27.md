*Planteo.*
Se pide diseñar un circuito resonante RLC en serie (esquema propio) con $\omega_0 = 40\,\text{rad/s}$ y $B = 10\,\text{rad/s}$.
Son dos condiciones para tres elementos: uno se elige, y aquí se toma $R = 10\,\Omega$; hay otros diseños válidos.

*Ecuaciones.*
Para el RLC en serie,

$$
B = \frac{R}{L},
\qquad
\omega_0 = \frac{1}{\sqrt{LC}},
\qquad
Q = \frac{\omega_0}{B}
$$

*Solución.*

$$
L = \frac{R}{B} = \frac{10}{10} = 1\,\text{H},
\qquad
C = \frac{1}{\omega_0^2 L} = \frac{1}{1600 \cdot 1} = 0.625\,\text{mF},
\qquad
Q = \frac{40}{10} = 4
$$

Con otra $R$, el diseño es $L = R/10$ y $C = 1/(1600\,L)$, con el mismo $Q$.

*Verificación.*
Con los valores hallados, $1/\sqrt{1 \cdot 0.000625} = 40\,\text{rad/s}$ y $Q = \omega_0 L/R = 40/10 = 4$, por otra fórmula.
Las frecuencias de media potencia, $\mp 5 + \sqrt{40^2 + 5^2}$, son 35.3113 y 45.3113 rad/s, separadas por los 10 rad/s pedidos.
El apéndice G imprime $R = 1\,\Omega$, $L = 0.1\,\text{H}$ y $C = 25\,\text{mF}$: con esa $R$ y esa $L$ corresponde $C = 6.25\,\text{mF}$, porque el diseño impreso resuena en 20 rad/s.
La netlist de la caja simula el diseño y da el mismo $Q$.
