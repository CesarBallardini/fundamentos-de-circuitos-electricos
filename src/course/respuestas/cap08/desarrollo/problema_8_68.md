*Planteo.*
En la figura 8.113, la fuente $v_s = u(t)$ V, el resistor de 2 Ω, el inductor de 1 H y el capacitor de 1 F (tensión $v$, $+$ arriba) forman un lazo en serie.
Se pide $v(t)$ para $0 < t < 6\,\text{s}$; el libro pide *PSpice*, aquí se usa ngspice, y la respuesta se obtiene también en forma analítica.

*Ecuaciones.*
Antes de $t = 0$ la fuente vale cero y todo está en reposo.
Para $t > 0$ la LTK del lazo, con $i = C\,dv/dt$, es

$$
LC\,\frac{d^2v}{dt^2} + RC\,\frac{dv}{dt} + v = 1,
\qquad
\alpha = \frac{2}{2 \cdot 1} = 1\,\text{s}^{-1},
\qquad
\omega_0 = \frac{1}{\sqrt{1 \cdot 1}} = 1\,\text{rad/s}
$$

*Solución.*
Valores iniciales: $v(0^+) = 0$ y $dv/dt(0^+) = i(0^+)/C = 0$; valor final $v(\infty) = 1\,\text{V}$.
Con $\alpha = \omega_0$ la respuesta es críticamente amortiguada, $v = 1 + (A + Bt)e^{-t}$, con $A = -1$ y $B = 0 + 1 \cdot (-1) = -1$:

$$
v(t) = 1 - (1 + t)e^{-t}\,\text{V}, \quad t > 0
$$

Al final del intervalo, $v(6\,\text{s}) = 1 - 7e^{-6} = 0.982649\,\text{V}$.

*Verificación.*
La derivada es $dv/dt = te^{-t}$ y la segunda, $(1 - t)e^{-t}$; en la LTK, $(1 - t)e^{-t} + 2te^{-t} + 1 - (1 + t)e^{-t} = 1$ para todo $t$.
La simulación de la netlist de la caja da $v(\infty) = 1\,\text{V}$ y $v(6\,\text{s}) = 0.982649\,\text{V}$.
