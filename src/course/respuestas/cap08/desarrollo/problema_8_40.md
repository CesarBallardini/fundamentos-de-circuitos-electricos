*Planteo.*
En la figura 8.88, el cable izquierdo $p$ y el derecho $q$ se unen por el resistor de 6 Ω y por la fuente de 4 A, cuya flecha va de $q$ a $p$.
De $p$ sale el inductor de 2 H, con $i$ hacia la derecha, hasta el polo común de la llave.
El contacto $a$ lleva por el resistor de 2 Ω a $q$; el contacto $b$, por el capacitor de 0.02 F, el resistor de 14 Ω y la fuente de 12 V ($+$ arriba), también a $q$.
En $t = 0$ la llave pasa de $a$ a $b$; se pide $i(t)$ para $t > 0$.

*Ecuaciones.*
Para $t < 0$, en cd, el inductor es un corto: los 4 A que llegan a $p$ se reparten entre el de 6 Ω y la rama del inductor con el de 2 Ω:

$$
i(0^-) = 4 \cdot \frac{6}{6 + 2} = 3\,\text{A}
$$

El capacitor estaba desconectado en $b$ y se toma descargado, $v_C(0) = 0$.
Para $t > 0$, la fuente de 4 A con el de 6 Ω equivale a 24 V ($+$ en $p$) en serie con 6 Ω; la LTK del lazo serie, con $R = 6 + 14 = 20\,\Omega$, es

$$
2\,\frac{di}{dt} + 20i + v_C = 24 - 12 = 12,
\qquad
0.02\,\frac{dv_C}{dt} = i
$$

$$
\alpha = \frac{20}{2 \cdot 2} = 5\,\text{s}^{-1},
\qquad
\omega_0 = \frac{1}{\sqrt{2 \cdot 0.02}} = 5\,\text{rad/s}
$$

*Solución.*
Valores iniciales: $i(0^+) = 3\,\text{A}$ y $di/dt(0^+) = (12 - 20 \cdot 3 - 0)/2 = -24\,\text{A/s}$; valor final $i(\infty) = 0$, porque el capacitor corta la corriente continua.
Con $\alpha = \omega_0$ la respuesta es críticamente amortiguada, $i = (A + Bt)e^{-5t}$, con $A = 3$ y $B - 5A = -24$, es decir, $B = -9$:

$$
i(t) = (3 - 9t)e^{-5t}\,\text{A}, \quad t > 0
$$

*Verificación.*
La carga que recibe el capacitor da su tensión final: $v_C(\infty) = 50\int_0^\infty (3 - 9t)e^{-5t}\,dt = 50\left(\tfrac{3}{5} - \tfrac{9}{25}\right) = 12\,\text{V}$, el valor que exige la LTK en cd ($v_C = 24 - 12$ con $i = 0$).
La simulación de la netlist de la caja da $i(0^+) = 3\,\text{A}$.
