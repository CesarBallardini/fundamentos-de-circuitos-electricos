*Planteo.*
En la figura 10.129, la fuente de $4\angle 0^\circ\,\text{A}$ (flecha hacia arriba) inyecta su corriente en el nodo $\mathbf{V}_1$, del que baja el resistor de 8 Ω.
De $\mathbf{V}_1$ a $\mathbf{V}_2$ van la reactancia de $-j4\,\Omega$ y el resistor de 2 Ω en serie; de $\mathbf{V}_2$ baja la reactancia de $j6\,\Omega$ y sale el resistor de 1 Ω hasta $\mathbf{V}_3$.
De $\mathbf{V}_3$ bajan la reactancia de $-j2\,\Omega$ y la fuente de $2\angle 0^\circ\,\text{A}$ (flecha hacia abajo); la reactancia de $j10\,\Omega$ une $\mathbf{V}_1$ con $\mathbf{V}_3$ por arriba.
Se piden $\mathbf{V}_1$, $\mathbf{V}_2$ y $\mathbf{V}_3$ con el simulador.

*Ecuaciones.*
En la netlist, con $\omega = 1\,\text{rad/s}$, cada reactancia $jX$ es un inductor de $X$ H y cada $-jX$ un capacitor de $1/X$ F.
Las LCK en los tres nodos, con $1/(2 - j4) = 0.1 + j0.2\,\text{S}$:

$$
\begin{bmatrix} 0.225 + j0.1 & -0.1 - j0.2 & j0.1 \\ -0.1 - j0.2 & 1.1 + j0.0333333 & -1 \\ j0.1 & -1 & 1 + j0.4 \end{bmatrix}
\begin{bmatrix} \mathbf{V}_1 \\ \mathbf{V}_2 \\ \mathbf{V}_3 \end{bmatrix}
=
\begin{bmatrix} 4 \\ 0 \\ -2 \end{bmatrix}
$$

*Solución.*

$$
\mathbf{V}_1 = 15.6478 - j2.87924 = 15.9105\angle -10.4259^\circ\,\text{V}
$$

$$
\mathbf{V}_2 = 3.87983 + j3.42296 = 5.17395\angle 41.4202^\circ\,\text{V}
$$

$$
\mathbf{V}_3 = 2.01309 + j1.05294 = 2.27183\angle 27.6118^\circ\,\text{V}
$$

*Verificación.*
Balance de potencia compleja: las fuentes entregan $\tfrac{1}{2}\mathbf{V}_1 \cdot 4 - \tfrac{1}{2}\mathbf{V}_3 \cdot 2 = 29.2826 - j6.81142\,\text{VA}$.
Los resistores disipan $29.2826\,\text{W}$ y las reactancias absorben $-6.81142\,\text{var}$, calculados con la corriente de cada rama.
El apéndice G imprime $15.91\angle 169.6^\circ$, $5.172\angle -138.6^\circ$ y $2.27\angle -152.4^\circ\,\text{V}$: las tres tensiones con el signo opuesto, como si las dos fuentes estuvieran invertidas.
La netlist de la caja da los mismos fasores.
