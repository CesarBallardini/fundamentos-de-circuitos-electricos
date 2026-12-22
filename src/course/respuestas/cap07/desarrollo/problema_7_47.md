*Planteo.*
En la figura 7.114, el capacitor de 0.1 F une el nodo izquierdo $l$ con el derecho $r$, con $v = v_l - v_r$ ($+$ a la izquierda).
Del nodo $l$ baja el resistor de 2 Ω y a él llega la fuente $3u(t-1)\,\text{A}$ (flecha hacia arriba); del nodo $r$ bajan el resistor de 8 Ω y la fuente $3u(t)\,\text{A}$, cuya flecha apunta hacia abajo, así que saca 3 A de $r$.
La línea inferior es la referencia; se pide $v(t)$ para $t > 0$ con $v(0) = 0$.

*Ecuaciones.*
Con las fuentes de corriente abiertas, el capacitor ve los dos resistores en serie, $R_{Th} = 2 + 8 = 10\,\Omega$, y

$$
\tau = R_{Th}C = 10 \cdot 0.1 = 1\,\text{s}
$$

En cd el capacitor es un circuito abierto: cada fuente circula sólo por el resistor de su nodo.
Para $0 < t < 1$ actúa sólo la fuente derecha: $v_l = 0$ y $v_r = -3 \cdot 8 = -24\,\text{V}$, así que el valor final de ese tramo es $v(\infty) = 24\,\text{V}$.
Para $t > 1$ se suma la izquierda: $v_l = 3 \cdot 2 = 6\,\text{V}$, $v_r = -24\,\text{V}$ y $v(\infty) = 30\,\text{V}$.

*Solución.*
Primer tramo, desde $v(0) = 0$:

$$
v(t) = 24 - 24e^{-t}\,\text{V}, \quad 0 < t < 1
$$

En $t = 1\,\text{s}$, $v(1) = 24(1 - e^{-1}) = 15.170893\,\text{V}$, que es el valor inicial del segundo tramo:

$$
v(t) = 30 + (15.170893 - 30)e^{-(t-1)} = 30 - 14.83e^{-(t-1)}\,\text{V}, \quad t > 1
$$

*Verificación.*
LCK en cada nodo con la corriente $i_C = C\,dv/dt$ del capacitor, de $l$ hacia $r$, en el primer tramo: en $l$, $v_l = -2i_C$; en $r$, $i_C = v_r/8 + 3$, es decir, $v_r = 8i_C - 24$.
Restando, $v = -10i_C + 24$, y con $i_C = 0.1\,dv/dt$ resulta $dv/dt = 24 - v$, que $v = 24 - 24e^{-t}$ cumple: las dos partes valen $24e^{-t}$.
En $t = 0^+$, $i_C = 2.4\,\text{A}$ da $v_l = -4.8\,\text{V}$ y $v_r = -4.8\,\text{V}$, de modo que $v(0^+) = 0$, como exige la continuidad de la tensión del capacitor.
