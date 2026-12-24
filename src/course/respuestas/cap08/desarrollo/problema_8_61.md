*Planteo.*
El circuito es el del problema 8.5 (figura 8.66): la fuente $4u(t)$ A entra en el nodo $a$, del que bajan el resistor de 4 Ω (corriente $i$, hacia abajo) y el capacitor de ¼ F; el inductor de 1 H une $a$ con el nodo $b$, del que baja el resistor de 6 Ω (tensión $v$, $+$ arriba).
Se piden $i$ y $v$ para $t > 0$; antes de $t = 0$ la fuente vale cero y todo está en reposo.

*Ecuaciones.*
Con $v_C$ la tensión de $a$ ($i = v_C/4$) e $i_L$ la corriente del inductor ($v = 6i_L$):

$$
\frac{1}{4}\,\frac{dv_C}{dt} = 4 - \frac{v_C}{4} - i_L,
\qquad
1 \cdot \frac{di_L}{dt} = v_C - 6i_L
$$

Eliminando una variable: $s^2 + (1 + 6)s + 4\left(1 + \tfrac{6}{4}\right) = s^2 + 7s + 10 = 0$,

$$
\alpha = 3.5\,\text{s}^{-1},
\qquad
\omega_0 = \sqrt{10} = 3.162278\,\text{rad/s}
$$

*Solución.*
Con $\alpha > \omega_0$ la respuesta es sobreamortiguada, con raíces $-2$ y $-5\,\text{s}^{-1}$.
Valores iniciales: $v_C(0^+) = 0$ e $i_L(0^+) = 0$, así que $i(0^+) = 0$, $v(0^+) = 0$, $di/dt(0^+) = \tfrac{1}{4} \cdot 16 = 4\,\text{A/s}$ (con $dv_C/dt(0^+) = 4/0.25$) y $dv/dt(0^+) = 6\,di_L/dt(0^+) = 6\,(v_C - 6i_L) = 0$.
Valores finales: en cd los 4 A se reparten entre 4 Ω y 6 Ω, $i(\infty) = 4 \cdot 6/10 = 2.4\,\text{A}$ y $v(\infty) = 6 \cdot 1.6 = 9.6\,\text{V}$.

$$
i:\ A + B = -2.4,\ \ -2A - 5B = 4
\ \Rightarrow\
A = -2.666667,\ B = 0.266667
$$

$$
v:\ A + B = -9.6,\ \ -2A - 5B = 0
\ \Rightarrow\
A = -16,\ B = 6.4
$$

$$
i(t) = 2.4 - 2.667e^{-2t} + 0.2667e^{-5t}\,\text{A},
\qquad
v(t) = 9.6 - 16e^{-2t} + 6.4e^{-5t}\,\text{V}, \quad t > 0
$$

*Verificación.*
En $t = 0.3\,\text{s}$, $i = 0.996004\,\text{A}$ y $v = 2.247047\,\text{V}$; la ecuación del inductor, $\tfrac{1}{6}\,dv/dt = 4i - v$, da $1.736968$ a cada lado, y la del capacitor, $\tfrac{1}{4} \cdot 4\,di/dt = 4 - i - v/6$, da $2.629489$ a cada lado.
La simulación de la netlist de la caja da $i(\infty) = 2.4\,\text{A}$ y $v(\infty) = 9.6\,\text{V}$.
