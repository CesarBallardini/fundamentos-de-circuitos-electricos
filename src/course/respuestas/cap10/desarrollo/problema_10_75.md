*Planteo.*
En la figura 10.118, la fuente $v_s$ ($+$ arriba) llega por el capacitor $C_1$ al nodo $M$; de $M$ salen el capacitor $C_2$ hasta el nodo $P$, entrada no inversora, y el resistor $R_1$ hasta la salida.
De $P$ baja el resistor $R_2$; la entrada inversora tiene $R_3$ a la referencia y $R_4$ hasta la salida, así que el amplificador es un no inversor de ganancia $K = 1 + R_4/R_3 = 1 + 40/20 = 3$.
Se piden la ganancia de lazo cerrado y el desfase de la salida con $C_1 = C_2 = 1\,\text{nF}$, $R_1 = R_2 = 100\,\text{k}\Omega$ y $\omega = 2000\,\text{rad/s}$.

*Ecuaciones.*
Las reactancias valen $1/(j2000 \cdot 10^{-9}) = -j500\,\text{k}\Omega$, y $\mathbf{V}_o = 3\mathbf{V}_P$.
Con $\mathbf{V}_s = 1\,\text{V}$, la LCK en $M$ y en $P$ (en microsiemens):

$$
j2(1 - \mathbf{V}_M) = j2(\mathbf{V}_M - \mathbf{V}_P) + 10(\mathbf{V}_M - 3\mathbf{V}_P),
\qquad
j2(\mathbf{V}_M - \mathbf{V}_P) = 10\,\mathbf{V}_P
$$

$$
\begin{bmatrix} 10 + j4 & -30 - j2 \\ -j2 & 10 + j2 \end{bmatrix}
\begin{bmatrix} \mathbf{V}_M \\ \mathbf{V}_P \end{bmatrix}
=
\begin{bmatrix} j2 \\ 0 \end{bmatrix}
$$

*Solución.*
La segunda fila da $\mathbf{V}_M = (1 - j5)\mathbf{V}_P$; en la primera, $[(10 + j4)(1 - j5) - 30 - j2]\mathbf{V}_P = -j48\,\mathbf{V}_P = j2$, de donde $\mathbf{V}_P = -0.0416667\,\text{V}$ y $\mathbf{V}_M = -0.0416667 + j0.208333\,\text{V}$.

$$
\frac{\mathbf{V}_o}{\mathbf{V}_s} = 3\mathbf{V}_P = -0.125 = 0.125\angle 180^\circ
$$

La ganancia es 0.125 y la salida está en oposición de fase con la entrada (desfase de $180^\circ$).

*Verificación.*
Con $R_1 = R_2 = R$ y $C_1 = C_2 = C$, el filtro pasaaltos de Sallen-Key tiene la función de transferencia

$$
\frac{\mathbf{V}_o}{\mathbf{V}_s} = \frac{Ks^2}{s^2 + (3 - K)\omega_0 s + \omega_0^2}, \qquad \omega_0 = \frac{1}{RC} = 10^4\,\text{rad/s}
$$

Con $K = 3$ el término central se anula y en $s = j2000$ queda $3(-4 \times 10^6)/(-4 \times 10^6 + 10^8) = -0.125$, el mismo valor; ese $K = 3$ deja al filtro en el límite de la oscilación.
La netlist de la caja simula el circuito con el amplificador como fuente controlada.
