*Planteo.*
En la figura 8.74, tres ramas unen el nodo izquierdo $p$ con el derecho $q$: arriba, el inductor de ½ H y el resistor de 2 Ω, con $i$ hacia la derecha; en el medio, la fuente de 12 V ($+$ hacia $p$) con la llave; abajo, el capacitor de ¼ F.
La llave, cerrada mucho tiempo, se abre en $t = 0$; se pide $i(t)$ para $t > 0$.

*Ecuaciones.*
Para $t < 0$, la fuente fija $v_p - v_q = 12\,\text{V}$: el capacitor tiene esa tensión ($+$ en $p$), y en cd el inductor es un corto, así que

$$
v_C(0^-) = 12\,\text{V},
\qquad
i(0^-) = \frac{12}{2} = 6\,\text{A}
$$

Para $t > 0$ queda un lazo serie: $i$ va de $p$ a $q$ por arriba y vuelve de $q$ a $p$ por el capacitor, que entonces se descarga:

$$
\frac{1}{2}\,\frac{di}{dt} = v_C - 2i,
\qquad
\frac{1}{4}\,\frac{dv_C}{dt} = -i
$$

$$
\alpha = \frac{2}{2 \cdot 0.5} = 2\,\text{s}^{-1},
\qquad
\omega_0 = \frac{1}{\sqrt{0.5 \cdot 0.25}} = 2.828427\,\text{rad/s}
$$

*Solución.*
Valores iniciales: $i(0^+) = 6\,\text{A}$ y $di/dt(0^+) = (12 - 2 \cdot 6)/0.5 = 0$; valor final $i(\infty) = 0$.
Con $\alpha < \omega_0$ la respuesta es subamortiguada, con $\omega_d = \sqrt{8 - 4} = 2\,\text{rad/s}$: $A = 6$ y $B = (0 + 2 \cdot 6)/2 = 6$:

$$
i(t) = e^{-2t}\left(6\cos 2t + 6\sin 2t\right)\,\text{A}, \quad t > 0
$$

*Verificación.*
Balance de energía: al abrir, el inductor guarda $\tfrac{1}{2} \cdot 0.5 \cdot 6^2 = 9\,\text{J}$ y el capacitor $\tfrac{1}{2} \cdot 0.25 \cdot 12^2 = 18\,\text{J}$.
El de 2 Ω disipa $2 \cdot 36\int_0^\infty e^{-4t}(1 + \sin 4t)\,dt = 72\left(\tfrac{1}{4} + \tfrac{4}{32}\right) = 27\,\text{J}$, la suma.
La simulación de la netlist de la caja da $i(0^+) = 6\,\text{A}$, $i(\infty) = 0$ y $\omega_d = 2.00002\,\text{rad/s}$.
