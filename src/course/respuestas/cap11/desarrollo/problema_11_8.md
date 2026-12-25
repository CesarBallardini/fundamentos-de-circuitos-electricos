*Planteo.*
En la figura 11.40, la fuente de $6\angle 0^\circ\,\text{A}$, con la flecha hacia arriba, inyecta su corriente en el nodo superior izquierdo $a$, del que baja la reactancia de $j10\,\Omega$.
De $a$, la reactancia de $-j20\,\Omega$, con $\mathbf{I}_o$ hacia la derecha, lleva al nodo $b$, del que bajan la fuente de corriente controlada $0.5\mathbf{I}_o$ (flecha hacia arriba, inyecta en $b$) y el resistor de 40 Ω.
Se pide la potencia promedio del resistor de 40 Ω; los fasores son de pico.

*Ecuaciones.*
Con $\mathbf{I}_o = (\mathbf{V}_a - \mathbf{V}_b)/(-j20) = j0.05(\mathbf{V}_a - \mathbf{V}_b)$, las LCK en $a$ y en $b$ son

$$
6 = \frac{\mathbf{V}_a}{j10} + \mathbf{I}_o,
\qquad
\mathbf{I}_o + 0.5\mathbf{I}_o = \frac{\mathbf{V}_b}{40}
$$

$$
\begin{bmatrix} -j0.05 & -j0.05 \\ j0.075 & -0.025 - j0.075 \end{bmatrix}
\begin{bmatrix} \mathbf{V}_a \\ \mathbf{V}_b \end{bmatrix}
=
\begin{bmatrix} 6 \\ 0 \end{bmatrix}
$$

*Solución.*

$$
\mathbf{V}_a = 9.72973 + j61.6216\,\text{V},
\qquad
\mathbf{V}_b = -9.72973 + j58.3784 = 59.1836\angle 99.4623^\circ\,\text{V}
$$

$$
P_{40\,\Omega} = \tfrac{1}{2}\,\frac{|\mathbf{V}_b|^2}{40} = \tfrac{1}{2} \cdot \frac{59.1836^2}{40} = 43.7838\,\text{W}
$$

*Verificación.*
Balance de potencia compleja, con $\mathbf{I}_o = 0.986394\angle 99.4623^\circ\,\text{A}$.
La fuente independiente entrega $\tfrac{1}{2}\mathbf{V}_a \cdot 6 = 29.1892 + j184.865\,\text{VA}$ y la controlada, $\tfrac{1}{2}\mathbf{V}_b(0.5\mathbf{I}_o)^* = 14.5946\,\text{W}$ (sin parte reactiva, porque $\mathbf{I}_o$ está en fase con $\mathbf{V}_b$).
La suma, $43.7838 + j184.865\,\text{VA}$, es lo que absorben el resistor, $43.7838\,\text{W}$, y las reactancias, $\tfrac{1}{2}|\mathbf{V}_a|^2/10 - \tfrac{1}{2}|\mathbf{I}_o|^2 \cdot 20 = 194.595 - 9.72973\,\text{VAR}$.
La netlist de la caja simula el circuito a $\omega = 1\,\text{rad/s}$ y da la misma potencia.
