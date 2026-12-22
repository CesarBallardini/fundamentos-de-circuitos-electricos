*Planteo.*
En la figura 7.129, la fuente de 10 V tiene su terminal $+$ arriba, unido por el resistor de 6 Ω al nodo superior derecho $N$, y su terminal $-$ en el nodo $M$.
Entre $N$ y $M$ está el resistor de 3 Ω, con $v_o$ ($+$ arriba); de $M$ baja el resistor de 2 Ω a la línea inferior, y de $N$ baja el inductor de 4 H a la misma línea, que se toma como referencia.
La llave, entre $M$ y la línea inferior, está en paralelo con el de 2 Ω y, según la flecha, se cierra en $t = 0$.
Se pide $v_o(t)$ para $t > 0$.

*Ecuaciones.*
Para $t < 0$, en cd, el inductor une $N$ con la línea inferior; el camino de $N$ a $M$ por el inductor y el de 2 Ω queda en paralelo con el de 3 Ω, y la fuente ve $6 + 3 \parallel 2 = 7.2\,\Omega$:

$$
i_f = \frac{10}{7.2} = 1.388889\,\text{A},
\qquad
v_o = 1.2\,i_f,
\qquad
i_L(0) = \frac{v_o}{2}
$$

donde $i_L$ es la corriente del inductor de $N$ hacia la línea inferior.
Para $t > 0$, la llave une $M$ con la línea inferior; el inductor queda entre $N$ y $M$, en paralelo con el de 3 Ω, y ve el Thevenin

$$
V_{Th} = 10 \cdot \frac{3}{6 + 3} = 3.333333\,\text{V},
\qquad
R_{Th} = 6 \parallel 3 = 2\,\Omega
$$

Como $M$ está a 0 V, $v_o$ es la tensión del inductor: $v_o = L\,di_L/dt$.

*Solución.*
Antes: $v_o = 1.666667\,\text{V}$ e $i_L(0) = 0.833333\,\text{A}$.
Después:

$$
i_L(\infty) = \frac{3.333333}{2} = 1.666667\,\text{A},
\qquad
\tau = \frac{4}{2} = 2\,\text{s},
\qquad
i_L(t) = 1.666667 - 0.833333e^{-t/2}\,\text{A}
$$

$$
v_o(t) = 4 \cdot \frac{0.833333}{2}e^{-t/2} = 1.667e^{-t/2}\,\text{V}, \quad t > 0
$$

con $v_o(0^+) = 1.666667\,\text{V}$ y $v_o(\infty) = 0$.

*Verificación.*
En $t = 0^+$, por el Thevenin con $i_L = 0.833333\,\text{A}$: $v_o = 3.333333 - 2 \cdot 0.833333 = 1.666667\,\text{V}$, el mismo valor que $L\,di_L/dt$.
El valor de $v_o$ no salta en $t = 0$: antes de la maniobra ya valía $1.666667\,\text{V}$.
