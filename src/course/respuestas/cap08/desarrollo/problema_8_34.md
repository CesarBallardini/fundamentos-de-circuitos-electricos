*Planteo.*
En la figura 8.82, la fuente $20u(-t)$ V ($+$ arriba) y el resistor de 5 Ω están entre el nodo superior $a$ y la línea inferior; de $a$ sale el capacitor de 1/16 F (tensión $v$, $+$ en $a$) hacia el nodo $b$, del que baja el inductor de ¼ H con $i$ hacia abajo.
Se pide $i(t)$ para $t > 0$.

*Ecuaciones.*
Para $t < 0$, en cd, el capacitor no conduce y el inductor pone $b$ en la referencia:

$$
v(0^-) = 20 - 0 = 20\,\text{V},
\qquad
i(0^-) = 0
$$

Para $t > 0$ la fuente vale cero, es decir, un cortocircuito que pone $a$ en la referencia y deja al de 5 Ω sin tensión.
Queda un lazo $LC$ sin resistencia: $i$ pasa por el capacitor de $a$ a $b$ y baja por el inductor, así que

$$
\frac{1}{16}\,\frac{dv}{dt} = i,
\qquad
\frac{1}{4}\,\frac{di}{dt} = v_b = -v
$$

$$
\alpha = 0,
\qquad
\omega_0 = \frac{1}{\sqrt{\tfrac{1}{4} \cdot \tfrac{1}{16}}} = 8\,\text{rad/s}
$$

*Solución.*
Valores iniciales: $i(0^+) = 0$ y $di/dt(0^+) = -20/(1/4) = -80\,\text{A/s}$.
Sin resistencia la respuesta no se amortigua: $i = A\cos 8t + B\sin 8t$, con $A = 0$ y $8B = -80$:

$$
i(t) = -10\sin 8t\,\text{A}, \quad t > 0
$$

*Verificación.*
Con $v = 20\cos 8t$: $\tfrac{1}{16}\,dv/dt = -10\sin 8t = i$ y $\tfrac{1}{4}\,di/dt = -20\cos 8t = -v$.
Conservación de la energía: los $\tfrac{1}{2} \cdot \tfrac{1}{16} \cdot 20^2 = 12.5\,\text{J}$ del capacitor pasan enteros al inductor en el pico, $\tfrac{1}{2} \cdot \tfrac{1}{4} \cdot 10^2 = 12.5\,\text{J}$.
La simulación de la netlist de la caja da $\omega_0 = 8\,\text{rad/s}$.
