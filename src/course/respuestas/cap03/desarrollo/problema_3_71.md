*Planteo.*
Los tres lazos giran en sentido horario: $i_1$ a la izquierda, con la fuente de 10 V ($+$ arriba) y la rama central de 5 Ω (arriba) y 4 Ω (abajo); $i_2$ abajo a la derecha, con el resistor de 4 Ω, el de 1 Ω horizontal, el de 2 Ω y la fuente de 5 V ($+$ arriba); $i_3$ arriba a la derecha, con los resistores de 5 Ω, 3 Ω y 1 Ω.
El resistor de 5 Ω es común a $i_1$ e $i_3$, el de 4 Ω a $i_1$ e $i_2$ y el de 1 Ω a $i_2$ e $i_3$.
$i_1$ sube por la fuente de 10 V, de $-$ a $+$, e $i_2$ baja por la de 5 V, de $+$ a $-$.

*Ecuaciones.*
Por inspección: en la diagonal, la suma de las resistencias del lazo; fuera, menos la resistencia compartida; en el segundo miembro, las tensiones de fuente que impulsan cada lazo:

$$
\begin{aligned}
9 i_1 - 4 i_2 - 5 i_3 &= 10 \\
-4 i_1 + 7 i_2 - i_3 &= -5 \\
-5 i_1 - i_2 + 9 i_3 &= 0
\end{aligned}
$$

con $9 = 5 + 4$, $7 = 4 + 1 + 2$ y $9 = 5 + 3 + 1$.

*Solución.*
El determinante de la matriz es 199, y por Cramer

$$
i_1 = \frac{415}{199} = 2.085\,\text{A},
\qquad
i_2 = \frac{130}{199} = 0.6533\,\text{A},
\qquad
i_3 = \frac{245}{199} = 1.231\,\text{A}
$$

*Verificación.*
Sustitución en la segunda ecuación: $-4 \cdot 415 + 7 \cdot 130 - 245 = -1660 + 910 - 245 = -995 = -5 \cdot 199$.
Balance de potencia: la fuente de 10 V entrega $10 i_1 = 20.854\,\text{W}$ y la de 5 V, que recibe $i_2$ por su terminal $+$, absorbe $5 i_2 = 3.266\,\text{W}$; la diferencia es 17.588 W.
Los resistores absorben $5 (i_1 - i_3)^2 + 4 (i_1 - i_2)^2 + (i_2 - i_3)^2 + 2 i_2^2 + 3 i_3^2 = 17.588\,\text{W}$.
