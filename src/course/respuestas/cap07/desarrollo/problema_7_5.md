*Planteo.*
En la figura 7.85, la fuente de 24 V, el resistor de 2 Ω y la llave llegan al nodo superior, del que bajan dos ramas: el resistor de 5 Ω en serie con el capacitor de 1/3 F, y el resistor de 4 Ω, con $i$ hacia abajo.
La llave, cerrada desde mucho antes, se abre en $t = 0$; se pide $i(t)$ para $t > 0$.
Se llama $v_C$ a la tensión del capacitor, con el $+$ arriba.

*Ecuaciones.*
Para $t < 0$, en cd, el capacitor es un circuito abierto y por el de 5 Ω no circula corriente; la fuente ve 2 Ω en serie con 4 Ω y el nodo superior queda al valor del divisor, que es también $v_C$:

$$
v_C(0) = 24 \cdot \frac{4}{2 + 4}
$$

Para $t > 0$ la fuente queda desconectada, y el capacitor se descarga por el lazo de 5 Ω y 4 Ω en serie; la corriente del lazo sube por el de 5 Ω y baja por el de 4 Ω, que es $i$:

$$
\tau = (5 + 4)\cdot\frac{1}{3},
\qquad
i(t) = \frac{v_C(t)}{9}
$$

*Solución.*

$$
v_C(0) = 16\,\text{V},
\qquad
\tau = 3\,\text{s},
\qquad
i(0^+) = \frac{16}{9} = 1.7778\,\text{A}
$$

$$
i(t) = 1.778e^{-t/3}\,\text{A}, \quad t > 0
$$

La corriente del resistor de 4 Ω salta de $16/4 = 4\,\text{A}$ a 1.7778 A en $t = 0$, porque lo que se conserva es la tensión del capacitor y no esa corriente.

*Verificación.*
Energía: el capacitor guarda al principio $\tfrac{1}{2}\cdot\tfrac{1}{3}\cdot 16^2 = 42.667\,\text{J}$, y los 9 Ω disipan $\int_0^\infty 9\,i^2\,dt = 9 \cdot 1.7778^2 \cdot \tau/2 = 9 \cdot 3.16049 \cdot 1.5 = 42.667\,\text{J}$.
