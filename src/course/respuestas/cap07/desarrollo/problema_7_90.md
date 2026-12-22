*Planteo.*
En la figura 7.149, la tensión $v_i$ llega por la resistencia $R_p$ de la punta al osciloscopio, modelado como $R_s$ en paralelo con $C_s$; la salida $v_o$ es la tensión de ese paralelo.
Con $R_p = 6\,\text{M}\Omega$, se pide $R_s$ y $C_s$ para que la punta atenúe la entrada por un factor 10 y la constante de tiempo sea de 15 µs.

*Ecuaciones.*
En cd el capacitor es un circuito abierto, y la atenuación es la del divisor resistivo:

$$
\frac{v_o}{v_i} = \frac{R_s}{R_p + R_s} = \frac{1}{10}
\quad\Rightarrow\quad
R_s = \frac{R_p}{9}
$$

Con la entrada en cortocircuito, el capacitor ve $R_p$ en paralelo con $R_s$:

$$
\tau = (R_p \parallel R_s)\,C_s
\quad\Rightarrow\quad
C_s = \frac{\tau}{R_p \parallel R_s}
$$

*Solución.*

$$
R_s = \frac{6\,\text{M}\Omega}{9} = 666.667\,\text{k}\Omega,
\qquad
R_p \parallel R_s = \frac{6 \cdot 0.666667}{6.666667}\,\text{M}\Omega = 600\,\text{k}\Omega
$$

$$
C_s = \frac{15 \times 10^{-6}}{600 \times 10^3} = 25\,\text{pF}
$$

*Verificación.*
Con los valores hallados, el divisor da $666.667/(6000 + 666.667) = 0.1$ y la constante de tiempo, $600 \times 10^3 \cdot 25 \times 10^{-12} = 15\,\mu\text{s}$.
