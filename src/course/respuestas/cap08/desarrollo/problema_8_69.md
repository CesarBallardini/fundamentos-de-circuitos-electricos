*Planteo.*
En la figura 8.114, el resistor de 1 Ω, el inductor de 10 H (corriente $i$, hacia abajo) y el capacitor de 2.5 F (tensión $v$, $+$ arriba) están en paralelo, sin fuente.
Con $v(0) = 30\,\text{V}$ e $i(0) = 2\,\text{A}$, se pide $i(t)$ para $0 < t < 20\,\text{s}$; el libro pide *PSpice*, aquí se usa ngspice, y la respuesta se obtiene también en forma analítica.

*Ecuaciones.*
La LCK en el nodo superior y la tensión del inductor dan el *RLC* en paralelo sin fuente:

$$
\frac{v}{1} + 2.5\,\frac{dv}{dt} + i = 0,
\qquad
v = 10\,\frac{di}{dt}
$$

$$
\alpha = \frac{1}{2 \cdot 1 \cdot 2.5} = 0.2\,\text{s}^{-1},
\qquad
\omega_0 = \frac{1}{\sqrt{10 \cdot 2.5}} = 0.2\,\text{rad/s}
$$

*Solución.*
Valores iniciales: $i(0^+) = 2\,\text{A}$ y $di/dt(0^+) = v(0)/L = 30/10 = 3\,\text{A/s}$; valor final $i(\infty) = 0$.
Con $\alpha = \omega_0$ la respuesta es críticamente amortiguada, $i = (A + Bt)e^{-0.2t}$, con $A = 2$ y $B = 3 + 0.2 \cdot 2 = 3.4$:

$$
i(t) = (2 + 3.4t)e^{-0.2t}\,\text{A}, \quad t > 0
$$

Al final del intervalo, $i(20\,\text{s}) = 70e^{-4} = 1.282095\,\text{A}$.

*Verificación.*
La tensión es $v = 10\,di/dt = (30 - 6.8t)e^{-0.2t}\,\text{V}$, que vale 30 V en $t = 0$.
Balance de energía: al principio el inductor guarda $\tfrac{1}{2} \cdot 10 \cdot 2^2 = 20\,\text{J}$ y el capacitor $\tfrac{1}{2} \cdot 2.5 \cdot 30^2 = 1125\,\text{J}$; el de 1 Ω disipa $\int_0^\infty (30 - 6.8t)^2e^{-0.4t}\,dt = 2250 - 2550 + 1445 = 1145\,\text{J}$, la suma.
La simulación de la netlist de la caja da $i(\infty) = 0$ e $i(20\,\text{s}) = 1.28209\,\text{A}$.
