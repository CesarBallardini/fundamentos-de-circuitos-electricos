*Planteo.*
La tensión de una red *RLC* cumple $\dfrac{d^2 v}{dt^2} + 5\dfrac{dv}{dt} + 4v = 0$, con $v(0) = 0$ y $dv(0)/dt = 10\,\text{V/s}$.
Se pide $v(t)$.

*Ecuaciones.*
La ecuación característica es

$$
s^2 + 5s + 4 = (s + 1)(s + 4) = 0,
\qquad
\alpha = 2.5\,\text{s}^{-1},
\qquad
\omega_0 = \sqrt{4} = 2\,\text{rad/s}
$$

Con $\alpha > \omega_0$ la respuesta es sobreamortiguada, con raíces $-1$ y $-4\,\text{s}^{-1}$: $v = Ae^{-t} + Be^{-4t}$.

*Solución.*

$$
v(0) = A + B = 0,
\qquad
\frac{dv}{dt}(0) = -A - 4B = 10
\quad\Rightarrow\quad
B = -\frac{10}{3},
\quad
A = \frac{10}{3}
$$

$$
v(t) = 3.333\left(e^{-t} - e^{-4t}\right)\,\text{V}
$$

*Verificación.*
Cada exponencial cumple la ecuación: con $s = -1$, $1 - 5 + 4 = 0$, y con $s = -4$, $16 - 20 + 4 = 0$.
La tensión parte de cero, sube y vuelve a cero: su máximo, donde $dv/dt = 0$, está en $t = \ln 4/3 = 0.462098\,\text{s}$ y vale $1.574901\,\text{V}$, positivo como exige la pendiente inicial de 10 V/s.
