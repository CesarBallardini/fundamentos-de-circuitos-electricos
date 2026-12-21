*Planteo.*
La fuente de 30 V (terminal $+$ arriba) alimenta por el resistor de 2 kΩ el vértice superior de un puente: dos resistores de 6 kΩ bajan a los vértices laterales, dos de 4 kΩ bajan de ellos al vértice inferior, que vuelve a la fuente, y un resistor de 2 kΩ une los vértices laterales.
Los lazos giran en sentido horario: $i_1$ pasa por la fuente, el resistor de 2 kΩ en serie, el de 6 kΩ izquierdo y el de 4 kΩ izquierdo; $i_2$ recorre el triángulo superior (los dos de 6 kΩ y el de 2 kΩ central) e $i_3$ el inferior (el de 2 kΩ central y los dos de 4 kΩ).
La corriente pedida es la de la fuente: $i_o = i_1$.

*Ecuaciones.*
LTK en cada lazo, en kΩ y mA; en cada resistor compartido los dos lazos circulan en sentidos opuestos:

$$
\begin{aligned}
\text{lazo 1:}\quad & -30 + 2 i_1 + 6 (i_1 - i_2) + 4 (i_1 - i_3) = 0 \\
\text{lazo 2:}\quad & 6 (i_2 - i_1) + 6 i_2 + 2 (i_2 - i_3) = 0 \\
\text{lazo 3:}\quad & 4 (i_3 - i_1) + 2 (i_3 - i_2) + 4 i_3 = 0
\end{aligned}
$$

es decir

$$
\begin{bmatrix} 12 & -6 & -4 \\ -6 & 14 & -2 \\ -4 & -2 & 10 \end{bmatrix}
\begin{bmatrix} i_1 \\ i_2 \\ i_3 \end{bmatrix}
=
\begin{bmatrix} 30 \\ 0 \\ 0 \end{bmatrix}
$$

*Solución.*
Los cocientes de las ramas del puente son iguales, $6/4 = 6/4$, así que se prueba que el resistor central no conduce: $i_2 = i_3$.
El lazo 2 da entonces $-6 i_1 + 12 i_2 = 0$, es decir $i_2 = i_1/2$, y el lazo 1, $12 i_1 - 10 \cdot i_1/2 = 7 i_1 = 30$:

$$
i_o = i_1 = \frac{30}{7} = 4.286\,\text{mA},
\qquad
i_2 = i_3 = \frac{15}{7} = 2.143\,\text{mA}
$$

Los tres valores cumplen las tres ecuaciones; en particular el lazo 3, que no se usó: $-4 \cdot \frac{30}{7} - 2 \cdot \frac{15}{7} + 10 \cdot \frac{15}{7} = \frac{-120 - 30 + 150}{7} = 0$.

*Verificación.*
Sin corriente en el resistor central, el puente son dos ramas de $6 + 4 = 10\,\text{k}\Omega$ en paralelo, y la fuente ve

$$
R_\text{eq} = 2 + \frac{10 \cdot 10}{10 + 10} = 7\,\text{k}\Omega,
\qquad
i_o = \frac{30}{7} = 4.286\,\text{mA}
$$

Los dos vértices laterales quedan a la misma tensión: $4 \cdot 15/7 = 8.571\,\text{V}$ sobre el vértice inferior, de cada lado.
