*Planteo.*
En la figura 7.97, la fuente $v(t)$ alimenta por el resistor de 1 Ω el nodo superior, que es el terminal $+$ de la salida $v_o(t)$; de ese nodo baja la rama del resistor de 3 Ω y el inductor de 1/4 H, con $i(t)$ hacia abajo.
Se pide $v_o(t)$ con $i(0) = 2\,\text{A}$ y $v(t) = 0$.

*Ecuaciones.*
Con $v = 0$, la fuente es un cortocircuito y el inductor ve los resistores de 3 Ω y 1 Ω en serie:

$$
\tau = \frac{L}{R} = \frac{1/4}{3 + 1},
\qquad
i(t) = i(0)\,e^{-t/\tau}
$$

La corriente $i$ baja por la rama, vuelve por la fuente y entra al nodo superior por el resistor de 1 Ω; por eso el nodo queda por debajo de la fuente:

$$
v_o = 0 - 1 \cdot i
$$

*Solución.*

$$
\tau = \frac{1}{16} = 0.0625\,\text{s},
\qquad
i(t) = 2e^{-16t}\,\text{A},
\qquad
v_o(t) = -2e^{-16t}\,\text{V}, \quad t > 0
$$

*Verificación.*
Por la rama del inductor, $v_o = 3i + L\,di/dt = 6e^{-16t} + \tfrac{1}{4}(-32e^{-16t}) = -2e^{-16t}\,\text{V}$, el mismo resultado.
