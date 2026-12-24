*Planteo.*
En la figura 8.107, la fuente $10u(t)$ V y el resistor $R = 3\,\Omega$ (tensión $v_R$, $+$ a la izquierda) llegan al nodo $a$, del que bajan el capacitor $C = 1/18$ F y el inductor $L = 2$ H.
Se pide $v_R(t)$ para $t > 0$; antes de $t = 0$ la fuente vale cero y todo está en reposo.

*Ecuaciones.*
Sea $v$ la tensión de $a$; entonces $v_R = 10 - v$.
La fuente con $R$ equivale a una fuente de Norton de $10/3\,\text{A}$ con 3 Ω, y queda un *RLC* en paralelo:

$$
\frac{10}{3} = \frac{v}{3} + \frac{1}{18}\,\frac{dv}{dt} + i_L,
\qquad
\alpha = \frac{1}{2 \cdot 3 \cdot \tfrac{1}{18}} = 3\,\text{s}^{-1},
\qquad
\omega_0 = \frac{1}{\sqrt{2 \cdot \tfrac{1}{18}}} = 3\,\text{rad/s}
$$

*Solución.*
Valores iniciales: $v(0^+) = 0$ e $i_L(0^+) = 0$, así que $\tfrac{1}{18}\,dv/dt(0^+) = 10/3$, es decir, $dv/dt(0^+) = 60\,\text{V/s}$; para $v_R$, $v_R(0^+) = 10\,\text{V}$ y $dv_R/dt(0^+) = -60\,\text{V/s}$.
Valores finales: en cd el inductor pone $a$ en la referencia, $v(\infty) = 0$ y $v_R(\infty) = 10\,\text{V}$.
Con $\alpha = \omega_0$ la respuesta es críticamente amortiguada, $v = (A + Bt)e^{-3t}$, con $A = 0$ y $B = 60$:

$$
v_R(t) = 10 - 60te^{-3t}\,\text{V}, \quad t > 0
$$

*Verificación.*
La corriente final del inductor es $i_L(\infty) = \tfrac{1}{2}\int_0^\infty 60te^{-3t}\,dt = \tfrac{1}{2} \cdot \tfrac{60}{9} = 3.333333\,\text{A}$, la de 10 V por 3 Ω.
La simulación de la netlist de la caja da $v_R(0^+) = 10.000\,\text{V}$ y $v_R(\infty) = 10\,\text{V}$.
