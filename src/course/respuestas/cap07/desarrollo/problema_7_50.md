*Planteo.*
En la figura 7.117, la fuente de 30 mA (flecha hacia arriba) se conecta en $t = 0$, por la llave, al nodo $a$; de $a$ baja $R_1 = 1\,\text{k}\Omega$, con $i_x$ hacia abajo, y sale $R_2 = 1\,\text{k}\Omega$ hacia el nodo $b$, del que bajan el capacitor $C = 0.25\,\text{mF}$ y $R_3 = 2\,\text{k}\Omega$.
Según la flecha, la llave se cierra en $t = 0$; antes la fuente queda abierta y el capacitor se supone descargado, como dice la nota.
Se pide $i_x$ para $t > 0$.

*Ecuaciones.*
En $t = 0^+$ el capacitor descargado es un cortocircuito: $R_2$ queda en paralelo con $R_1$, y el divisor de corriente da

$$
i_x(0^+) = 30 \cdot \frac{R_2}{R_1 + R_2} = 30 \cdot \frac{1}{2}\,\text{mA}
$$

En régimen el capacitor es un circuito abierto, y $R_1$ queda en paralelo con $R_2 + R_3 = 3\,\text{k}\Omega$:

$$
i_x(\infty) = 30 \cdot \frac{3}{1 + 3}\,\text{mA}
$$

Con la fuente de corriente abierta, el capacitor ve $R_3$ en paralelo con $R_1 + R_2$:

$$
R_{Th} = 2 \parallel 2 = 1\,\text{k}\Omega,
\qquad
\tau = 1000 \cdot 0.25 \times 10^{-3}
$$

*Solución.*

$$
i_x(0^+) = 15\,\text{mA},
\qquad
i_x(\infty) = 22.5\,\text{mA},
\qquad
\tau = 0.25\,\text{s}
$$

$$
i_x(t) = 22.5 + (15 - 22.5)e^{-4t} = 22.5 - 7.5e^{-4t}\,\text{mA}, \quad t > 0
$$

*Verificación.*
Por la tensión del capacitor: $v_C(0) = 0$, $v_C(\infty) = 7.5\,\text{mA} \cdot 2\,\text{k}\Omega = 15\,\text{V}$ y la misma $\tau$, así que $v_C = 15(1 - e^{-4t})\,\text{V}$.
La LCK en $a$, $30\,\text{mA} = v_a/R_1 + (v_a - v_C)/R_2$, da $v_a = (30 + v_C)/2\,\text{V}$ e $i_x = v_a/R_1 = 22.5 - 7.5e^{-4t}\,\text{mA}$.
La LCK en $b$ se cumple: $(v_a - v_C)/R_2 - v_C/R_3 = (7.5 + 7.5e^{-4t}) - (7.5 - 7.5e^{-4t}) = 15e^{-4t}\,\text{mA}$, igual a $C\,dv_C/dt = 0.25 \times 10^{-3} \cdot 60e^{-4t}\,\text{A}$.
