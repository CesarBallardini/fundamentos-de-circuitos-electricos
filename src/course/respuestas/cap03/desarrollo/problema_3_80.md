*Planteo.*
Los nodos son $v_1$ a $v_4$ (nodos 1 a 4 de la lista de ngspice), con la línea inferior como referencia.
La fuente de 8 A lleva corriente de $v_4$ a $v_1$; el resistor de 10 Ω une $v_1$ con $v_2$ y el de 12 Ω, $v_2$ con $v_3$.
De $v_2$ baja el resistor de 4 Ω a tierra; de $v_4$ salen a tierra el de 2 Ω, por el que $I_o$ circula de tierra hacia $v_4$, y el de 1 Ω.
La fuente de 20 V fija $v_3$ ($+$ arriba), y por arriba la fuente dependiente $6I_o$ tiene el $+$ en $v_2$ y el $-$ en $v_3$.
Como $I_o = -v_4/2$, la fuente vale $6I_o = -3v_4$: en ngspice es una fuente de tensión controlada por tensión, `Eio 2 3 4 0 -3`.

*Ecuaciones.*
El análisis `.op` resuelve las LCK y las ecuaciones de las fuentes de tensión:

$$
\begin{aligned}
v_4\text{:}\quad & \frac{v_4}{2} + \frac{v_4}{1} + 8 = 0 \\
v_1\text{:}\quad & \frac{v_1 - v_2}{10} = 8 \\
\text{fuentes:}\quad & v_3 = 20, \qquad v_2 - v_3 = 6 I_o = -3 v_4
\end{aligned}
$$

*Solución.*
La LCK en $v_4$ da $1.5\,v_4 = -8$, así que $v_4 = -16/3\,\text{V}$ e $I_o = 8/3\,\text{A}$; las demás tensiones se obtienen en cadena:

$$
v_1 = 116\,\text{V},
\qquad
v_2 = 20 + 16 = 36\,\text{V},
\qquad
v_3 = 20\,\text{V},
\qquad
v_4 = -5.333\,\text{V}
$$

con $v_1 = v_2 + 80$.
ngspice informa los mismos valores.

*Verificación.*
LCK en $v_2$: llegan 8 A por el resistor de 10 Ω; salen $36/4 = 9\,\text{A}$ por el de 4 Ω y $16/12 = 1.3333\,\text{A}$ por el de 12 Ω, así que por la fuente dependiente circulan $2.3333\,\text{A}$ de $v_3$ a $v_2$.
En $v_3$ llegan 1.3333 A y salen 2.3333 A hacia la fuente dependiente: la fuente de 20 V entrega 1 A por su terminal $+$.
Balance de potencia: la fuente de 8 A entrega $8 \cdot (116 + 5.333) = 970.67\,\text{W}$, la dependiente $2.3333 \cdot 16 = 37.33\,\text{W}$ y la de 20 V, $20\,\text{W}$: en total, 1028 W.
Los resistores absorben $640 + 21.33 + 324 + 14.22 + 28.44 = 1028\,\text{W}$ (10, 12, 4, 2 y 1 Ω).
