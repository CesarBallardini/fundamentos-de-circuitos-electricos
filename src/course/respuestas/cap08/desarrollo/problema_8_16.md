*Planteo.*
En la figura 8.70, la fuente de 30 V, el resistor de 10 Ω y la llave llegan al nodo $a$; de $a$ bajan a la línea inferior el resistor de 40 Ω y una rama con el resistor de 60 Ω, el capacitor de 1 mF y el inductor de 2.5 H en serie, con $i$ hacia abajo.
La flecha de la llave se aleja del contacto: la llave se abre en $t = 0$.
Se pide $i(t)$ para $t > 0$.

*Ecuaciones.*
Para $t < 0$, en cd, el capacitor es un abierto: $i = 0$, y la tensión del capacitor ($+$ arriba) es la de $a$, dada por el divisor de 10 Ω y 40 Ω:

$$
v_C(0^-) = 30 \cdot \frac{40}{10 + 40} = 24\,\text{V},
\qquad
i(0^-) = 0
$$

Para $t > 0$, $i$ baja por la rama serie y vuelve por el de 40 Ω, así que $v_a = -40i$ y la LTK por la rama da

$$
2.5\,\frac{di}{dt} = -100i - v_C,
\qquad
10^{-3}\,\frac{dv_C}{dt} = i
$$

Es un *RLC* en serie con $R = 100\,\Omega$:

$$
\alpha = \frac{100}{2 \cdot 2.5} = 20\,\text{s}^{-1},
\qquad
\omega_0 = \frac{1}{\sqrt{2.5 \cdot 10^{-3}}} = 20\,\text{rad/s}
$$

*Solución.*
Valores iniciales: $i(0^+) = 0$ y $di/dt(0^+) = -v_C(0^+)/2.5 = -24/2.5 = -9.6\,\text{A/s}$; valor final $i(\infty) = 0$, porque no queda fuente.
Con $\alpha = \omega_0$ la respuesta es críticamente amortiguada, $i = (A + Bt)e^{-20t}$, con $A = i(0^+) = 0$ y $B - 20A = -9.6$:

$$
i(t) = -9.6t\,e^{-20t}\,\text{A}, \quad t > 0
$$

*Verificación.*
Balance de energía: el capacitor guarda al principio $\tfrac{1}{2} \cdot 10^{-3} \cdot 24^2 = 0.288\,\text{J}$, y los 100 Ω del lazo disipan $\int_0^\infty 100 \cdot 9.6^2\,t^2 e^{-40t}\,dt = 9216 \cdot \dfrac{2}{40^3} = 0.288\,\text{J}$.
La simulación de la netlist de la caja da $i(\infty) = 0$.
