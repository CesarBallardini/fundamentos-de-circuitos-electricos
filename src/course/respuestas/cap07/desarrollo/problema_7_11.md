*Planteo.*
En la figura 7.91, la fuente de 24 V, el resistor de 3 Ω y la llave llegan a un nodo $a$, del que bajan el resistor de 4 Ω y la rama formada por el inductor de 4 H y el resistor de 8 Ω en serie, recorrida por $i_o$ hacia abajo.
La llave estuvo cerrada mucho tiempo y se abre en $t = 0$; se pide $i_o$ para $t > 0$.
La corriente $i_o$ es la del inductor, así que no salta en $t = 0$.

*Ecuaciones.*
Para $t < 0$, en cd, el inductor es un cortocircuito y el nodo $a$ ve 4 Ω en paralelo con 8 Ω, es decir, $8/3\,\Omega$:

$$
v_a = 24 \cdot \frac{8/3}{3 + 8/3},
\qquad
i_o(0) = \frac{v_a}{8}
$$

Para $t > 0$ la fuente queda desconectada y el inductor se descarga por el lazo de 8 Ω y 4 Ω:

$$
\tau = \frac{L}{R} = \frac{4}{4 + 8},
\qquad
i_o(t) = i_o(0)\,e^{-t/\tau}
$$

*Solución.*

$$
v_a = \frac{192}{17} = 11.2941\,\text{V},
\qquad
i_o(0) = \frac{24}{17} = 1.41176\,\text{A},
\qquad
\tau = \frac{1}{3}\,\text{s}
$$

$$
i_o(t) = 1.412e^{-3t}\,\text{A}, \quad t > 0
$$

*Verificación.*
LTK en el lazo para $t > 0$: $L\,di_o/dt + 12\,i_o = 4 \cdot (-3) \cdot 1.41176\,e^{-3t} + 12 \cdot 1.41176\,e^{-3t} = 0$.
Energía: el inductor guarda al principio $\tfrac{1}{2} \cdot 4 \cdot 1.41176^2 = 3.98616\,\text{J}$, y los 12 Ω disipan $\int_0^\infty 12 \cdot 1.41176^2\,e^{-6t}\,dt = 12 \cdot 1.99308/6 = 3.98616\,\text{J}$.
