*Planteo.*
En la figura 13.118, la fuente de corriente $4\angle 0^\circ\,\text{A}$ eficaces, en paralelo con un resistor de 5 Ω, alimenta por un resistor de 3 Ω el primario de un transformador ideal $1:n$ (puntos arriba), cuyo secundario tiene una carga de 200 Ω.
Se piden a) la $n$ que da la máxima potencia a la carga de 200 Ω y b) la potencia en esa carga con $n = 10$.

*Ecuaciones.*
El lado primario se reduce a su equivalente de Thevenin: la fuente de corriente con los 5 Ω equivale a $4 \cdot 5 = 20\,\text{V}$ en serie con 5 Ω, y con los 3 Ω queda $\mathbf{V}_{Th} = 20\,\text{V}$, $R_{Th} = 8\,\Omega$.
La carga se ve desde el primario como $200/n^2$; la potencia es máxima cuando iguala a $R_{Th}$:

$$
\frac{200}{n^2} = 8,
\qquad
P_{máx} = \frac{V_{Th}^2}{4R_{Th}},
\qquad
P(n) = \left(\frac{V_{Th}}{R_{Th} + 200/n^2}\right)^2 \frac{200}{n^2}
$$

*Solución.*
a)

$$
n^2 = \frac{200}{8} = 25,
\qquad
n = 5,
\qquad
P_{máx} = \frac{20^2}{4 \cdot 8} = 12.5\,\text{W}
$$

b) Con $n = 10$ la carga reflejada es $200/100 = 2\,\Omega$, la corriente del primario $20/(8 + 2) = 2\,\text{A}$ y

$$
P = 2^2 \cdot 2 = 8\,\text{W}
$$

*Verificación.*
Sin Thevenin, por divisor de corriente: con $n = 5$, la rama de $3 + 8 = 11\,\Omega$ queda en paralelo con los 5 Ω y lleva $4 \cdot 5/16 = 1.25\,\text{A}$, y la carga recibe $1.25^2 \cdot 8 = 12.5\,\text{W}$.
Balance para ese caso: la fuente, con $5 \cdot (4 - 1.25) = 13.75\,\text{V}$, entrega $13.75 \cdot 4 = 55\,\text{W}$, y $5 \cdot 2.75^2 + 3 \cdot 1.25^2 + 12.5 = 37.8125 + 4.6875 + 12.5 = 55\,\text{W}$.
Con $n = 10$, la rama de $3 + 2 = 5\,\Omega$ lleva la mitad, 2 A, y la carga $2^2 \cdot 2 = 8\,\text{W}$, menos que el máximo.
La netlist de la caja simula los dos casos y da las mismas potencias.
