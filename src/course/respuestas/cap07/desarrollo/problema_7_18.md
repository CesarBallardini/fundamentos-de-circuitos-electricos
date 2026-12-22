*Planteo.*
En la figura 7.98, el terminal $+$ de la fuente $v(t)$ llega a un nodo izquierdo; entre ese nodo y el nodo de salida están en paralelo el resistor de 2 Ω y el inductor de 0.4 H, con $i(t)$ hacia la derecha.
Del nodo de salida, que es el $+$ de $v_o(t)$, baja el resistor de 3 Ω.
Se pide $v_o(t)$ con $i(0) = 1\,\text{A}$ y $v(t) = 0$.

*Ecuaciones.*
Con $v = 0$, el nodo izquierdo queda unido a la línea inferior, y desde los terminales del inductor se ven el resistor de 2 Ω y el de 3 Ω en paralelo:

$$
\tau = \frac{L}{R_{eq}} = \frac{0.4}{2 \parallel 3},
\qquad
i(t) = i(0)\,e^{-t/\tau}
$$

LCK en el nodo de salida: llegan $i$ por el inductor y $(0 - v_o)/2$ por el de 2 Ω, y baja $v_o/3$:

$$
i - \frac{v_o}{2} = \frac{v_o}{3}
\quad\Rightarrow\quad
v_o = \frac{6}{5}\,i = 1.2\,i
$$

*Solución.*

$$
2 \parallel 3 = 1.2\,\Omega,
\qquad
\tau = \frac{1}{3}\,\text{s},
\qquad
i(t) = e^{-3t}\,\text{A},
\qquad
v_o(t) = 1.2e^{-3t}\,\text{V}, \quad t > 0
$$

*Verificación.*
La tensión del inductor, de izquierda a derecha, es $0 - v_o = -1.2e^{-3t}$, y debe ser $L\,di/dt = 0.4 \cdot (-3e^{-3t}) = -1.2e^{-3t}\,\text{V}$: coincide.
