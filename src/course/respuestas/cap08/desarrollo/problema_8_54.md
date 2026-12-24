*Planteo.*
En la figura 8.100, la fuente de 9 A (flecha hacia arriba) y el resistor de 40 Ω están en el contacto $A$; el resistor de 20 Ω baja del contacto $B$.
El polo común $c$ de la llave lleva el capacitor de 10 mF (tensión $v$, $+$ arriba) a la referencia y, por el resistor de 50 Ω, el inductor de 20 mH (corriente $i$, hacia abajo).
En $t = 0$ la llave pasa de $A$ a $B$; se piden $i$ y $v$ en $0^+$, sus derivadas en $0^+$ y sus valores finales.

*Ecuaciones.*
Para $t < 0$, en cd, el capacitor está abierto y el inductor es un corto: los 9 A se reparten entre el de 40 Ω y el de 50 Ω, en paralelo:

$$
v(0^-) = 9 \cdot \frac{40 \cdot 50}{40 + 50} = 200\,\text{V},
\qquad
i(0^-) = \frac{200}{50} = 4\,\text{A}
$$

Para $t > 0$ el capacitor alimenta el de 20 Ω y la rama *RL*:

$$
0.01\,\frac{dv}{dt} = -\frac{v}{20} - i,
\qquad
0.02\,\frac{di}{dt} = v - 50i
$$

Eliminando $v$, $s^2 + \left(\frac{1}{20C} + \frac{50}{L}\right)s + \frac{1 + 50/20}{LC} = s^2 + (5 + 2500)s + 5000 \cdot 3.5 = s^2 + 2505s + 17\,500 = 0$:

$$
\alpha = 1252.5\,\text{s}^{-1},
\qquad
\omega_0 = \sqrt{17\,500} = 132.287566\,\text{rad/s}
$$

*Solución.*
a) $i(0^+) = 4\,\text{A}$ y $v(0^+) = 200\,\text{V}$, por continuidad.

b) $di/dt(0^+) = (200 - 50 \cdot 4)/0.02 = 0$ y $dv/dt(0^+) = (-200/20 - 4)/0.01 = -1400\,\text{V/s}$.

c) Sin fuente, $i(\infty) = 0$ y $v(\infty) = 0$.

Con $\alpha > \omega_0$ la respuesta es sobreamortiguada, con raíces $s_1 = -7.005620$ y $s_2 = -2497.994380\,\text{s}^{-1}$; las constantes se obtienen de los valores de a) y b), $A_i + B_i = 4$ con $s_1A_i + s_2B_i = 0$, y $A_v + B_v = 200$ con $s_1A_v + s_2B_v = -1400$, es decir, $A_i = 4.011250$, $B_i = -0.011250$, $A_v = 200.000451$ y $B_v = -0.000451$:

$$
i(t) = 4.011e^{-7.006t} - 0.01125e^{-2498t}\,\text{A},
\qquad
v(t) = 200e^{-7.006t} - 0.0004512e^{-2498t}\,\text{V}, \quad t > 0
$$

*Verificación.*
En $t = 10\,\text{ms}$ las expresiones dan $i = 3.739854\,\text{A}$ y $v = 186.468704\,\text{V}$; $0.02\,di/dt = -0.524000\,\text{V}$ coincide con $v - 50i$, y $0.01\,dv/dt = -13.063289\,\text{A}$ con $-v/20 - i$.
La simulación de la netlist de la caja da $i(0^+) = 4\,\text{A}$, $v(0^+) = 200\,\text{V}$ y valores finales nulos.
