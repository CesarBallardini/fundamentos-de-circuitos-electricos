*Planteo.*
En la figura 6.86, el extremo superior del reactor de 0.5 H (con $i$ hacia abajo y $v$, $+$ arriba) va al interruptor.
En la posición $A$ el reactor queda en paralelo con el resistor de 5 Ω y la fuente de 6 A, cuya flecha apunta hacia abajo; en la posición $B$, queda en la malla de la fuente de 12 V ($+$ arriba) y el resistor de 4 Ω.
El interruptor pasa de $A$ a $B$ en $t = 0$ sin interrumpir la corriente del reactor.
Se piden a) $i$ para $t < 0$, b) $v(0^+)$ y c) $v$ mucho después de la conmutación.

*Ecuaciones.*
En cd el reactor es un cortocircuito; su corriente es continua en la conmutación, $i(0^+) = i(0^-)$; en la posición $B$, la LTK de la malla da

$$
12 = 4i + v
$$

*Solución.*
a) Con el reactor en corto, el resistor de 5 Ω queda sin tensión y la fuente toma sus 6 A del nodo superior, que sólo pueden llegar subiendo por el reactor:

$$
i = -6\,\text{A}
$$

b)

$$
v(0^+) = 12 - 4 \cdot (-6) = 36\,\text{V}
$$

c) Mucho después, el reactor vuelve a ser un cortocircuito en cd: $v(\infty) = 0\,\text{V}$ (con $i(\infty) = 12/4 = 3\,\text{A}$).

*Verificación.*
En la posición $B$, la corriente del circuito RL va de $-6$ a 3 A con $\tau = L/R = 0.5/4 = 0.125\,\text{s}$: $i(t) = 3 - 9e^{-8t}\,\text{A}$, y $v = L\,di/dt = 0.5 \cdot 72e^{-8t} = 36e^{-8t}\,\text{V}$, que vale 36 V en $0^+$ y tiende a 0.
La netlist de la caja comprueba a) con la red de la posición $A$ y simula la posición $B$ a partir de $i = -6\,\text{A}$.
