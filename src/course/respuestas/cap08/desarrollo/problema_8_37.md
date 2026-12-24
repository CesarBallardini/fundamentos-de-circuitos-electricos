*Planteo.*
En la figura 8.85, tres resistores de 6 Ω forman un triángulo entre el nodo superior $T$, el nodo izquierdo $P$ y el nodo central $Q$.
De $P$ baja la llave hasta la fuente de 30 V ($+$ arriba); de $Q$ baja el inductor de ½ H, con $i$ hacia abajo, hasta la fuente de 10 V ($+$ arriba); de $T$ baja el capacitor de ⅛ F por la derecha; todo cierra en la línea inferior.
La llave se abre en $t = 0$ (la flecha se aleja del contacto); se pide $i(t)$ para $t > 0$.

*Ecuaciones.*
Para $t < 0$, en cd, la llave fija $v_P = 30\,\text{V}$, el inductor fija $v_Q = 10\,\text{V}$ y el capacitor no conduce, así que $T$ queda en el punto medio del divisor de dos 6 Ω entre $P$ y $Q$:

$$
v_T = v_C(0^-) = 20\,\text{V},
\qquad
i(0^-) = \frac{30 - 10}{6} + \frac{20 - 10}{6} = 3.333333 + 1.666667 = 5\,\text{A}
$$

Para $t > 0$, $P$ queda con sólo dos resistores, en serie entre $T$ y $Q$: $12\,\Omega$ en paralelo con el de 6 Ω directo, es decir, $R = 12 \parallel 6 = 4\,\Omega$.
Queda un lazo serie con el capacitor, los 4 Ω, el inductor y la fuente de 10 V:

$$
\frac{1}{2}\,\frac{di}{dt} = v_C - 4i - 10,
\qquad
\frac{1}{8}\,\frac{dv_C}{dt} = -i
$$

$$
\alpha = \frac{4}{2 \cdot 0.5} = 4\,\text{s}^{-1},
\qquad
\omega_0 = \frac{1}{\sqrt{0.5 \cdot 0.125}} = 4\,\text{rad/s}
$$

*Solución.*
Valores iniciales: $i(0^+) = 5\,\text{A}$ y $di/dt(0^+) = (20 - 4 \cdot 5 - 10)/0.5 = -20\,\text{A/s}$; valor final $i(\infty) = 0$, porque el capacitor corta la corriente continua.
Con $\alpha = \omega_0$ la respuesta es críticamente amortiguada, $i = (A + Bt)e^{-4t}$, con $A = 5$ y $B - 4A = -20$, es decir, $B = 0$:

$$
i(t) = 5e^{-4t}\,\text{A}, \quad t > 0
$$

*Verificación.*
Integrando la corriente, $v_C = 20 - 8\int_0^t 5e^{-4\tau}\,d\tau = 10 + 10e^{-4t}\,\text{V}$, que tiende a los 10 V de la fuente.
En la LTK, $v_C - 4i - 10 = 10 + 10e^{-4t} - 20e^{-4t} - 10 = -10e^{-4t}$, igual a $\tfrac{1}{2}\,di/dt = \tfrac{1}{2}(-20e^{-4t})$.
La simulación de la netlist de la caja da $i(0^+) = 5\,\text{A}$ e $i(\infty) = 0$.
