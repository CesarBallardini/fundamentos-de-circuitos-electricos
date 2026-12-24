*Planteo.*
En la figura 8.94, la fuente de 3 A (flecha hacia arriba) y el resistor de 5 Ω van del nodo izquierdo $a$ a la línea inferior; el resistor de 10 Ω une $a$ con el nodo derecho $b$, del que bajan el inductor de 1 H y el capacitor de 10 mF (tensión $v_o$, $+$ arriba).
Los extremos de la llave bajan en recto hasta $a$ y $b$ (los cruces son uniones), así que la llave está en paralelo con el de 10 Ω; su flecha gira hacia el contacto: se cierra en $t = 0$.
Se pide $v_o(t)$ para $t > 0$.

*Ecuaciones.*
Para $t < 0$, en cd, el inductor pone $b$ en la referencia: $v_o = 0$, y los 3 A se reparten entre el de 5 Ω y la rama del de 10 Ω con el inductor:

$$
v_o(0^-) = 0,
\qquad
i_L(0^-) = 3 \cdot \frac{5}{5 + 10} = 1\,\text{A}
$$

Para $t > 0$ la llave une $a$ con $b$ y queda un *RLC* en paralelo con la fuente de 3 A:

$$
3 = \frac{v_o}{5} + 0.01\,\frac{dv_o}{dt} + i_L,
\qquad
\alpha = \frac{1}{2 \cdot 5 \cdot 0.01} = 10\,\text{s}^{-1},
\qquad
\omega_0 = \frac{1}{\sqrt{1 \cdot 0.01}} = 10\,\text{rad/s}
$$

*Solución.*
Valores iniciales: $v_o(0^+) = 0$ y $0.01\,dv_o/dt(0^+) = 3 - 0 - 1$, es decir, $dv_o/dt(0^+) = 200\,\text{V/s}$.
Valor final: en cd el inductor es un corto, $v_o(\infty) = 0$.
Con $\alpha = \omega_0$ la respuesta es críticamente amortiguada, $v_o = (A + Bt)e^{-10t}$, con $A = 0$ y $B = 200$:

$$
v_o(t) = 200te^{-10t}\,\text{V}, \quad t > 0
$$

*Verificación.*
La corriente del inductor crece con la integral de $v_o$: $i_L(\infty) = 1 + \tfrac{1}{L}\int_0^\infty 200te^{-10t}\,dt = 1 + 200/100 = 3\,\text{A}$ (con $L = 1\,\text{H}$), toda la corriente de la fuente, como exige el régimen de cd.
La simulación de la netlist de la caja da $v_o(\infty) = 0$.
