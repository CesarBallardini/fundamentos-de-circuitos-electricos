*Planteo.*
La tensión de una rama de un circuito *RLC* cumple $\dfrac{d^2 v}{dt^2} + 4\dfrac{dv}{dt} + 8v = 24$, con $v(0) = 0$ y $dv(0)/dt = 0$.
Se pide $v(t)$.

*Ecuaciones.*
La respuesta forzada es la constante que cumple $8v = 24$: $v(\infty) = 3\,\text{V}$.
La natural se obtiene de

$$
s^2 + 4s + 8 = 0,
\qquad
\alpha = 2\,\text{s}^{-1},
\qquad
\omega_0 = \sqrt{8} = 2.828427\,\text{rad/s}
$$

con raíces $-2 \pm j2$: subamortiguada, $\omega_d = 2\,\text{rad/s}$.

*Solución.*
Con $v = 3 + e^{-2t}(A\cos 2t + B\sin 2t)$:

$$
v(0) = 3 + A = 0
\quad\Rightarrow\quad
A = -3,
\qquad
\frac{dv}{dt}(0) = -2A + 2B = 0
\quad\Rightarrow\quad
B = -3
$$

$$
v(t) = 3 - e^{-2t}\left(3\cos 2t + 3\sin 2t\right)\,\text{V}
$$

*Verificación.*
Sustitución numérica en $t = 0.5\,\text{s}$: $v = 1.475022$, $dv/dt = 3.714719$ y $d^2v/dt^2 = -2.659050$, y $-2.659050 + 4 \cdot 3.714719 + 8 \cdot 1.475022 = 24.000000$.
Por ser subamortiguada, la respuesta que parte del reposo sobrepasa el valor final: el máximo, en $t = \pi/\omega_d = 1.570796\,\text{s}$, es $3 + 3e^{-\pi} = 3.129642\,\text{V}$.
