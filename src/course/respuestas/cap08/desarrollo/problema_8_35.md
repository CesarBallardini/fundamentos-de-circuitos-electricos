*Planteo.*
En la figura 8.83, la llave tiene dos contactos: el de la fuente de 8 V y el de la fuente de 12 V (ambas con el $+$ arriba y el $-$ en la línea inferior).
El polo común lleva al resistor de 2 Ω y al capacitor de ⅕ F (tensión $v$, $+$ arriba), y el inductor de 1 H cierra el lazo por la línea inferior.
Según la flecha, la llave pasa del contacto de 8 V al de 12 V en $t = 0$; se pide $v(t)$ para $t > 0$.

*Ecuaciones.*
Para $t < 0$, en cd, el capacitor toma la tensión de la fuente de 8 V y no hay corriente:

$$
v(0^-) = 8\,\text{V},
\qquad
i(0^-) = 0
$$

Para $t > 0$ es un *RLC* en serie con la fuente de 12 V:

$$
\alpha = \frac{2}{2 \cdot 1} = 1\,\text{s}^{-1},
\qquad
\omega_0 = \frac{1}{\sqrt{1 \cdot 0.2}} = 2.236068\,\text{rad/s}
$$

*Solución.*
Valores iniciales: $v(0^+) = 8\,\text{V}$ y $dv/dt(0^+) = i(0^+)/C = 0$; valor final $v(\infty) = 12\,\text{V}$.
Con $\alpha < \omega_0$ la respuesta es subamortiguada, con $\omega_d = \sqrt{5 - 1} = 2\,\text{rad/s}$: $A = 8 - 12 = -4$ y $B = (0 + 1 \cdot (-4))/2 = -2$:

$$
v(t) = 12 - e^{-t}\left(4\cos 2t + 2\sin 2t\right)\,\text{V}, \quad t > 0
$$

*Verificación.*
La LTK del lazo es $LC\,d^2v/dt^2 + RC\,dv/dt + v = 12$; en $t = 0.5\,\text{s}$ la expresión da $v = 9.668404$, $dv/dt = 5.10378$ y $d^2v/dt^2 = 1.450419$, y $0.2 \cdot 1.450419 + 0.4 \cdot 5.10378 + 9.668404 = 12.000000$.
La simulación de la netlist de la caja da $v(0^+) = 8\,\text{V}$, $v(\infty) = 12\,\text{V}$ y $\omega_d = 2\,\text{rad/s}$.
