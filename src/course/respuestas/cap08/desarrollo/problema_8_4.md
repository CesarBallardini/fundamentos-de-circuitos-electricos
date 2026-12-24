*Planteo.*
En la figura 8.65, la fuente $40u(-t)$ V, el resistor de 3 Ω y el inductor de 0.25 H (con $i$ hacia la derecha) llegan al nodo superior $a$; de $a$ a la línea inferior están el capacitor de 0.1 F ($v$, $+$ arriba), el resistor de 5 Ω y la fuente $4u(t)$ A, cuya flecha entra en $a$.
Se piden $v$ e $i$ en $0^+$, sus derivadas en $0^+$ y sus valores finales.

*Ecuaciones.*
Para $t < 0$ actúa sólo la fuente de 40 V; en cd el inductor es un corto y el capacitor un abierto, así que $i$ recorre 3 Ω y 5 Ω:

$$
i(0^-) = \frac{40}{3 + 5} = 5\,\text{A},
\qquad
v(0^-) = 5 \cdot 5 = 25\,\text{V}
$$

Para $t > 0$ la fuente de tensión vale cero (un cortocircuito) y entra la de 4 A; la LCK en $a$ y la LTK en la rama del inductor dan

$$
0.1\,\frac{dv}{dt} = i + 4 - \frac{v}{5},
\qquad
0.25\,\frac{di}{dt} = -3i - v
$$

La matriz del sistema, $\begin{bmatrix} -2 & 10 \\ -4 & -12 \end{bmatrix}$, tiene traza $-14$ y determinante $24 + 40 = 64$:

$$
s^2 + 14s + 64 = 0,
\qquad
\alpha = 7\,\text{s}^{-1},
\qquad
\omega_0 = 8\,\text{rad/s}
$$

*Solución.*
a) Por continuidad, $v(0^+) = 25\,\text{V}$ e $i(0^+) = 5\,\text{A}$.

b) Con esos valores en las ecuaciones:

$$
\frac{dv}{dt}(0^+) = \frac{5 + 4 - 25/5}{0.1} = 40\,\text{V/s},
\qquad
\frac{di}{dt}(0^+) = \frac{-15 - 25}{0.25} = -160\,\text{A/s}
$$

c) En cd los 4 A se reparten entre el de 5 Ω y el de 3 Ω, que el inductor y la fuente apagada ponen en paralelo:

$$
v(\infty) = 4 \cdot \frac{3 \cdot 5}{3 + 5} = 7.5\,\text{V},
\qquad
i(\infty) = -\frac{7.5}{3} = -2.5\,\text{A}
$$

Como $\alpha < \omega_0$, la respuesta es subamortiguada, con $\omega_d = \sqrt{64 - 49} = 3.872983\,\text{rad/s}$:

$$
v(t) = 7.5 + e^{-7t}\left(17.5\cos 3.873t + 41.96\sin 3.873t\right)\,\text{V},
\qquad
i(t) = -2.5 + e^{-7t}\left(7.5\cos 3.873t - 27.76\sin 3.873t\right)\,\text{A}
$$

donde $41.957320 = (40 + 7 \cdot 17.5)/3.872983$ y $-27.756381 = (-160 + 7 \cdot 7.5)/3.872983$.

*Verificación.*
Sustitución en $t = 0.2\,\text{s}$: las expresiones dan $v = 17.820927\,\text{V}$ e $i = -5.965504\,\text{A}$; entonces $0.1\,dv/dt = -5.529690\,\text{A}$, igual a $i + 4 - v/5$, y $0.25\,di/dt = 0.075585\,\text{V}$, igual a $-3i - v$.
La simulación de la netlist de la caja da $v(0^+) = 25\,\text{V}$, $i(0^+) = 5.000\,\text{A}$, $v(\infty) = 7.5\,\text{V}$, $i(\infty) = -2.5\,\text{A}$ y $\omega_d = 3.87298\,\text{rad/s}$.
