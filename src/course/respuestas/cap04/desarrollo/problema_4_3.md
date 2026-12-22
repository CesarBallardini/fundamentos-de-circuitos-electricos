*Planteo.*
Todos los resistores valen 1 Ω.
El terminal $+$ de la fuente $v_s$ es el nodo superior izquierdo; de él salen un resistor por arriba hacia el nodo derecho y otro hacia el nodo central.
Del nodo central baja un resistor a la línea inferior y sale otro hacia el nodo derecho, del que baja el resistor de la salida: $v_o$ es su tensión, con el $+$ arriba, e $i_o$ la corriente que baja por él.
Se llama $v_b$ a la tensión del nodo central; la del nodo derecho es $v_o$.
Se resuelve con $v_s = 1\,\text{V}$; los incisos b) y c) salen de la linealidad y del escalado de las resistencias.

*Ecuaciones.*
LCK en el nodo central y en el derecho, con las corrientes que salen de cada nodo:

$$
\begin{aligned}
(v_b - v_s) + v_b + (v_b - v_o) &= 0 \\
(v_o - v_s) + (v_o - v_b) + v_o &= 0
\end{aligned}
$$

es decir $3v_b - v_o = v_s$ y $3v_o - v_b = v_s$.

*Solución.*
Restadas, las dos ecuaciones dan $4(v_b - v_o) = 0$, así que $v_b = v_o$ y $2v_o = v_s$.
a) Con $v_s = 1\,\text{V}$:

$$
v_o = 0.5\,\text{V},
\qquad
i_o = \frac{v_o}{1\,\Omega} = 0.5\,\text{A}
$$

b) Con $v_s = 10\,\text{V}$, por linealidad, $v_o = 5\,\text{V}$ e $i_o = 5\,\text{A}$.

c) Si todos los resistores pasan a 10 Ω, las ecuaciones de nodo quedan divididas por 10 y las tensiones no cambian: con $v_s = 10\,\text{V}$, $v_o = 5\,\text{V}$.
La corriente sí cambia: $i_o = 5/10 = 0.5\,\text{A}$.

*Verificación.*
El nodo central y el derecho están a la misma tensión, así que por el resistor que los une no circula corriente; sin él, cada uno es un divisor de dos resistores iguales y vale $v_s/2$, como se obtuvo.
Balance de potencia con $v_s = 1\,\text{V}$: la fuente entrega por sus dos resistores $0.5 + 0.5 = 1\,\text{A}$, es decir 1 W, y los cuatro resistores con corriente absorben $4 \cdot 1 \cdot 0.5^2 = 1\,\text{W}$.
