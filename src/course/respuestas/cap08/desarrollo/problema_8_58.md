*Planteo.*
En la figura 8.104, el inductor de 0.25 H y el resistor de 0.5 Ω están en paralelo a la izquierda, entre el nodo del contacto 2 y la línea inferior; el contacto 1 lleva por el resistor de 8 Ω a la fuente de 4 V ($+$ arriba).
El polo común de la llave es el borne superior del capacitor de 1 F (tensión $v$, $+$ arriba).
La llave, mucho tiempo en 1, pasa a 2 en $t = 0$; se piden $v(0^+)$, $dv/dt(0^+)$ y $v(t)$ para $t \ge 0$.

*Ecuaciones.*
Para $t < 0$, en cd, el capacitor no lleva corriente y se carga a la tensión de la fuente; el inductor, sólo con el de 0.5 Ω, no lleva corriente:

$$
v(0^-) = 4\,\text{V},
\qquad
i_L(0^-) = 0
$$

Para $t > 0$ el capacitor queda en paralelo con el inductor y el de 0.5 Ω, un *RLC* en paralelo sin fuente:

$$
1 \cdot \frac{dv}{dt} = -\frac{v}{0.5} - i_L,
\qquad
\alpha = \frac{1}{2 \cdot 0.5 \cdot 1} = 1\,\text{s}^{-1},
\qquad
\omega_0 = \frac{1}{\sqrt{0.25 \cdot 1}} = 2\,\text{rad/s}
$$

*Solución.*
a) $v(0^+) = 4\,\text{V}$ y $dv/dt(0^+) = -4/0.5 - 0 = -8\,\text{V/s}$.

b) Valor final $v(\infty) = 0$.
Con $\alpha < \omega_0$ la respuesta es subamortiguada, con $\omega_d = \sqrt{4 - 1} = 1.732051\,\text{rad/s}$: $A = 4$ y $B = (-8 + 1 \cdot 4)/1.732051 = -2.309401$:

$$
v(t) = e^{-t}\left(4\cos 1.732t - 2.309\sin 1.732t\right)\,\text{V}, \quad t \ge 0
$$

*Verificación.*
Balance de energía: el capacitor guarda al principio $\tfrac{1}{2} \cdot 1 \cdot 4^2 = 8\,\text{J}$, y la integral numérica de $v^2/0.5$ entre 0 e $\infty$ da $8.000\,\text{J}$.
La simulación de la netlist de la caja da $v(0^+) = 4\,\text{V}$, $v(\infty) = 0$ y $\omega_d = 1.73205\,\text{rad/s}$.
