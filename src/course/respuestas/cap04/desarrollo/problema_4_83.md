*Planteo.*
Las mediciones en los dos terminales de la red resistiva dan dos puntos de su recta $v = V_{Th} - R_{Th}\,i$: 12 V con 0 A (circuito abierto) y 0 V con 1.5 A (cortocircuito).
No se conocen los elementos de la red; el equivalente sale sólo de esos dos puntos.

*Ecuaciones.*

$$
V_{Th} = v_{ca},
\qquad
R_{Th} = \frac{v_{ca}}{i_{cc}}
$$

*Solución.*

$$
V_{Th} = 12\,\text{V},
\qquad
R_{Th} = \frac{12}{1.5} = 8\,\Omega
$$

*Verificación.*
La recta $v = 12 - 8i$ pasa por los dos puntos medidos: con $i = 0$ da 12 V y con $i = 1.5\,\text{A}$ da 0 V.
El equivalente de Norton correspondiente, 1.5 A en paralelo con 8 Ω, da a circuito abierto $1.5 \cdot 8 = 12\,\text{V}$, la tensión medida.
