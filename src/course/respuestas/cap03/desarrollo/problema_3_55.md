*Planteo.*
El circuito es un rectángulo con esquinas $TL$, $TR$ (arriba) y $BL$, $BR$ (abajo); $BR$ es la referencia.
En los lados están la fuente de 10 V arriba ($+$ en $TL$), la fuente de 4 A a la izquierda, que lleva corriente de $BL$ a $TL$, el resistor de 2 Ω a la derecha y la fuente de 8 V abajo ($+$ en $BL$).
Las dos diagonales se cruzan sin salto, así que el cruce se toma como un nodo $X$, al que llegan cuatro ramas: el resistor de 6 Ω desde $TL$, el de 12 Ω desde $BL$, el de 4 Ω desde $BR$ y la fuente de 1 A, que lleva corriente de $TR$ a $X$.
Las corrientes pedidas salen de $X$: $I_1$ hacia $TL$, $I_2$ hacia $BL$ e $I_3$ hacia $BR$.
Con tres fuentes de corriente, el análisis nodal es más corto que el de lazos: la fuente de 8 V fija $v_{BL} = 8\,\text{V}$, la de 10 V une $TL$ y $TR$ en un supernodo con $v_{TL} = v_{TR} + 10$, y quedan dos incógnitas, $v_{TR}$ y $v_X$.

*Ecuaciones.*
LCK en el supernodo $TL$–$TR$ (entran los 4 A; salen la corriente del resistor de 6 Ω, la del de 2 Ω y la fuente de 1 A) y en $X$ (entra la fuente de 1 A):

$$
\begin{aligned}
\text{supernodo:}\quad & \frac{v_{TL} - v_X}{6} + \frac{v_{TR}}{2} + 1 = 4 \\
\text{nodo } X\text{:}\quad & \frac{v_X - v_{TL}}{6} + \frac{v_X - 8}{12} + \frac{v_X}{4} = 1
\end{aligned}
$$

*Solución.*
Con $v_{TL} = v_{TR} + 10$, el supernodo, multiplicado por 6, queda $4 v_{TR} - v_X = 8$, y el nodo $X$, multiplicado por 12, $6 v_X - 2 v_{TR} - 28 = 12$, es decir $3 v_X - v_{TR} = 20$.
Con $v_X = 4 v_{TR} - 8$: $12 v_{TR} - 24 - v_{TR} = 20$, de donde $v_{TR} = 4\,\text{V}$, $v_X = 8\,\text{V}$ y $v_{TL} = 14\,\text{V}$.

$$
I_1 = \frac{v_X - v_{TL}}{6} = \frac{8 - 14}{6} = -1\,\text{A},
\qquad
I_2 = \frac{v_X - v_{BL}}{12} = \frac{8 - 8}{12} = 0,
\qquad
I_3 = \frac{v_X}{4} = 2\,\text{A}
$$

*Verificación.*
Las corrientes de las fuentes de tensión salen de la LCK en cada esquina: en $TL$ entran 4 A por la fuente de corriente y $-1\,\text{A}$ por el resistor de 6 Ω, así que por la fuente de 10 V pasan 3 A de $TL$ a $TR$; en $TR$ esos 3 A salen por el resistor de 2 Ω ($4/2 = 2\,\text{A}$) y por la fuente de 1 A; en $BL$ salen los 4 A de la fuente de corriente y no llega nada por el de 12 Ω, así que la fuente de 8 V entrega 4 A.
Balance de potencia: la fuente de 4 A, que lleva su corriente de 8 V a 14 V, entrega $4 \cdot 6 = 24\,\text{W}$; la de 1 A, de 4 V a 8 V, entrega $4\,\text{W}$; la de 8 V entrega $8 \cdot 4 = 32\,\text{W}$; la de 10 V, recorrida de $+$ a $-$ por 3 A, absorbe $30\,\text{W}$.
Entregan en neto $24 + 4 + 32 - 30 = 30\,\text{W}$, y los resistores absorben $6 \cdot 1^2 + 12 \cdot 0^2 + 4 \cdot 2^2 + 2 \cdot 2^2 = 6 + 0 + 16 + 8 = 30\,\text{W}$.
