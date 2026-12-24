*Planteo.*
En la figura 10.85, la fuente $10\cos 4t\,\text{V}$ ($+$ arriba) llega al nodo $A$ por el resistor de 4 Ω; de $A$ baja el inductor de 1 H, con $i_o$ hacia abajo, y sale el resistor de 2 Ω hasta la fuente de 8 V de continua ($+$ arriba).
Se pide $i_o$ por superposición.

*Ecuaciones.*
Las fuentes tienen pulsaciones distintas (0 y 4 rad/s): cada una se resuelve por separado, con la otra anulada, y las respuestas se suman en el dominio del tiempo.
Continua (fuente de 10 cos 4t V en corto): el inductor es un cortocircuito, $A$ queda en la referencia y por los 4 Ω no circula corriente; los 8 V empujan por los 2 Ω hacia el inductor:

$$
i_o' = \frac{8}{2} = 4\,\text{A}
$$

Alterna, $\omega = 4\,\text{rad/s}$ (fuente de 8 V en corto): el inductor vale $j4\,\Omega$ y la LCK en $A$ es

$$
\frac{10 - \mathbf{V}_A}{4} = \frac{\mathbf{V}_A}{j4} + \frac{\mathbf{V}_A}{2}
$$

*Solución.*
$\mathbf{V}_A(0.25 - j0.25 + 0.5) = 2.5$, es decir, $\mathbf{V}_A = 2.5/(0.75 - j0.25) = 3 + j1\,\text{V}$, y

$$
\mathbf{I}_o'' = \frac{\mathbf{V}_A}{j4} = 0.25 - j0.75 = 0.790569\angle -71.5651^\circ\,\text{A}
$$

$$
i_o(t) = 4 + 0.7906\cos(4t - 71.57^\circ)\,\text{A}
$$

*Verificación.*
Thevenin para la parte de alterna: la fuente de 10 V con 4 Ω y los 2 Ω a la referencia equivalen a $10 \cdot 2/6 = 3.33333\,\text{V}$ con $4 \parallel 2 = 1.33333\,\Omega$, y $3.33333/(1.33333 + j4) = 0.25 - j0.75\,\text{A}$.
La netlist de la caja simula una copia del circuito por pulsación (la de continua con el inductor como un corto) y da 4 A y $0.25 - j0.75\,\text{A}$.
