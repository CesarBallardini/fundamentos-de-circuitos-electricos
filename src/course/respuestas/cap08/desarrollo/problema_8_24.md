*Planteo.*
En la figura 8.77, la fuente de 4 A (flecha hacia arriba) y el resistor de 20 Ω están en paralelo entre el nodo superior izquierdo, que es el contacto $A$ de la llave, y la línea inferior; el contacto $B$ lleva al capacitor de 10 mF, que baja a la línea inferior; el polo común lleva al nodo de la derecha, del que bajan el resistor de 10 Ω y el inductor de 0.25 H, con $i$ hacia abajo.
En $t = 0$ la llave pasa de $A$ a $B$ sin interrumpir la corriente del inductor; se pide $i(t)$ para $t > 0$.

*Ecuaciones.*
Para $t < 0$, en cd, el inductor pone el nodo de la derecha (y, por la llave, el de la fuente) en la referencia: el de 20 Ω y el de 10 Ω no llevan corriente y los 4 A pasan por el inductor:

$$
i(0^-) = 4\,\text{A}
$$

El capacitor estaba desconectado y se toma descargado, $v(0) = 0$.
Para $t > 0$ el capacitor, el de 10 Ω y el inductor forman un *RLC* en paralelo sin fuente, con tensión común $v = 0.25\,di/dt$:

$$
\alpha = \frac{1}{2 \cdot 10 \cdot 0.01} = 5\,\text{s}^{-1},
\qquad
\omega_0 = \frac{1}{\sqrt{0.25 \cdot 0.01}} = 20\,\text{rad/s}
$$

*Solución.*
Valores iniciales: $i(0^+) = 4\,\text{A}$ y $di/dt(0^+) = v(0^+)/L = 0$; valor final $i(\infty) = 0$.
Con $\alpha < \omega_0$ la respuesta es subamortiguada, con $\omega_d = \sqrt{400 - 25} = 19.364917\,\text{rad/s}$: $A = 4$ y $B = (0 + 5 \cdot 4)/19.364917 = 1.032796$:

$$
i(t) = e^{-5t}\left(4\cos 19.36t + 1.033\sin 19.36t\right)\,\text{A}, \quad t > 0
$$

*Verificación.*
Balance de energía: el inductor guarda al principio $\tfrac{1}{2} \cdot 0.25 \cdot 4^2 = 2\,\text{J}$, y la integración numérica de $v^2/10$, con $v = 0.25\,di/dt$, da 2.000 J disipados en el de 10 Ω.
La simulación de la netlist de la caja da $i(0^+) = 4\,\text{A}$, $i(\infty) = 0$ y $\omega_d = 19.3649\,\text{rad/s}$.
