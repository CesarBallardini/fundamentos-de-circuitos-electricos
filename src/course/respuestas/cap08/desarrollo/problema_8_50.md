*Planteo.*
En la figura 8.97, la fuente de 30 V y el resistor de 10 Ω llegan al nodo superior $a$, del que bajan a la línea inferior la fuente $6u(t)$ A (flecha hacia arriba), el capacitor de 10 mF, el resistor de 40 Ω y el inductor de 4 H (corriente $i$, hacia abajo).
Se pide $i(t)$ para $t > 0$.

*Ecuaciones.*
Para $t < 0$ la fuente de corriente vale cero; en cd el inductor pone $a$ en la referencia:

$$
v(0^-) = 0,
\qquad
i(0^-) = \frac{30}{10} = 3\,\text{A}
$$

Para $t > 0$, la fuente de 30 V con el de 10 Ω equivale a una fuente de Norton de 3 A con 10 Ω; junto con los 6 A y el de 40 Ω, queda un *RLC* en paralelo con $9\,\text{A}$ y $R = 10 \parallel 40 = 8\,\Omega$:

$$
9 = \frac{v}{8} + 0.01\,\frac{dv}{dt} + i,
\qquad
v = 4\,\frac{di}{dt}
$$

$$
\alpha = \frac{1}{2 \cdot 8 \cdot 0.01} = 6.25\,\text{s}^{-1},
\qquad
\omega_0 = \frac{1}{\sqrt{4 \cdot 0.01}} = 5\,\text{rad/s}
$$

*Solución.*
Valores iniciales: $i(0^+) = 3\,\text{A}$ y $di/dt(0^+) = v(0)/L = 0$; valor final $i(\infty) = 9\,\text{A}$.
Con $\alpha > \omega_0$ la respuesta es sobreamortiguada, con raíces $-6.25 \pm \sqrt{39.0625 - 25} = -6.25 \pm 3.75$, es decir, $s_1 = -2.5$ y $s_2 = -10\,\text{s}^{-1}$:

$$
A + B = 3 - 9 = -6,
\qquad
-2.5A - 10B = 0
\quad\Rightarrow\quad
A = -8,
\quad
B = 2
$$

$$
i(t) = 9 - 8e^{-2.5t} + 2e^{-10t}\,\text{A}, \quad t > 0
$$

*Verificación.*
La tensión es $v = 4\,di/dt = 80\left(e^{-2.5t} - e^{-10t}\right)\,\text{V}$; en $t = 0.2\,\text{s}$, $i = 4.418425\,\text{A}$, $v = 37.695630\,\text{V}$ y $dv/dt = -13.037905\,\text{V/s}$, y la LCK da $37.695630/8 + 0.01 \cdot (-13.037905) + 4.418425 = 9.000\,\text{A}$.
La simulación de la netlist de la caja da $i(0^+) = 3\,\text{A}$ e $i(\infty) = 9\,\text{A}$.
