*Planteo.*
En la figura 10.77, el lazo 1 (izquierda) recorre el resistor de 3 Ω, la reactancia de $j4\,\Omega$, la rama central de 2 Ω y $j1\,\Omega$ y, por abajo, la fuente de $30\angle 20^\circ\,\text{V}$, con el $+$ a la izquierda.
El lazo 2 (derecha) recorre la rama central, el resistor de 3 Ω de arriba, la reactancia de $j2\,\Omega$ y, por abajo, la de $-j6\,\Omega$.
Se piden $\mathbf{I}_1$ e $\mathbf{I}_2$, ambas en sentido horario.

*Ecuaciones.*
En sentido horario, el lazo 1 recorre la fuente de derecha a izquierda, de $-$ a $+$: es una subida de $30\angle 20^\circ\,\text{V}$.
La rama central, $2 + j1\,\Omega$, es la compartida:

$$
(3 + j4 + 2 + j1)\,\mathbf{I}_1 - (2 + j1)\,\mathbf{I}_2 = 30\angle 20^\circ,
\qquad
-(2 + j1)\,\mathbf{I}_1 + (2 + j1 + 3 + j2 - j6)\,\mathbf{I}_2 = 0
$$

$$
\begin{bmatrix} 5 + j5 & -2 - j1 \\ -2 - j1 & 5 - j3 \end{bmatrix}
\begin{bmatrix} \mathbf{I}_1 \\ \mathbf{I}_2 \end{bmatrix}
=
\begin{bmatrix} 28.1908 + j10.2606 \\ 0 \end{bmatrix}
$$

*Solución.*
El determinante vale $(5 + j5)(5 - j3) - (2 + j1)^2 = 40 + j10 - 3 - j4 = 37 + j6$, y

$$
\mathbf{I}_1 = \frac{(5 - j3)\,30\angle 20^\circ}{37 + j6} = 4.3805 - j1.60952 = 4.66684\angle -20.1748^\circ\,\text{A}
$$

$$
\mathbf{I}_2 = \frac{(2 + j1)\,30\angle 20^\circ}{37 + j6} = 1.4226 + j1.08585 = 1.78965\angle 37.354^\circ\,\text{A}
$$

*Verificación.*
Balance de potencia compleja: la fuente, recorrida por $\mathbf{I}_1$ de $-$ a $+$, entrega $\tfrac{1}{2}\,30\angle 20^\circ\,\mathbf{I}_1^* = 53.4875 + j45.1601\,\text{VA}$.
Los resistores disipan $\tfrac{1}{2}(3|\mathbf{I}_1|^2 + 2|\mathbf{I}_1 - \mathbf{I}_2|^2 + 3|\mathbf{I}_2|^2) = 53.4875\,\text{W}$, y las reactancias absorben $\tfrac{1}{2}(4|\mathbf{I}_1|^2 + |\mathbf{I}_1 - \mathbf{I}_2|^2 + (2 - 6)|\mathbf{I}_2|^2) = 45.1601\,\text{var}$.
La netlist de la caja simula el circuito y da las mismas corrientes.
