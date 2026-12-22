*Planteo.*
La red es una escalera de seis resistores de 1 Ω: tres en el conductor superior, en serie, y tres verticales hacia el conductor inferior, uno después de cada resistor en serie; el último vertical cierra la escalera.
$R_\text{eq}$ es la resistencia vista desde los terminales de la izquierda.
Se reduce desde el extremo derecho, alternando serie y paralelo.

*Ecuaciones.*
Con $R \parallel R' = R R'/(R + R')$, de derecha a izquierda:

$$
R_3 = 1 + 1,
\qquad
R_2 = 1 + 1 \parallel R_3,
\qquad
R_\text{eq} = 1 + 1 \parallel R_2
$$

*Solución.*

$$
R_3 = 2\,\Omega,
\qquad
R_2 = 1 + \frac{1 \cdot 2}{1 + 2} = \frac{5}{3}\,\Omega,
\qquad
R_\text{eq} = 1 + \frac{1 \cdot 5/3}{1 + 5/3} = 1 + \frac{5}{8} = \frac{13}{8} = 1.625\,\Omega
$$

*Verificación.*
Se recorre la escalera hacia atrás suponiendo 1 A en el último resistor vertical: tiene 1 V, el último en serie lleva el mismo 1 A, y el nodo anterior queda a $1 + 1 = 2\,\text{V}$.
El vertical de ese nodo lleva 2 A, el segundo en serie $1 + 2 = 3\,\text{A}$, y el primer nodo queda a $2 + 3 = 5\,\text{V}$; su vertical lleva 5 A y el primero en serie $3 + 5 = 8\,\text{A}$.
La tensión de entrada es $5 + 8 = 13\,\text{V}$ con 8 A de entrada: $R_\text{eq} = 13/8\,\Omega$.
