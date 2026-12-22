*Planteo.*
En la figura 7.92, la fuente de 12 V, la llave y el resistor de 3 Ω llegan al nodo superior, del que bajan el resistor de 4 Ω y el inductor de 2 H, con $i(t)$ hacia abajo.
La llave estuvo cerrada mucho tiempo y se abre en $t = 0$; se pide $i(t)$ para $t > 0$.

*Ecuaciones.*
Para $t < 0$, en cd, el inductor es un cortocircuito: pone en cortocircuito al de 4 Ω y toma toda la corriente de la fuente,

$$
i(0^-) = \frac{12}{3}
$$

La corriente del inductor no salta.
Para $t > 0$, el inductor se descarga solo en el de 4 Ω:

$$
\tau = \frac{L}{R} = \frac{2}{4},
\qquad
i(t) = i(0)\,e^{-t/\tau}
$$

*Solución.*

$$
i(0) = 4\,\text{A},
\qquad
\tau = 0.5\,\text{s},
\qquad
i(t) = 4e^{-2t}\,\text{A}, \quad t > 0
$$

*Verificación.*
En el lazo de 2 H y 4 Ω, $L\,di/dt + 4i = 2 \cdot (-8e^{-2t}) + 16e^{-2t} = 0$.
Energía: el inductor guarda al principio $\tfrac{1}{2} \cdot 2 \cdot 4^2 = 16\,\text{J}$, y el resistor disipa $\int_0^\infty 4 \cdot 16\,e^{-4t}\,dt = 16\,\text{J}$.
