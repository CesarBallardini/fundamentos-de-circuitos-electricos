*Planteo.*
Una corriente de rama cumple $\dfrac{d^2 i}{dt^2} + 4\dfrac{di}{dt} + 10i = 0$, con $i(0) = 1\,\text{A}$ y $di(0)/dt = 2\,\text{A/s}$.
Se piden la ecuación característica, el tipo de amortiguamiento e $i(t)$.

*Ecuaciones.*
Con $i = e^{st}$, la ecuación diferencial da la ecuación característica, de la forma $s^2 + 2\alpha s + \omega_0^2 = 0$:

$$
s^2 + 4s + 10 = 0,
\qquad
\alpha = 2\,\text{s}^{-1},
\qquad
\omega_0 = \sqrt{10} = 3.162278\,\text{rad/s}
$$

*Solución.*
a) Las raíces son

$$
s_{1,2} = -2 \pm \sqrt{4 - 10} = -2 \pm j\sqrt{6} = -2 \pm j2.449490
$$

b) Como $\alpha < \omega_0$ (raíces complejas), el circuito es subamortiguado, con $\omega_d = \sqrt{6} = 2.449490\,\text{rad/s}$.

c) La respuesta es $i = e^{-2t}(A\cos\omega_d t + B\sin\omega_d t)$, con

$$
i(0) = A = 1,
\qquad
\frac{di}{dt}(0) = -2A + \omega_d B = 2
\quad\Rightarrow\quad
B = \frac{4}{2.449490} = 1.632993
$$

$$
i(t) = e^{-2t}\left(\cos 2.449t + 1.633\sin 2.449t\right)\,\text{A}
$$

*Verificación.*
Sustitución numérica en $t = 0.5\,\text{s}$: $i = 0.689912$, $di/dt = -1.728403$ y $d^2i/dt^2 = 0.014496$, y $0.014496 + 4 \cdot (-1.728403) + 10 \cdot 0.689912 = 0.000000$.
