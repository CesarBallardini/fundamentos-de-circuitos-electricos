*Planteo.*
En la figura 8.72, la fuente de 20 V, el resistor de 5 Ω y la llave llegan al nodo superior $a$, del que bajan a la línea inferior el resistor de 1 Ω, el inductor de 0.25 H y el capacitor de 1 F (tensión $v$, $+$ arriba).
La flecha de la llave se aleja del contacto: la llave se abre en $t = 0$.
Se pide la tensión del capacitor para $t > 0$, con régimen estable en $t = 0^-$.

*Ecuaciones.*
Para $t < 0$, en cd, el inductor pone $a$ en la referencia: $v = 0$, y toda la corriente de la fuente pasa por él:

$$
v(0^-) = 0,
\qquad
i_L(0^-) = \frac{20}{5} = 4\,\text{A}
$$

Para $t > 0$ queda un *RLC* en paralelo sin fuente; la LCK en $a$ es

$$
1 \cdot \frac{dv}{dt} = -\frac{v}{1} - i_L,
\qquad
\alpha = \frac{1}{2RC} = 0.5\,\text{s}^{-1},
\qquad
\omega_0 = \frac{1}{\sqrt{0.25 \cdot 1}} = 2\,\text{rad/s}
$$

*Solución.*
Valores iniciales: $v(0^+) = 0$ y $dv/dt(0^+) = -4\,\text{V/s}$; valor final $v(\infty) = 0$.
Con $\alpha < \omega_0$ la respuesta es subamortiguada, con $\omega_d = \sqrt{4 - 0.25} = 1.936492\,\text{rad/s}$: $v = e^{-0.5t}(A\cos\omega_d t + B\sin\omega_d t)$, con $A = 0$ y $\omega_d B = -4$:

$$
B = -\frac{4}{1.936492} = -2.065591,
\qquad
v(t) = -2.066e^{-0.5t}\sin 1.936t\,\text{V}, \quad t > 0
$$

*Verificación.*
Balance de energía: el inductor guarda al principio $\tfrac{1}{2} \cdot 0.25 \cdot 4^2 = 2\,\text{J}$, y el de 1 Ω disipa $\int_0^\infty v^2\,dt = B^2\,\dfrac{2\omega_d^2}{1 \cdot (1 + 4\omega_d^2)} = 4.266667 \cdot \dfrac{7.5}{16} = 2\,\text{J}$.
La simulación de la netlist de la caja da $v(\infty) = 0$ y $\omega_d = 1.93645\,\text{rad/s}$.
