*Planteo.*
Se toma la línea inferior como referencia.
La fuente de 100 V ($+$ arriba) alimenta, a través del resistor de 50 Ω, el nodo $A$.
De $A$ salen el resistor de 10 Ω horizontal hacia el nodo $B$ (sobre él se mide $v_o$, $+$ en $A$) y el resistor de 10 Ω vertical, por el que baja $i_o$ hasta el nodo $M$.
De $B$ bajan el resistor de 40 Ω a tierra y la fuente dependiente $4i_o$, con el $+$ en $B$ y el $-$ en $M$.
De $M$ sale la fuente dependiente $0.2v_o$ hacia tierra y entra la fuente de 2 A desde tierra.
La fuente $4i_o$ une $B$ con $M$, así que forman un supernodo; las incógnitas son $v_A$, $v_B$ y $v_M$, con

$$
v_o = v_A - v_B,
\qquad
i_o = \frac{v_A - v_M}{10}
$$

*Ecuaciones.*
LCK en $A$ y en el supernodo $B$–$M$, con las corrientes que salen, y la ecuación de la fuente que une el supernodo:

$$
\begin{aligned}
A\text{:}\quad & \frac{v_A - 100}{50} + \frac{v_A - v_B}{10} + \frac{v_A - v_M}{10} = 0 \\
B\text{–}M\text{:}\quad & \frac{v_B - v_A}{10} + \frac{v_B}{40} + \frac{v_M - v_A}{10} + 0.2 (v_A - v_B) - 2 = 0 \\
\text{fuente:}\quad & v_B - v_M = 4 i_o = 0.4 (v_A - v_M)
\end{aligned}
$$

*Solución.*
Ordenadas, las dos LCK quedan $0.22 v_A - 0.1 v_B - 0.1 v_M = 2$ y $-0.075 v_B + 0.1 v_M = 2$ (los términos en $v_A$ del supernodo se anulan).
Con $v_B = 0.4 v_A + 0.6 v_M$ de la fuente:

$$
0.18 v_A - 0.16 v_M = 2,
\qquad
-0.03 v_A + 0.055 v_M = 2
$$

El determinante es $0.18 \cdot 0.055 - 0.16 \cdot 0.03 = 0.0051$, y

$$
v_A = \frac{2 \cdot 0.055 + 0.16 \cdot 2}{0.0051} = \frac{0.43}{0.0051} = 84.3137\,\text{V},
\qquad
v_M = \frac{0.18 \cdot 2 + 0.03 \cdot 2}{0.0051} = 82.3529\,\text{V}
$$

con $v_B = 0.4 \cdot 84.3137 + 0.6 \cdot 82.3529 = 83.1373\,\text{V}$.
Entonces

$$
v_o = 84.3137 - 83.1373 = 1.176\,\text{V},
\qquad
i_o = \frac{84.3137 - 82.3529}{10} = 0.1961\,\text{A}
$$

*Verificación.*
LCK en $M$: llegan $i_o = 0.1961\,\text{A}$ y los 2 A de la fuente; salen $0.2 v_o = 0.2353\,\text{A}$ por la fuente dependiente y, por la fuente $4i_o$ hacia $B$, la corriente que exige la LCK en $B$: $v_B/40 - v_o/10 = 2.0784 - 0.1176 = 1.9608\,\text{A}$.
Los $0.1961 + 2 = 2.1961\,\text{A}$ que llegan son los $0.2353 + 1.9608 = 2.1961\,\text{A}$ que salen.
Balance de potencia: entregan la fuente de 100 V, $100 \cdot 0.3137 = 31.37\,\text{W}$; la de 2 A, $2 \cdot 82.353 = 164.71\,\text{W}$; y la fuente $4i_o$, $1.9608 \cdot 0.7843 = 1.54\,\text{W}$: en total, 197.62 W.
La fuente $0.2v_o$ absorbe $0.2353 \cdot 82.353 = 19.38\,\text{W}$ y los resistores, $4.92 + 0.14 + 0.38 + 172.80 = 178.24\,\text{W}$ (50 Ω, 10 Ω horizontal, 10 Ω vertical y 40 Ω): en total, 197.62 W.
