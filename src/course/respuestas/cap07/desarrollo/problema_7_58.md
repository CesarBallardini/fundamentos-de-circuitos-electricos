*Planteo.*
Es el circuito del problema 7.17 (figura 7.97): la fuente $v(t)$ alimenta por el resistor de 1 Ω el nodo superior, terminal $+$ de $v_o(t)$, del que baja la rama del resistor de 3 Ω y el inductor de 1/4 H, con $i(t)$ hacia abajo.
Ahora $i(0) = 10\,\text{A}$ y $v(t) = 20u(t)\,\text{V}$; se pide $v_o(t)$ para $t > 0$.

*Ecuaciones.*
Para $t > 0$ la fuente vale 20 V.
En cd el inductor es un cortocircuito y la malla tiene $1 + 3\,\Omega$:

$$
i(\infty) = \frac{20}{1 + 3} = 5\,\text{A}
$$

Con la fuente en cortocircuito, el inductor ve $1 + 3 = 4\,\Omega$, así que $\tau = (1/4)/4\,\text{s}$.
La salida es la tensión de la fuente menos la caída en el de 1 Ω:

$$
v_o = 20 - 1 \cdot i
$$

*Solución.*

$$
\tau = 0.0625\,\text{s},
\qquad
i(t) = 5 + (10 - 5)e^{-16t} = 5 + 5e^{-16t}\,\text{A}
$$

$$
v_o(t) = 15 - 5e^{-16t}\,\text{V}, \quad t > 0
$$

con $v_o(0^+) = 20 - 10 = 10\,\text{V}$ y $v_o(\infty) = 20 - 5 = 15\,\text{V}$.

*Verificación.*
Por la rama del inductor, $v_o = 3i + L\,di/dt = 15 + 15e^{-16t} + \tfrac{1}{4}(-80e^{-16t}) = 15 - 5e^{-16t}\,\text{V}$, el mismo resultado.
