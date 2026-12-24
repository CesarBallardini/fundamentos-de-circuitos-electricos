*Planteo.*
Un circuito *RLC* en serie cumple $L\dfrac{d^2 i}{dt^2} + R\dfrac{di}{dt} + \dfrac{i}{C} = 2$, con $L = 0.5\,\text{H}$, $R = 4\,\Omega$ y $C = 0.2\,\text{F}$, e $i(0) = 1\,\text{A}$, $di(0)/dt = 0$.
Se pide la respuesta $i(t)$.

*Ecuaciones.*
Dividida por $L$, la ecuación es

$$
\frac{d^2 i}{dt^2} + 8\frac{di}{dt} + 10i = 4
$$

La forzada es la constante $i(\infty) = 4/10 = 0.4\,\text{A}$ (es decir, $2C$).
La natural se obtiene de

$$
s^2 + 8s + 10 = 0,
\qquad
\alpha = \frac{R}{2L} = 4\,\text{s}^{-1},
\qquad
\omega_0 = \frac{1}{\sqrt{LC}} = \sqrt{10} = 3.162278\,\text{rad/s}
$$

Con $\alpha > \omega_0$ es sobreamortiguada, con raíces $-4 \pm \sqrt{6}$, es decir, $s_1 = -1.550510$ y $s_2 = -6.449490\,\text{s}^{-1}$.

*Solución.*
Con $i = 0.4 + Ae^{s_1 t} + Be^{s_2 t}$:

$$
A + B = 1 - 0.4 = 0.6,
\qquad
s_1 A + s_2 B = 0
\quad\Rightarrow\quad
A = \frac{0.6\,s_2}{s_2 - s_1} = 0.789898,
\quad
B = -0.189898
$$

$$
i(t) = 0.4 + 0.7899e^{-1.551t} - 0.1899e^{-6.449t}\,\text{A}
$$

*Verificación.*
Sustitución numérica en $t = 0.3\,\text{s}$: $i = 0.868657$, $di/dt = -0.592278$ y $d^2i/dt^2 = 0.051654$, y $0.051654 + 8 \cdot (-0.592278) + 10 \cdot 0.868657 = 4.000000$.
En $t = 0$: $0.4 + 0.789898 - 0.189898 = 1$, como pide el enunciado.
