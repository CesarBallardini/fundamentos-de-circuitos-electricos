*Planteo.*
En la figura 8.64, el nodo superior izquierdo $a$ reúne cuatro ramas hacia la línea inferior: el resistor de 10 Ω (tensión $v_R$, $+$ arriba), la fuente $2u(t)$ A (flecha hacia $a$), el capacitor de ¼ F ($v_C$, $+$ arriba) en serie con la fuente de 10 V ($+$ arriba) y el resistor de 40 Ω en serie con el inductor de ⅛ H ($i_L$ hacia abajo).
Se piden $i_L$, $v_C$ y $v_R$ en $0^+$, sus derivadas en $0^+$ y sus valores finales.

*Ecuaciones.*
La rama del capacitor da $v_a = v_C + 10$, y $v_R = v_a$.
Para $t > 0$, la LCK en $a$ y la LTK en la rama del inductor son

$$
2 = \frac{v_a}{10} + \frac{1}{4}\,\frac{dv_C}{dt} + i_L,
\qquad
\frac{1}{8}\,\frac{di_L}{dt} = v_a - 40\,i_L
$$

Para $t < 0$ la fuente de corriente vale cero; en cd el inductor pone $a$ en la referencia ($v_a = 0$ a través del de 40 Ω sin corriente) y el capacitor no conduce:

$$
v_C(0^-) = 0 - 10 = -10\,\text{V},
\qquad
i_L(0^-) = 0,
\qquad
v_R(0^-) = 0
$$

Con $v_a = v_C + 10$, las dos ecuaciones son un sistema con matriz $\begin{bmatrix} -0.4 & -4 \\ 8 & -320 \end{bmatrix}$, de traza $-320.4$ y determinante $128 + 32 = 160$:

$$
s^2 + 320.4s + 160 = 0,
\qquad
\alpha = 160.2\,\text{s}^{-1},
\qquad
\omega_0 = \sqrt{160} = 12.649111\,\text{rad/s}
$$

*Solución.*
a) $v_C$ e $i_L$ no saltan, así que $v_a(0^+) = -10 + 10 = 0$:

$$
i_L(0^+) = 0,
\qquad
v_C(0^+) = -10\,\text{V},
\qquad
v_R(0^+) = 0
$$

b) En $0^+$ los 2 A entran enteros al capacitor, y el inductor tiene tensión $v_a - 40i_L = 0$:

$$
\frac{di_L}{dt}(0^+) = 0,
\qquad
\frac{dv_C}{dt}(0^+) = \frac{2}{1/4} = 8\,\text{V/s},
\qquad
\frac{dv_R}{dt}(0^+) = \frac{dv_C}{dt}(0^+) = 8\,\text{V/s}
$$

c) En cd los 2 A se reparten entre 10 Ω y 40 Ω (el inductor es un corto, el capacitor un abierto): $v_a = 2 \cdot (10 \parallel 40) = 16\,\text{V}$:

$$
i_L(\infty) = \frac{16}{40} = 0.4\,\text{A},
\qquad
v_C(\infty) = 16 - 10 = 6\,\text{V},
\qquad
v_R(\infty) = 16\,\text{V}
$$

Como $\alpha > \omega_0$, la respuesta es sobreamortiguada, con raíces $-0.500157$ y $-319.899843\,\text{s}^{-1}$; por ejemplo,

$$
i_L(t) = 0.4 - 0.40062637e^{-0.5002t} + 0.00062637e^{-319.9t}\,\text{A}
$$

*Verificación.*
La expresión de $i_L$ cumple las condiciones iniciales: $0.4 - 0.40062637 + 0.00062637 = 0$ y $0.40062637 \cdot 0.500157 - 0.00062637 \cdot 319.899843 = 0.200376 - 0.200376 = 0$.
La simulación de la netlist de la caja da $v_C(0^+) = -10\,\text{V}$, $i_L(\infty) = 0.4\,\text{A}$, $v_C(\infty) = 6\,\text{V}$ y $v_R(\infty) = 16\,\text{V}$.
