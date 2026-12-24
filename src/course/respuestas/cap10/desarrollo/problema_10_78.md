*Planteo.*
En la figura 10.121, la fuente de $2\sin 400t\,\text{V}$ ($+$ arriba) llega por el resistor de 10 kΩ al nodo $A$, del que baja el capacitor de 0.25 µF; de $A$ salen el capacitor de 0.5 µF hasta el nodo $P$ y el resistor de 20 kΩ hasta la salida $v_o$.
De $P$, entrada no inversora, baja el resistor de 10 kΩ; la entrada inversora tiene 20 kΩ a la referencia y 40 kΩ hasta la salida, así que $\mathbf{V}_o = (1 + 40/20)\mathbf{V}_P = 3\mathbf{V}_P$.
Se pide $v_o(t)$.

*Ecuaciones.*
A 400 rad/s: $1/(j400 \cdot 0.25 \times 10^{-6}) = -j10\,\text{k}\Omega$ y $1/(j400 \cdot 0.5 \times 10^{-6}) = -j5\,\text{k}\Omega$; la fuente es $2\sin 400t \to 2\angle -90^\circ = -j2\,\text{V}$.
LCK en $A$ y en $P$:

$$
\frac{-j2 - \mathbf{V}_A}{10\,\text{k}} = \frac{\mathbf{V}_A}{-j10\,\text{k}} + \frac{\mathbf{V}_A - \mathbf{V}_P}{-j5\,\text{k}} + \frac{\mathbf{V}_A - 3\mathbf{V}_P}{20\,\text{k}},
\qquad
\frac{\mathbf{V}_A - \mathbf{V}_P}{-j5\,\text{k}} = \frac{\mathbf{V}_P}{10\,\text{k}}
$$

En milisiemens:

$$
\begin{bmatrix} 0.15 + j0.3 & -0.15 - j0.2 \\ -j0.2 & 0.1 + j0.2 \end{bmatrix}
\begin{bmatrix} \mathbf{V}_A \\ \mathbf{V}_P \end{bmatrix}
=
\begin{bmatrix} -j0.2 \\ 0 \end{bmatrix}
$$

*Solución.*
La segunda fila da $\mathbf{V}_A = (1 - j0.5)\mathbf{V}_P$; en la primera, $\mathbf{V}_P[(0.15 + j0.3)(1 - j0.5) - 0.15 - j0.2] = \mathbf{V}_P(0.15 + j0.025) = -j0.2$, así que $\mathbf{V}_P = -0.216216 - j1.2973\,\text{V}$ y $\mathbf{V}_A = -0.864865 - j1.18919\,\text{V}$.

$$
\mathbf{V}_o = 3\mathbf{V}_P = -0.648649 - j3.89189 = 3.94558\angle -99.4623^\circ\,\text{V}
$$

$$
v_o(t) = 3.946\cos(400t - 99.46^\circ)\,\text{V}
$$

*Verificación.*
LCK en $A$ con los valores hallados: llegan $(-j2 - \mathbf{V}_A)/10\,\text{k} = 0.0864865 - j0.0810811\,\text{mA}$, y salen $\mathbf{V}_A/(-j10\,\text{k}) = 0.118919 - j0.0864865\,\text{mA}$, $(\mathbf{V}_A - \mathbf{V}_P)/(-j5\,\text{k}) = -0.0216216 - j0.12973\,\text{mA}$ y $(\mathbf{V}_A - \mathbf{V}_o)/20\,\text{k} = -0.0108108 + j0.135135\,\text{mA}$, que suman lo mismo.
La netlist de la caja simula el circuito con el amplificador como fuente controlada.
