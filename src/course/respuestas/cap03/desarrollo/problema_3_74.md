*Planteo.*
Los cuatro lazos giran en sentido horario: $i_1$ arriba a la izquierda, $i_2$ arriba al centro, $i_3$ abajo a la izquierda e $i_4$ a la derecha.
$i_1$ tiene la fuente $V_1$ ($+$ arriba) a la izquierda, $R_1$ arriba, $R_4$ a la derecha (común con $i_2$) y $R_6$ abajo (común con $i_3$).
$i_2$ tiene $R_2$ arriba y, a la derecha, $R_5$ y la fuente $V_2$ ($+$ arriba), comunes con $i_4$; su borde inferior es un conductor que comparte con $i_3$.
$i_3$ tiene $R_6$ arriba, $R_8$ a la derecha (común con $i_4$) y, abajo, la fuente $V_3$ ($+$ a la izquierda) y $R_7$.
$i_4$ tiene $R_3$ arriba y la fuente $V_4$ ($+$ arriba) a la derecha.
Los valores son literales, así que las ecuaciones quedan en función de $R_1, \dots, R_8$ y $V_1, \dots, V_4$.

*Ecuaciones.*
Por inspección: en la diagonal, la suma de las resistencias del lazo; fuera, menos la resistencia común (cero entre $i_1$ e $i_4$ y entre $i_2$ e $i_3$); en el segundo miembro, cada fuente con signo $+$ si la corriente del lazo sale por su terminal $+$:

$$
\begin{aligned}
\text{lazo 1:}\quad & (R_1 + R_4 + R_6)\, i_1 - R_4\, i_2 - R_6\, i_3 = V_1 \\
\text{lazo 2:}\quad & -R_4\, i_1 + (R_2 + R_4 + R_5)\, i_2 - R_5\, i_4 = -V_2 \\
\text{lazo 3:}\quad & -R_6\, i_1 + (R_6 + R_7 + R_8)\, i_3 - R_8\, i_4 = V_3 \\
\text{lazo 4:}\quad & -R_5\, i_2 - R_8\, i_3 + (R_3 + R_5 + R_8)\, i_4 = V_2 - V_4
\end{aligned}
$$

*Signos de las fuentes.*
$i_1$ sube por $V_1$ y sale por su $+$; $i_2$ baja por $V_2$ y entra por su $+$; $i_3$ recorre el borde inferior hacia la izquierda y sale por el $+$ de $V_3$; $i_4$ sube por $V_2$ (sale por su $+$) y baja por $V_4$ (entra por su $+$).

*Verificación.*
LTK directa en el lazo 4, sin la regla de inspección: arriba $R_3 i_4$; al bajar por $V_4$, de $+$ a $-$, una caída $V_4$; al subir por $R_8$, $R_8 (i_4 - i_3)$; al subir por $V_2$, de $-$ a $+$, una subida $V_2$; y por $R_5$, $R_5 (i_4 - i_2)$.
La suma $R_3 i_4 + V_4 + R_8 (i_4 - i_3) - V_2 + R_5 (i_4 - i_2) = 0$ es la ecuación del lazo 4.
Comprobación numérica con valores de prueba $R_k = k\,\Omega$ y $V_k = k\,\text{V}$: las ecuaciones dan $i_1 = 371/5143 = 0.07214\,\text{A}$, $i_2 = -0.2182\,\text{A}$, $i_3 = 0.1110\,\text{A}$ e $i_4 = -0.1377\,\text{A}$, y un análisis nodal independiente del mismo circuito da esas mismas corrientes en $R_1$, $R_2$, $R_7$ y $R_3$, las ramas que recorre un solo lazo.
