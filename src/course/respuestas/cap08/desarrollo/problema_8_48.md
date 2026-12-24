*Planteo.*
En la figura 8.95, del nodo superior $T$ bajan a la línea inferior el resistor de 1 Ω y el capacitor de ¼ F (tensión $v$, $+$ arriba); el inductor de 1 H (corriente $i$, hacia abajo) une $T$ con el nodo $M$, del que bajan el resistor de 2 Ω con la fuente de 6 V ($+$ arriba) y la llave.
La flecha de la llave gira hacia el contacto: se cierra en $t = 0$ y pone $M$ en la referencia, con la rama de 6 V y 2 Ω en cortocircuito, aparte del resto.
Se piden $i(t)$ y $v(t)$ para $t > 0$.

*Ecuaciones.*
Para $t < 0$, en cd, el inductor une $T$ con $M$ y el capacitor no lleva corriente; la fuente empuja corriente hacia arriba por el de 2 Ω y el inductor, y hacia abajo por el de 1 Ω:

$$
-i(0^-) = \frac{6}{2 + 1} = 2\,\text{A},
\qquad
v(0^-) = 1 \cdot 2 = 2\,\text{V}
$$

Para $t > 0$ el de 1 Ω, el inductor y el capacitor quedan en paralelo entre $T$ y la referencia, sin fuente:

$$
\frac{v}{1} + \frac{1}{4}\,\frac{dv}{dt} + i = 0,
\qquad
v = 1 \cdot \frac{di}{dt}
$$

$$
\alpha = \frac{1}{2 \cdot 1 \cdot 0.25} = 2\,\text{s}^{-1},
\qquad
\omega_0 = \frac{1}{\sqrt{1 \cdot 0.25}} = 2\,\text{rad/s}
$$

*Solución.*
Con $\alpha = \omega_0$ la respuesta es críticamente amortiguada, de la forma $(A + Bt)e^{-2t}$, y los valores finales son nulos.
Para $i$: $i(0^+) = -2\,\text{A}$ y $di/dt(0^+) = v(0)/L = 2\,\text{A/s}$, así que $A = -2$ y $B = 2 + 2 \cdot (-2) = -2$.
Para $v$: $v(0^+) = 2\,\text{V}$ y $0.25\,dv/dt(0^+) = -2 - (-2) = 0$, así que $A = 2$ y $B = 0 + 2 \cdot 2 = 4$.

$$
i(t) = -(2 + 2t)e^{-2t}\,\text{A},
\qquad
v(t) = (2 + 4t)e^{-2t}\,\text{V}, \quad t > 0
$$

*Verificación.*
La derivada de $i$ es $-2e^{-2t} + 2(2 + 2t)e^{-2t} = (2 + 4t)e^{-2t}$, que es $v/L$.
Balance de energía: al cerrar, el inductor guarda $\tfrac{1}{2} \cdot 1 \cdot 2^2 = 2\,\text{J}$ y el capacitor $\tfrac{1}{2} \cdot 0.25 \cdot 2^2 = 0.5\,\text{J}$; el de 1 Ω disipa $\int_0^\infty (2 + 4t)^2e^{-4t}\,dt = 1 + 1 + 0.5 = 2.5\,\text{J}$, la suma.
La simulación de la netlist de la caja da $i(0^+) = -2\,\text{A}$ y $v(0^+) = 2\,\text{V}$.
