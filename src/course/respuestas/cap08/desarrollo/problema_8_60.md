*Planteo.*
En la figura 8.106, la fuente $4u(t)$ A (flecha hacia arriba), el resistor de 2 Ω y un inductor de 1 H (corriente $i_1$, hacia abajo) van del nodo $a$ a la línea inferior; el resistor de 3 Ω une $a$ con el nodo $b$, del que baja el otro inductor de 1 H (corriente $i_2$, hacia abajo).
Se piden $i_1$ e $i_2$ para $t > 0$; antes de $t = 0$ la fuente vale cero y todo está en reposo.

*Ecuaciones.*
La LCK en $a$ (por el de 3 Ω pasa $i_2$) y las tensiones de los inductores dan

$$
4 = \frac{v_a}{2} + i_1 + i_2,
\qquad
\frac{di_1}{dt} = v_a,
\qquad
\frac{di_2}{dt} = v_a - 3i_2
$$

es decir, $di_1/dt = 2(4 - i_1 - i_2)$ y $di_2/dt = 2(4 - i_1 - i_2) - 3i_2$.
La matriz del sistema, $\begin{bmatrix} -2 & -2 \\ -2 & -5 \end{bmatrix}$, tiene traza $-7$ y determinante $6$:

$$
s^2 + 7s + 6 = 0,
\qquad
\alpha = 3.5\,\text{s}^{-1},
\qquad
\omega_0 = \sqrt{6} = 2.449490\,\text{rad/s}
$$

*Solución.*
Con $\alpha > \omega_0$ la respuesta es sobreamortiguada, con raíces $-1$ y $-6\,\text{s}^{-1}$.
Valores iniciales: $i_1(0^+) = i_2(0^+) = 0$, así que $v_a(0^+) = 8\,\text{V}$ y $di_1/dt(0^+) = di_2/dt(0^+) = 8\,\text{A/s}$.
Valores finales: en cd el primer inductor pone $a$ en la referencia y toma los 4 A; la rama del de 3 Ω queda sin tensión, $i_1(\infty) = 4\,\text{A}$ e $i_2(\infty) = 0$.

$$
i_1:\ A + B = -4,\ \ -A - 6B = 8
\ \Rightarrow\
A = -3.2,\ B = -0.8;
\qquad
i_2:\ A + B = 0,\ \ -A - 6B = 8
\ \Rightarrow\
A = 1.6,\ B = -1.6
$$

$$
i_1(t) = 4 - 3.2e^{-t} - 0.8e^{-6t}\,\text{A},
\qquad
i_2(t) = 1.6e^{-t} - 1.6e^{-6t}\,\text{A}, \quad t > 0
$$

*Verificación.*
La LTK de la malla de los dos inductores y el de 3 Ω pide $di_1/dt = 3i_2 + di_2/dt$; en $t = 0.5\,\text{s}$, $di_1/dt = 2.179876\,\text{A/s}$ y $3 \cdot 0.890790 + (-0.492493) = 2.179876\,\text{A/s}$.
La LCK también se cumple: $2(4 - 2.019272 - 0.890790) = 2.179876\,\text{V} = v_a$.
La simulación de la netlist de la caja da $i_1(\infty) = 4\,\text{A}$ e $i_2(\infty) = 0$.
