*Planteo.*
En la figura 7.143, el polo común de la llave está unido al resistor de 3 Ω, que lleva al nodo $n$; de $n$ bajan el inductor de 0.1 H, con $i_o$ hacia abajo, y el resistor de 4 Ω.
El contacto $a$ lleva a la fuente de 12 V ($+$ arriba); el contacto $b$, al resistor de 5 Ω en serie con la fuente de 4 V, que tiene el $-$ arriba, hacia el resistor.
La llave estuvo en $a$ mucho tiempo y pasa a $b$ en $t = 0$; se pide $i_o(t)$.

*Ecuaciones.*
Antes, en cd, el inductor pone en cortocircuito al de 4 Ω y toma toda la corriente de la rama de 3 Ω:

$$
i_o(0) = \frac{12}{3}
$$

Después, la rama vale $-4\,\text{V}$ en serie con $5 + 3 = 8\,\Omega$; en cd el inductor vuelve a poner en cortocircuito al de 4 Ω, y con la fuente en cortocircuito ve $8 \parallel 4$:

$$
i_o(\infty) = \frac{-4}{8},
\qquad
R_{Th} = 8 \parallel 4 = 2.666667\,\Omega,
\qquad
\tau = \frac{0.1}{2.666667}
$$

La netlist de la caja simula la llave con dos interruptores complementarios que conmutan en $t = 1\,\text{ns}$ y mide $i_o$ con una fuente de 0 V en serie con el inductor.

*Solución.*

$$
i_o(0) = 4\,\text{A},
\qquad
i_o(\infty) = -0.5\,\text{A},
\qquad
\tau = 0.0375\,\text{s}
$$

$$
i_o(t) = -0.5 + 4.5e^{-26.67t}\,\text{A}, \quad t > 0
$$

La simulación da $i_o(1\,\mu\text{s}) = 3.99988\,\text{A}$, $i_o(0.01) = 2.94668\,\text{A}$, $i_o(0.04) = 1.04869\,\text{A}$, $i_o(0.75) = -0.5\,\text{A}$ y $\tau = 0.0375\,\text{s}$.

*Verificación.*
La expresión analítica da $i_o(0.01) = -0.5 + 4.5e^{-0.266667} = 2.946678\,\text{A}$ e $i_o(0.04) = -0.5 + 4.5e^{-1.066667} = 1.048692\,\text{A}$, que coinciden con la simulación.
