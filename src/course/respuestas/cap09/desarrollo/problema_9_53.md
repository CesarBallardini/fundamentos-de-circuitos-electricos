*Planteo.*
En la figura 9.60, la fuente de $60\angle -30^\circ\,\text{V}$ entrega $\mathbf{I}_o$ por el resistor de 2 Ω hasta un nodo $b$.
De $b$ salen la reactancia de $-j2\,\Omega$ hacia un nodo $c$ y, por arriba, el resistor de 4 Ω hacia un nodo $d$; la reactancia de $j6\,\Omega$ une $c$ con $d$, y de $c$ y de $d$ bajan los resistores de 8 Ω y de 10 Ω a la referencia.
Se pide $\mathbf{I}_o$.

*Ecuaciones.*
La fuente con su resistor de 2 Ω se pasa a su equivalente de Norton: $\mathbf{V}_s/2 = 30\angle -30^\circ\,\text{A}$ entrando en $b$, con 2 Ω de $b$ a la referencia.
El análisis nodal en $b$, $c$ y $d$ queda

$$
\begin{bmatrix}
\tfrac{1}{2} + \tfrac{1}{-j2} + \tfrac{1}{4} & -\tfrac{1}{-j2} & -\tfrac{1}{4} \\
-\tfrac{1}{-j2} & \tfrac{1}{-j2} + \tfrac{1}{j6} + \tfrac{1}{8} & -\tfrac{1}{j6} \\
-\tfrac{1}{4} & -\tfrac{1}{j6} & \tfrac{1}{4} + \tfrac{1}{j6} + \tfrac{1}{10}
\end{bmatrix}
\begin{bmatrix} \mathbf{V}_b \\ \mathbf{V}_c \\ \mathbf{V}_d \end{bmatrix}
=
\begin{bmatrix} 30\angle -30^\circ \\ 0 \\ 0 \end{bmatrix}
$$

es decir, con los números,

$$
\begin{bmatrix}
0.75 + j0.5 & -j0.5 & -0.25 \\
-j0.5 & 0.125 + j0.333333 & j0.166667 \\
-0.25 & j0.166667 & 0.35 - j0.166667
\end{bmatrix}
\begin{bmatrix} \mathbf{V}_b \\ \mathbf{V}_c \\ \mathbf{V}_d \end{bmatrix}
=
\begin{bmatrix} 25.9808 - j15 \\ 0 \\ 0 \end{bmatrix}
$$

y la corriente pedida es $\mathbf{I}_o = (\mathbf{V}_s - \mathbf{V}_b)/2$.

*Solución.*

$$
\mathbf{V}_b = 35.4687 - j23.4460\,\text{V},
\qquad
\mathbf{V}_c = 41.0067 - j9.08450\,\text{V},
\qquad
\mathbf{V}_d = 31.2060 - j21.4141\,\text{V}
$$

$$
\mathbf{I}_o = \frac{51.9615 - j30 - 35.4687 + j23.4460}{2} = 8.24643 - j3.27698 = 8.87368\angle -21.6719^\circ\,\text{A}
$$

La red vista desde la fuente equivale a $\mathbf{V}_s/\mathbf{I}_o = 6.69027 - j0.979351\,\Omega$.

*Verificación.*
LCK en $b$ con las corrientes de rama: por $-j2\,\Omega$ salen $(\mathbf{V}_b - \mathbf{V}_c)/(-j2) = 7.18077 - j2.76900\,\text{A}$ y por 4 Ω salen $(\mathbf{V}_b - \mathbf{V}_d)/4 = 1.06566 - j0.507974\,\text{A}$; su suma, $8.24643 - j3.27698\,\text{A}$, es $\mathbf{I}_o$.
LCK en $c$: lo que llega por $-j2\,\Omega$ se reparte entre el resistor de 8 Ω, $5.12583 - j1.13556\,\text{A}$, y la reactancia de $j6\,\Omega$, $2.05494 - j1.63344\,\text{A}$.
Balance de potencia media: la fuente entrega $\tfrac{1}{2}\operatorname{Re}(\mathbf{V}_s\,\mathbf{I}_o^*) = 263.403\,\text{W}$, la suma de lo que absorben los resistores de 2, 4, 8 y 10 Ω.
La netlist de la caja simula la red a 1 rad/s y da el mismo fasor $\mathbf{I}_o$.
