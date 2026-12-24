*Planteo.*
Se resuelven cuatro ecuaciones de segundo orden con excitación constante y condiciones iniciales dadas.
En cada una, la respuesta es la forzada (la constante dividida por el coeficiente de la incógnita) más la natural, cuya forma depende de las raíces de la ecuación característica.

*Ecuaciones.*
a) $\dfrac{d^2v}{dt^2} + 4v = 12$, con $v(0) = 0$ y $dv(0)/dt = 2$: forzada $12/4 = 3$; $s^2 + 4 = 0$, raíces $\pm j2$ ($\alpha = 0$): no amortiguada.

b) $\dfrac{d^2i}{dt^2} + 5\dfrac{di}{dt} + 4i = 8$, con $i(0) = -1$ y $di(0)/dt = 0$: forzada $8/4 = 2$; $s^2 + 5s + 4 = 0$, raíces $-1$ y $-4$: sobreamortiguada.

c) $\dfrac{d^2v}{dt^2} + 2\dfrac{dv}{dt} + v = 3$, con $v(0) = 5$ y $dv(0)/dt = 1$: forzada $3$; $(s + 1)^2 = 0$, raíz doble $-1$: críticamente amortiguada.

d) $\dfrac{d^2i}{dt^2} + 2\dfrac{di}{dt} + 5i = 10$, con $i(0) = 4$ y $di(0)/dt = -2$: forzada $10/5 = 2$; $s^2 + 2s + 5 = 0$, raíces $-1 \pm j2$: subamortiguada.

*Solución.*
a) $v = 3 + A\cos 2t + B\sin 2t$: $3 + A = 0$ y $2B = 2$, así que $A = -3$ y $B = 1$:

$$
v(t) = 3 - 3\cos 2t + \sin 2t\,\text{V}
$$

b) $i = 2 + Ae^{-t} + Be^{-4t}$: $A + B = -3$ y $-A - 4B = 0$, así que $B = 1$ y $A = -4$:

$$
i(t) = 2 - 4e^{-t} + e^{-4t}\,\text{A}
$$

c) $v = 3 + (A + Bt)e^{-t}$: $A = 2$ y $B - A = 1$, así que $B = 3$:

$$
v(t) = 3 + (2 + 3t)e^{-t}\,\text{V}
$$

d) $i = 2 + e^{-t}(A\cos 2t + B\sin 2t)$: $A = 2$ y $-A + 2B = -2$, así que $B = 0$:

$$
i(t) = 2 + 2e^{-t}\cos 2t\,\text{A}
$$

*Verificación.*
a) $d^2v/dt^2 = 12\cos 2t - 4\sin 2t$ y $4v = 12 - 12\cos 2t + 4\sin 2t$: la suma es 12.
b) Cada exponencial anula $s^2 + 5s + 4$ ($1 - 5 + 4 = 0$ y $16 - 20 + 4 = 0$), y $4 \cdot 2 = 8$; además $di/dt(0) = 4 - 4 = 0$.
c) $v(0) = 3 + 2 = 5$ y $dv/dt(0) = 3 - 2 = 1$; la raíz doble anula $(s + 1)^2$, y la constante aporta $1 \cdot 3 = 3$.
d) $i(0) = 2 + 2 = 4$ y $di/dt(0) = -2 + 0 = -2$; las raíces $-1 \pm j2$ cumplen $(-1)^2 - 2^2 + 2(-1) + 5 = 0$ en su parte real y $2(-1)(2) + 2 \cdot 2 = 0$ en la imaginaria.
