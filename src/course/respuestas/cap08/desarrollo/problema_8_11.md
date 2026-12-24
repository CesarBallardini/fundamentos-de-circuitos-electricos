*Planteo.*
La respuesta natural de un circuito *RLC* cumple $\dfrac{d^2 v}{dt^2} + 2\dfrac{dv}{dt} + v = 0$, con $v(0) = 10\,\text{V}$ y $dv(0)/dt = 0$.
Se pide $v(t)$.

*Ecuaciones.*
La ecuación característica es

$$
s^2 + 2s + 1 = (s + 1)^2 = 0,
\qquad
\alpha = 1\,\text{s}^{-1},
\qquad
\omega_0 = 1\,\text{rad/s}
$$

Con $\alpha = \omega_0$ (raíz doble $s = -1$) la respuesta es críticamente amortiguada: $v = (A + Bt)e^{-t}$.

*Solución.*

$$
v(0) = A = 10,
\qquad
\frac{dv}{dt}(0) = B - A = 0
\quad\Rightarrow\quad
B = 10
$$

$$
v(t) = (10 + 10t)e^{-t}\,\text{V}
$$

*Verificación.*
Las derivadas son $dv/dt = -10t\,e^{-t}$ y $d^2v/dt^2 = (-10 + 10t)e^{-t}$; en la ecuación, $(-10 + 10t) + 2(-10t) + (10 + 10t) = 0$ para todo $t$, y $dv/dt(0) = 0$.
