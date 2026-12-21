*Planteo.*
Es el circuito del problema 3.6, resuelto ahora por lazos.
El lazo $i_1$ (izquierda) pasa por la fuente de 12 V (terminal $+$ arriba), el resistor de 4 Ω y el de 6 Ω; el lazo $i_2$ (derecha), por el resistor de 6 Ω, la fuente de 10 V (terminal $+$ a la izquierda, del lado de $v_o$) y el resistor de 2 Ω.
Los dos lazos giran en sentido horario: $i_1$ sube por la fuente de 12 V y baja por el resistor de 6 Ω, e $i_2$ sube por el de 6 Ω y baja por el de 2 Ω.
Las corrientes pedidas bajan por cada rama: $I_1 = -i_1$, $I_2 = i_1 - i_2$ e $I_3 = i_2$, y $v_o = 6 I_2$.

*Ecuaciones.*
LTK en cada lazo, con las caídas en el sentido del lazo:

$$
\begin{aligned}
\text{lazo 1:}\quad & -12 + 4 i_1 + 6 (i_1 - i_2) = 0 \\
\text{lazo 2:}\quad & 6 (i_2 - i_1) + 10 + 2 i_2 = 0
\end{aligned}
$$

es decir

$$
\begin{bmatrix} 10 & -6 \\ -6 & 8 \end{bmatrix}
\begin{bmatrix} i_1 \\ i_2 \end{bmatrix}
=
\begin{bmatrix} 12 \\ -10 \end{bmatrix}
$$

*Solución.*
El determinante es $10 \cdot 8 - 6^2 = 44$, y por Cramer

$$
i_1 = \frac{12 \cdot 8 - (-6)(-10)}{44} = \frac{36}{44} = \frac{9}{11}\,\text{A},
\qquad
i_2 = \frac{10 \cdot (-10) - (-6) \cdot 12}{44} = -\frac{28}{44} = -\frac{7}{11}\,\text{A}
$$

Las corrientes de rama y la tensión pedida son

$$
I_1 = -\frac{9}{11} = -0.8182\,\text{A},
\qquad
I_2 = \frac{16}{11} = 1.455\,\text{A},
\qquad
I_3 = -\frac{7}{11} = -0.6364\,\text{A},
\qquad
v_o = 6 \cdot \frac{16}{11} = \frac{96}{11} = 8.727\,\text{V}
$$

*Verificación.*
El problema 3.6 obtiene los mismos valores por análisis nodal, con un supernodo en la fuente de 10 V.
Con las corrientes de lazo, la LTK por el contorno exterior (fuente de 12 V, 4 Ω, fuente de 10 V y 2 Ω), que no se usó, da $-12 + 4 \cdot \frac{9}{11} + 10 + 2 \cdot \left(-\frac{7}{11}\right) = -2 + \frac{36 - 14}{11} = 0$.
