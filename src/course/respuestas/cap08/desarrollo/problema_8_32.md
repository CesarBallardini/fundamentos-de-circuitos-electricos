*Planteo.*
En la figura 8.80, dos nodos, $p$ a la izquierda y $q$ a la derecha, se unen por tres caminos: arriba, la fuente $2u(-t)$ A con la flecha de $p$ a $q$; en el medio, el inductor de 1 H y el capacitor de 0.04 F en serie (tensión $v$, $+$ del lado del inductor); abajo, el resistor de 4 Ω que baja desde $p$, la fuente $50u(t)$ V ($+$ a la izquierda) y el resistor de 2 Ω que sube hasta $q$.
Se pide $v(t)$ para $t > 0$.

*Ecuaciones.*
Para $t < 0$ la fuente de tensión vale cero y, en cd, el capacitor no conduce: los 2 A que llegan a $q$ vuelven a $p$ por el de 2 Ω y el de 4 Ω, y sin corriente en la rama del medio $v = v_p - v_q$:

$$
v(0^-) = -(2 \cdot 4 + 2 \cdot 2) = -12\,\text{V},
\qquad
i_L(0^-) = 0
$$

Para $t > 0$ la fuente de corriente vale cero (un circuito abierto) y queda un lazo serie: el inductor, el capacitor, el de 2 Ω, la fuente de 50 V y el de 4 Ω, con $R = 6\,\Omega$:

$$
\alpha = \frac{6}{2 \cdot 1} = 3\,\text{s}^{-1},
\qquad
\omega_0 = \frac{1}{\sqrt{1 \cdot 0.04}} = 5\,\text{rad/s}
$$

*Solución.*
Valores iniciales: $v(0^+) = -12\,\text{V}$ y $dv/dt(0^+) = i_L(0^+)/C = 0$.
Valor final: en cd no circula corriente y el capacitor toma la tensión de la fuente, con su $+$ del mismo lado: $v(\infty) = 50\,\text{V}$.
Con $\alpha < \omega_0$ la respuesta es subamortiguada, con $\omega_d = \sqrt{25 - 9} = 4\,\text{rad/s}$: $A = -12 - 50 = -62$ y $B = (0 + 3 \cdot (-62))/4 = -46.5$:

$$
v(t) = 50 - e^{-3t}\left(62\cos 4t + 46.5\sin 4t\right)\,\text{V}, \quad t > 0
$$

*Verificación.*
La LTK del lazo serie es $LC\,d^2v/dt^2 + RC\,dv/dt + v = 50$; en $t = 0.3\,\text{s}$, la expresión da $v = 23.245278$, $dv/dt = 146.83879$ y $d^2v/dt^2 = -212.164684$, y $0.04 \cdot (-212.164684) + 0.24 \cdot 146.83879 + 23.245278 = 50.000000$.
La simulación de la netlist de la caja da $v(0^+) = -12\,\text{V}$, $v(\infty) = 50\,\text{V}$ y $\omega_d = 4.00002\,\text{rad/s}$.
