*Planteo.*
En la figura 7.103, el resistor de 1 Ω, con $v_x$ ($+$ arriba), está a la izquierda; el de 3 Ω lo une por arriba con el nodo central, del que bajan el inductor de 1/3 H y el resistor de 2 Ω, con $v_o$ ($+$ arriba).
Se piden $v_o$ y $v_x$ para $t > 0$, dado $v_o(0) = 2\,\text{V}$.

*Ecuaciones.*
Desde los terminales del inductor se ven el resistor de 2 Ω y la rama de 3 Ω y 1 Ω en serie, en paralelo:

$$
R_{eq} = \frac{2 \cdot (3 + 1)}{2 + 3 + 1},
\qquad
\tau = \frac{L}{R_{eq}}
$$

Todas las tensiones y corrientes del circuito sin fuente decaen con la misma exponencial, así que $v_o(t) = v_o(0)\,e^{-t/\tau}$.
La rama de la izquierda es un divisor de $v_o$:

$$
v_x = v_o \cdot \frac{1}{3 + 1}
$$

*Solución.*

$$
R_{eq} = \frac{4}{3}\,\Omega,
\qquad
\tau = \frac{1/3}{4/3} = 0.25\,\text{s}
$$

$$
v_o(t) = 2e^{-4t}\,\text{V},
\qquad
v_x(t) = 0.5e^{-4t}\,\text{V}, \quad t > 0
$$

*Verificación.*
La corriente que baja por el inductor es la que no toman los resistores: $i_L = -(v_o/2 + v_o/4) = -0.75v_o = -1.5e^{-4t}\,\text{A}$.
Entonces $L\,di_L/dt = \tfrac{1}{3} \cdot 6e^{-4t} = 2e^{-4t}\,\text{V}$, que es $v_o$, como exige el inductor.
