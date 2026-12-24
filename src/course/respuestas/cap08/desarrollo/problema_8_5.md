*Planteo.*
En la figura 8.66, la fuente $4u(t)$ A entra en el nodo superior izquierdo $a$; de $a$ a la línea inferior bajan el resistor de 4 Ω (con $i$ hacia abajo) y el capacitor de ¼ F, y el inductor de 1 H lleva de $a$ al nodo $b$, del que baja el resistor de 6 Ω (tensión $v$, $+$ arriba).
Se piden $i$ y $v$ en $0^+$, sus derivadas en $0^+$ y sus valores finales.

*Ecuaciones.*
Antes de $t = 0$ no hay fuente: el capacitor y el inductor están descargados.
La tensión del capacitor es la de $a$, así que $i = v_C/4$, y la corriente del inductor $i_L$ recorre el de 6 Ω, así que $v = 6i_L$.
Para $t > 0$, la LCK en $a$ y la LTK en la rama del inductor son

$$
\frac{1}{4}\,\frac{dv_C}{dt} = 4 - \frac{v_C}{4} - i_L,
\qquad
1 \cdot \frac{di_L}{dt} = v_C - 6i_L
$$

La matriz $\begin{bmatrix} -1 & -4 \\ 1 & -6 \end{bmatrix}$ tiene traza $-7$ y determinante $6 + 4 = 10$:

$$
s^2 + 7s + 10 = 0,
\qquad
\alpha = 3.5\,\text{s}^{-1},
\qquad
\omega_0 = \sqrt{10} = 3.162278\,\text{rad/s}
$$

*Solución.*
a) $v_C$ e $i_L$ no saltan desde cero:

$$
i(0^+) = 0,
\qquad
v(0^+) = 0
$$

b) En $0^+$ los 4 A entran enteros al capacitor: $dv_C/dt(0^+) = 4/(1/4) = 16\,\text{V/s}$; el inductor tiene tensión $v_C - 6i_L = 0$:

$$
\frac{di}{dt}(0^+) = \frac{1}{4}\,\frac{dv_C}{dt}(0^+) = 4\,\text{A/s},
\qquad
\frac{dv}{dt}(0^+) = 6\,\frac{di_L}{dt}(0^+) = 0
$$

c) En cd los 4 A se reparten entre 4 Ω y 6 Ω:

$$
i(\infty) = 4 \cdot \frac{6}{4 + 6} = 2.4\,\text{A},
\qquad
v(\infty) = 6 \cdot 4 \cdot \frac{4}{4 + 6} = 9.6\,\text{V}
$$

Con $\alpha > \omega_0$ la respuesta es sobreamortiguada, con raíces $-2$ y $-5\,\text{s}^{-1}$:

$$
i(t) = 2.4 - 2.666667e^{-2t} + 0.266667e^{-5t}\,\text{A},
\qquad
v(t) = 9.6 - 16e^{-2t} + 6.4e^{-5t}\,\text{V}
$$

*Verificación.*
Las expresiones cumplen las condiciones iniciales: $2.4 - 2.666667 + 0.266667 = 0$, $2 \cdot 2.666667 - 5 \cdot 0.266667 = 4$, $9.6 - 16 + 6.4 = 0$ y $32 - 32 = 0$.
Sustitución en $t = 0.3\,\text{s}$: $\tfrac{1}{4} \cdot 4\,di/dt = 2.629489\,\text{A}$, igual a $4 - i - v/6$, y $di_L/dt = 1.736968\,\text{A/s}$, igual a $4i - v$.
La simulación de la netlist de la caja da $i(\infty) = 2.4\,\text{A}$ y $v(\infty) = 9.6\,\text{V}$.
