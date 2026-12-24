*Planteo.*
En la figura 8.86, la línea superior une el nodo izquierdo $X$ con la fuente $2u(-t)$ A, cuya flecha va del cable derecho $R$ hacia $X$.
De $X$ bajan el capacitor de ⅓ F (por la izquierda, hasta la línea inferior $B$) y el inductor de ¾ H, con $i$ hacia abajo, hasta el nodo $M$.
De $M$ salen el resistor de 10 Ω hacia $R$ y el de 5 Ω hacia $B$; el otro resistor de 10 Ω une $B$ con $R$.
Se pide $i(t)$ para $t > 0$.

*Ecuaciones.*
Para $t < 0$, en cd, el capacitor no conduce y los 2 A bajan por el inductor, así que $i(0^-) = 2\,\text{A}$.
Desde $M$ vuelven a $R$ por dos caminos: el de 10 Ω directo y el de 5 Ω más 10 Ω; por el de 15 Ω pasa $2 \cdot 10/25 = 0.8\,\text{A}$, y con el inductor como un corto, el capacitor tiene la tensión del de 5 Ω:

$$
v_C(0^-) = v_M - v_B = 5 \cdot 0.8 = 4\,\text{V},
\qquad
i(0^-) = 2\,\text{A}
$$

Para $t > 0$ la fuente vale cero (un abierto) y queda un lazo serie: el inductor, entre $M$ y $B$ el de 5 Ω en paralelo con los dos de 10 Ω en serie ($5 \parallel 20 = 4\,\Omega$), y el capacitor:

$$
\frac{3}{4}\,\frac{di}{dt} = v_C - 4i,
\qquad
\frac{1}{3}\,\frac{dv_C}{dt} = -i
$$

$$
\alpha = \frac{4}{2 \cdot 0.75} = 2.666667\,\text{s}^{-1},
\qquad
\omega_0 = \frac{1}{\sqrt{0.75/3}} = 2\,\text{rad/s}
$$

*Solución.*
Valores iniciales: $i(0^+) = 2\,\text{A}$ y $di/dt(0^+) = (4 - 4 \cdot 2)/0.75 = -5.333333\,\text{A/s}$; valor final $i(\infty) = 0$.
Con $\alpha > \omega_0$ la respuesta es sobreamortiguada, con raíces $-2.666667 \pm \sqrt{7.111111 - 4} = -2.666667 \pm 1.763834$, es decir, $s_1 = -0.902832$ y $s_2 = -4.430501\,\text{s}^{-1}$:

$$
A + B = 2,
\qquad
s_1 A + s_2 B = -5.333333
\quad\Rightarrow\quad
A = B = 1
$$

$$
i(t) = e^{-0.9028t} + e^{-4.431t}\,\text{A}, \quad t > 0
$$

*Verificación.*
Balance de energía: en $t = 0$ el inductor guarda $\tfrac{1}{2} \cdot 0.75 \cdot 2^2 = 1.5\,\text{J}$ y el capacitor $\tfrac{1}{2} \cdot \tfrac{1}{3} \cdot 4^2 = 2.666667\,\text{J}$.
Los 4 Ω disipan $4\left(\frac{1}{2|s_1|} + \frac{2}{|s_1| + |s_2|} + \frac{1}{2|s_2|}\right) = 4\,(0.553813 + 0.375 + 0.112854) = 4.166667\,\text{J}$, la suma.
La simulación de la netlist de la caja da $i(0^+) = 2\,\text{A}$ e $i(\infty) = 0$.
