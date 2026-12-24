*Planteo.*
En la figura 8.84, la fuente $3u(t)$ A (flecha hacia arriba) y el resistor de 5 Ω están entre el nodo superior izquierdo $a$ y la línea inferior; de $a$ salen el inductor de 5 H (con $i$ hacia la derecha) y el resistor de 1 Ω hasta el nodo $c$; el capacitor de 0.2 F (tensión $v$, $+$ arriba) baja de $c$ al nodo $d$, y por la línea inferior siguen la fuente de 20 V (con el $-$ en $d$ y el $+$ hacia la izquierda) y el resistor de 2 Ω, que vuelve a la línea de la fuente de corriente.
Se piden $v(t)$ e $i(t)$ para $t > 0$.

*Ecuaciones.*
Para $t < 0$ la fuente de corriente vale cero y, en cd, el capacitor no deja pasar corriente: no cae tensión en ningún resistor, $v_a = v_c = 0$ y $v_d = -20\,\text{V}$:

$$
v(0^-) = 0 - (-20) = 20\,\text{V},
\qquad
i(0^-) = 0
$$

Para $t > 0$, la fuente de 3 A con el de 5 Ω equivale a 15 V ($+$ en $a$) en serie con 5 Ω.
La LTK del lazo serie, con $R = 5 + 1 + 2 = 8\,\Omega$ y las dos fuentes sumando $15 + 20 = 35\,\text{V}$, es

$$
5\,\frac{di}{dt} = 35 - v - 8i,
\qquad
0.2\,\frac{dv}{dt} = i
$$

$$
\alpha = \frac{8}{2 \cdot 5} = 0.8\,\text{s}^{-1},
\qquad
\omega_0 = \frac{1}{\sqrt{5 \cdot 0.2}} = 1\,\text{rad/s}
$$

*Solución.*
Valores iniciales: $v(0^+) = 20\,\text{V}$, $dv/dt(0^+) = 0$, $i(0^+) = 0$ y $di/dt(0^+) = (35 - 20)/5 = 3\,\text{A/s}$.
Valores finales: $i(\infty) = 0$ y $v(\infty) = 35\,\text{V}$.
Con $\alpha < \omega_0$ la respuesta es subamortiguada, con $\omega_d = \sqrt{1 - 0.64} = 0.6\,\text{rad/s}$:

$$
v(t) = 35 - e^{-0.8t}\left(15\cos 0.6t + 20\sin 0.6t\right)\,\text{V},
\qquad
i(t) = 5e^{-0.8t}\sin 0.6t\,\text{A}
$$

con $-20 = 0.8 \cdot (-15)/0.6$ para $v$ y $5 = 3/0.6$ para $i$.

*Verificación.*
Derivando $v$: $dv/dt = e^{-0.8t}\left[(12\cos 0.6t + 16\sin 0.6t) + (9\sin 0.6t - 12\cos 0.6t)\right] = 25e^{-0.8t}\sin 0.6t$, y $0.2 \cdot 25 = 5$: se cumple $i = C\,dv/dt$.
La simulación de la netlist de la caja da $v(0^+) = 20\,\text{V}$, $v(\infty) = 35\,\text{V}$, $i(\infty) = 0$ y $\omega_d = 0.600008\,\text{rad/s}$.
