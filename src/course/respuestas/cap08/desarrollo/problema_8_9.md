*Planteo.*
La corriente de un circuito *RLC* cumple $\dfrac{d^2 i}{dt^2} + 10\dfrac{di}{dt} + 25i = 0$, con $i(0) = 10\,\text{A}$ y $di(0)/dt = 0$.
Se pide $i(t)$ para $t > 0$.

*Ecuaciones.*
La ecuación característica es

$$
s^2 + 10s + 25 = (s + 5)^2 = 0,
\qquad
\alpha = 5\,\text{s}^{-1},
\qquad
\omega_0 = \sqrt{25} = 5\,\text{rad/s}
$$

Con $\alpha = \omega_0$ (raíz doble $s = -5$) la respuesta es críticamente amortiguada: $i = (A + Bt)e^{-5t}$.

*Solución.*

$$
i(0) = A = 10,
\qquad
\frac{di}{dt}(0) = B - 5A = 0
\quad\Rightarrow\quad
B = 50
$$

$$
i(t) = (10 + 50t)e^{-5t}\,\text{A}, \quad t > 0
$$

*Verificación.*
Las derivadas son $di/dt = -250t\,e^{-5t}$ y $d^2i/dt^2 = (-250 + 1250t)e^{-5t}$; en la ecuación, $(-250 + 1250t) + 10(-250t) + 25(10 + 50t) = 0$ para todo $t$.
Además, $di/dt(0) = 0$, como pide el enunciado.
