*Planteo.*
Se pide $v$ para $t > 0$ en dos ecuaciones de primer orden con excitación de escalón: a) $dv/dt + v = u(t)$ con $v(0) = 0$; b) $2\,dv/dt - v = 3u(t)$ con $v(0) = -6$.

*Ecuaciones.*
Para $t > 0$ el escalón vale 1, y la solución es una particular constante más la homogénea:

$$
v(t) = v_p + A\,e^{st}
$$

En a), $v_p = 1$ y $s = -1$; en b), $-v_p = 3$ da $v_p = -3$, y $2s - 1 = 0$ da $s = 1/2$.
La constante $A$ sale de $v(0)$.

*Solución.*
a) $0 = 1 + A$, $A = -1$:

$$
v(t) = 1 - e^{-t}, \quad t > 0
$$

b) $-6 = -3 + A$, $A = -3$:

$$
v(t) = -3 - 3e^{t/2}, \quad t > 0
$$

La solución de b) crece sin límite en valor absoluto, porque el coeficiente de $v$ tiene el signo opuesto al de una ecuación estable.

*Verificación.*
a) $dv/dt + v = e^{-t} + 1 - e^{-t} = 1$ y $v(0) = 0$.
b) $2\,dv/dt - v = 2\left(-\tfrac{3}{2}e^{t/2}\right) + 3 + 3e^{t/2} = 3$ y $v(0) = -3 - 3 = -6$.
