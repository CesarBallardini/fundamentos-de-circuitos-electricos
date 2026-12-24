*Planteo.*
En la figura 8.96, la fuente de 12 V, el resistor de 4 Ω y la llave llegan al nodo superior $a$, del que bajan a la línea inferior el inductor de 5 H (corriente $i$, hacia abajo), el capacitor de 1/20 F, el resistor de 5 Ω y la fuente de 3 A (flecha hacia arriba).
La flecha de la llave se aleja del contacto: la llave se abre en $t = 0$.
Se pide $i(t)$ para $t > 0$.

*Ecuaciones.*
Para $t < 0$, en cd, el inductor pone $a$ en la referencia: $v = 0$, el de 5 Ω y el capacitor no llevan corriente, y el inductor recibe la corriente de las dos fuentes:

$$
v(0^-) = 0,
\qquad
i(0^-) = \frac{12}{4} + 3 = 6\,\text{A}
$$

Para $t > 0$ queda un *RLC* en paralelo con la fuente de 3 A; con $v = 5\,di/dt$, la LCK en $a$ es

$$
3 = \frac{v}{5} + \frac{1}{20}\,\frac{dv}{dt} + i,
\qquad
\alpha = \frac{1}{2 \cdot 5 \cdot 0.05} = 2\,\text{s}^{-1},
\qquad
\omega_0 = \frac{1}{\sqrt{5 \cdot 0.05}} = 2\,\text{rad/s}
$$

*Solución.*
Valores iniciales: $i(0^+) = 6\,\text{A}$ y $di/dt(0^+) = v(0)/L = 0$; valor final $i(\infty) = 3\,\text{A}$.
Con $\alpha = \omega_0$ la respuesta es críticamente amortiguada, $i = 3 + (A + Bt)e^{-2t}$, con $A = 6 - 3 = 3$ y $B = 0 + 2 \cdot 3 = 6$:

$$
i(t) = 3 + (3 + 6t)e^{-2t}\,\text{A}, \quad t > 0
$$

*Verificación.*
La tensión es $v = 5\,di/dt = 5\left[6 - 2(3 + 6t)\right]e^{-2t} = -60te^{-2t}\,\text{V}$; en $t = 0.5\,\text{s}$, $v = -11.036383\,\text{V}$ (su mínimo, $dv/dt = 0$) e $i = 5.207277\,\text{A}$, y la LCK da $-11.036383/5 + 0 + 5.207277 = 3.000\,\text{A}$.
La simulación de la netlist de la caja da $i(0^+) = 6\,\text{A}$ e $i(\infty) = 3\,\text{A}$.
