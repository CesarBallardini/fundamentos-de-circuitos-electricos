*Planteo.*
En la figura 8.87, la fuente $60u(t)$ V y el resistor de 30 Ω llegan al nodo $a$, del que baja el resistor de 20 Ω; de $a$ sale el capacitor de 0.5 F (tensión $v$, $+$ en $a$) hacia el nodo $b$, y el inductor de 0.25 H lleva de $b$ a la fuente $30u(t)$ V ($+$ arriba), que baja a la línea inferior.
Se pide $v(t)$ para $t > 0$.

*Ecuaciones.*
Para $t < 0$ las dos fuentes valen cero: $v(0^-) = 0$ e $i_L(0^-) = 0$.
Para $t > 0$, la fuente de 60 V con 30 Ω y 20 Ω equivale, vista desde $a$, a

$$
V_{Th} = 60 \cdot \frac{20}{30 + 20} = 24\,\text{V},
\qquad
R_{Th} = \frac{30 \cdot 20}{30 + 20} = 12\,\Omega
$$

y queda un *RLC* en serie entre las dos fuentes:

$$
\alpha = \frac{12}{2 \cdot 0.25} = 24\,\text{s}^{-1},
\qquad
\omega_0 = \frac{1}{\sqrt{0.25 \cdot 0.5}} = 2.828427\,\text{rad/s}
$$

*Solución.*
Valores iniciales: $v(0^+) = 0$ y $dv/dt(0^+) = i_L(0^+)/C = 0$.
Valor final: en cd no circula corriente, $v_a = 24\,\text{V}$ y $v_b = 30\,\text{V}$, así que $v(\infty) = 24 - 30 = -6\,\text{V}$.
Con $\alpha > \omega_0$ la respuesta es sobreamortiguada, con raíces $-24 \pm \sqrt{576 - 8} = -24 \pm 23.832751$, es decir, $s_1 = -0.167249$ y $s_2 = -47.832751\,\text{s}^{-1}$:

$$
A + B = 0 - (-6) = 6,
\qquad
s_1 A + s_2 B = 0
\quad\Rightarrow\quad
A = \frac{6\,s_2}{s_2 - s_1} = 6.021053,
\quad
B = -0.021053
$$

$$
v(t) = -6 + 6.021e^{-0.1672t} - 0.02105e^{-47.83t}\,\text{V}, \quad t > 0
$$

*Verificación.*
La LTK del lazo es $LC\,d^2v/dt^2 + R_{Th}C\,dv/dt + v = 24 - 30$; en $t = 0.5\,\text{s}$ la expresión da $v = -0.461978$, $dv/dt = -0.926231$ y $d^2v/dt^2 = 0.154912$, y $0.125 \cdot 0.154912 + 6 \cdot (-0.926231) - 0.461978 = -6.000$.
La simulación de la netlist de la caja da $v(\infty) = -6\,\text{V}$.
El apéndice G del libro imprime $[30 + (0.021e^{-47.33t} - 6.021e^{-0.167t})]\,\text{V}$: el valor final es $24 - 30 = -6\,\text{V}$, la raíz rápida es $-47.83$ y $v(0) = 0$ porque las fuentes entran en $t = 0$; lo impreso da $v(0) = 24\,\text{V}$.
