*Planteo.*
En la figura 13.106, la fuente $14\angle 0^\circ\,\text{V}$ ($+$ arriba) envía $\mathbf{I}_1$ por el resistor de 10 Ω al primario de un transformador ideal 3:1, con el punto arriba.
El secundario tiene el punto abajo; $\mathbf{I}_2$ sale por su borne superior hacia el resistor de 2 Ω, que cierra la malla.
Se piden $\mathbf{I}_1$ e $\mathbf{I}_2$.

*Ecuaciones.*
La relación 3:1 da $n = N_2/N_1 = 1/3$, y la carga reflejada al primario es $2/n^2 = 18\,\Omega$.
$\mathbf{I}_1$ entra por el punto del primario; $\mathbf{I}_2$ sale por el borne sin punto del secundario, es decir, entra al devanado por su punto: las dos corrientes entran por los puntos y $\mathbf{I}_2 = -\mathbf{I}_1/n$.

$$
\mathbf{I}_1 = \frac{14}{10 + 2/n^2},
\qquad
\mathbf{I}_2 = -\frac{\mathbf{I}_1}{n} = -3\,\mathbf{I}_1
$$

*Solución.*

$$
\mathbf{I}_1 = \frac{14}{10 + 18} = 0.5\angle 0^\circ\,\text{A},
\qquad
\mathbf{I}_2 = -1.5\,\text{A} = 1.5\angle 180^\circ\,\text{A}
$$

*Verificación.*
Tensiones: el primario tiene $14 - 10 \cdot 0.5 = 9\,\text{V}$ con el $+$ en su punto, y el secundario, $n \cdot 9 = 3\,\text{V}$ con el $+$ en el suyo (abajo); su borne superior queda $3\,\text{V}$ por debajo del inferior, y el resistor de 2 Ω, que une esos dos bornes y lleva $\mathbf{I}_2$ de izquierda a derecha, tiene $2 \cdot (-1.5) = -3\,\text{V}$, de acuerdo.
Balance de potencia: la fuente entrega $14 \cdot 0.5 = 7$ (en W si el fasor es eficaz), y los resistores absorben $10 \cdot 0.5^2 + 2 \cdot 1.5^2 = 2.5 + 4.5 = 7$.
La netlist de la caja simula el circuito y da las mismas corrientes.
