*Planteo.*
En la figura 7.132, la entrada inversora del amplificador operacional está unida a la salida $v_o$, así que funciona como seguidor de tensión.
Tres resistores $R$ salen de un nodo común $L$, a la izquierda: el superior va a la salida, el del medio a la entrada no inversora y el inferior a tierra.
El capacitor $C$, con $v$ ($+$ arriba), va de la entrada no inversora a tierra.
Se pide $v_o(t)$ para $t > 0$ con $v(0) = 5\,\text{V}$, $R = 10\,\text{k}\Omega$ y $C = 1\,\mu\text{F}$.

*Ecuaciones.*
Por el seguidor, $v_o = v$, y por la entrada no inversora no entra corriente.
LCK en el nodo $L$:

$$
\frac{v_L - v_o}{R} + \frac{v_L - v}{R} + \frac{v_L}{R} = 0
\quad\Rightarrow\quad
3v_L = 2v
\quad\Rightarrow\quad
v_L = \frac{2v}{3}
$$

La corriente que llega al capacitor por el resistor del medio es

$$
C\,\frac{dv}{dt} = \frac{v_L - v}{R} = -\frac{v}{3R}
$$

así que el capacitor ve una resistencia equivalente de $3R$, y $\tau = 3RC$.

*Solución.*

$$
\tau = 3 \cdot 10 \times 10^3 \cdot 1 \times 10^{-6} = 0.03\,\text{s}
$$

$$
v_o(t) = v(t) = 5e^{-t/0.03} = 5e^{-33.33t}\,\text{V}, \quad t > 0
$$

con $v_o(0^+) = 5\,\text{V}$ y $v_o(\infty) = 0$.

*Verificación.*
Sustitución numérica: $C\,dv/dt = 10^{-6} \cdot (-5/0.03)e^{-t/0.03} = -166.67\,\mu\text{A} \cdot e^{-t/0.03}$, y $(v_L - v)/R = -(5/3)e^{-t/0.03}/10^4 = -166.67\,\mu\text{A} \cdot e^{-t/0.03}$.
Resistencia vista por el capacitor con una fuente de prueba $v$: el seguidor copia $v$ en la salida, el nodo $L$ queda en $2v/3$ y la fuente de prueba entrega $v/(3R)$, es decir, $R_{Th} = 3R = 30\,\text{k}\Omega$.
