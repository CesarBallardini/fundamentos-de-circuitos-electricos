*Planteo.*
En la figura 8.92, la fuente $4u(t)$ A (flecha hacia arriba), el resistor de 2 Ω, el capacitor de 0.5 F (tensión $v$, $+$ arriba) y el inductor de 1 H (corriente $i$, hacia abajo) están en paralelo entre la línea superior y la inferior.
Con $v(0) = 0$ e $i(0) = 1\,\text{A}$, se piden $v(t)$ e $i(t)$ para $t > 0$.

*Ecuaciones.*
La LCK en el nodo superior, con $v = L\,di/dt$, es la del *RLC* en paralelo con fuente:

$$
4 = \frac{v}{2} + 0.5\,\frac{dv}{dt} + i,
\qquad
v = 1 \cdot \frac{di}{dt}
$$

$$
\alpha = \frac{1}{2RC} = \frac{1}{2 \cdot 2 \cdot 0.5} = 0.5\,\text{s}^{-1},
\qquad
\omega_0 = \frac{1}{\sqrt{1 \cdot 0.5}} = 1.414214\,\text{rad/s}
$$

*Solución.*
Valores iniciales: $i(0^+) = 1\,\text{A}$ y $di/dt(0^+) = v(0)/L = 0$; para $v$, $v(0^+) = 0$ y $0.5\,dv/dt(0^+) = 4 - 0 - 1$, es decir, $dv/dt(0^+) = 6\,\text{V/s}$.
Valores finales: en cd el inductor es un corto, $i(\infty) = 4\,\text{A}$ y $v(\infty) = 0$.
Con $\alpha < \omega_0$ la respuesta es subamortiguada, con $\omega_d = \sqrt{2 - 0.25} = 1.322876\,\text{rad/s}$:

$$
i = 4 + e^{-0.5t}(A\cos\omega_d t + B\sin\omega_d t),
\qquad
A = 1 - 4 = -3,
\qquad
B = \frac{0 + 0.5 \cdot (-3)}{1.322876} = -1.133893
$$

$$
i(t) = 4 - e^{-0.5t}\left(3\cos 1.323t + 1.134\sin 1.323t\right)\,\text{A}, \quad t > 0
$$

Para $v$, con $A = 0$ y $B = 6/1.322876 = 4.535574$:

$$
v(t) = 4.536e^{-0.5t}\sin 1.323t\,\text{V}, \quad t > 0
$$

*Verificación.*
En $t = 1\,\text{s}$, $i = 2.886779\,\text{A}$ y $v = 2.666853\,\text{V}$; la derivada numérica de $i$ da $L\,di/dt = 2.666853\,\text{V}$, igual a $v$, y con $dv/dt = -0.440412\,\text{V/s}$ la LCK da $2.666853/2 + 0.5 \cdot (-0.440412) + 2.886779 = 4.000\,\text{A}$.
La simulación de la netlist de la caja da $i(0^+) = 1\,\text{A}$, $i(\infty) = 4\,\text{A}$, $v(\infty) = 0$ y $\omega_d = 1.32287\,\text{rad/s}$.
