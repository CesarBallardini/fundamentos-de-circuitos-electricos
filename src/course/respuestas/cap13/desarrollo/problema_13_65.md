*Planteo.*
En la figura 13.130, la fuente de 200 V eficaces ($+$ arriba) llega por un resistor de 10 Ω al nodo 1, borne superior del primario de un transformador ideal 1:2 con el punto del primario arriba y el del secundario abajo.
El borne superior de ese secundario (nodo 2) alimenta, por un resistor de 50 Ω, el nodo 3, borne superior del primario de un ideal 1:3 con los dos puntos arriba; su secundario (nodo 4) tiene una carga de 20 Ω.
Un resistor de 40 Ω une por arriba el nodo 1 con el nodo 4, y todos los devanados van a la línea inferior común.
Se pide la potencia promedio de la carga de 20 Ω.

*Ecuaciones.*
El resistor de 40 Ω une los dos extremos, así que no se puede reflejar: se resuelve por nodos con las relaciones de los dos transformadores.
Primero ($n = 2$, punto del secundario abajo): $\mathbf{V}_2 = -2\mathbf{V}_1$, y si $\mathbf{I}_a$ entra por el punto del primario, del secundario sale por arriba $-\mathbf{I}_a/2$.
Segundo ($n = 3$, puntos arriba): $\mathbf{V}_4 = 3\mathbf{V}_3$, y si $\mathbf{I}_b$ entra por el punto del primario, del secundario sale $\mathbf{I}_b/3$.

$$
\begin{aligned}
\frac{200 - \mathbf{V}_1}{10} &= \mathbf{I}_a + \frac{\mathbf{V}_1 - \mathbf{V}_4}{40},
&\qquad
-\frac{\mathbf{I}_a}{2} &= \frac{\mathbf{V}_2 - \mathbf{V}_3}{50} \\
\frac{\mathbf{V}_2 - \mathbf{V}_3}{50} &= \mathbf{I}_b,
&\qquad
\frac{\mathbf{I}_b}{3} + \frac{\mathbf{V}_1 - \mathbf{V}_4}{40} &= \frac{\mathbf{V}_4}{20}
\end{aligned}
$$

*Solución.*
El sistema, con $\mathbf{V}_2 = -2\mathbf{V}_1$ y $\mathbf{V}_4 = 3\mathbf{V}_3$, da $\mathbf{V}_1 = 98.4071\,\text{V}$, $\mathbf{V}_2 = -196.814\,\text{V}$, $\mathbf{V}_3 = 4.95575\,\text{V}$, $\mathbf{I}_a = 8.07080\,\text{A}$, $\mathbf{I}_b = -4.03540\,\text{A}$ y

$$
\mathbf{V}_4 = 14.8673\,\text{V},
\qquad
P_{20} = \frac{14.8673^2}{20} = 11.0518\,\text{W}
$$

*Verificación.*
Balance de potencia: la fuente lleva $(200 - 98.4071)/10 = 10.1593\,\text{A}$ y entrega $2031.86\,\text{W}$; los resistores disipan $1032.11 + 174.473 + 814.222 + 11.0518 = 2031.86\,\text{W}$ (10 Ω, 40 Ω con 2.08850 A, 50 Ω con 4.03540 A y 20 Ω).
Ninguno de los transformadores absorbe potencia: $\mathbf{V}_1\mathbf{I}_a = \mathbf{V}_2\,(-\mathbf{I}_a/2) = 794.224\,\text{W}$ y $\mathbf{V}_3\mathbf{I}_b = \mathbf{V}_4\,\mathbf{I}_b/3 = -19.9984\,\text{W}$.
La netlist de la caja simula el circuito y da la misma potencia.
