*Planteo.*
La batería se representa con su equivalente de Thevenin entre sus bornes $a$ y $b$: la fuente $V_{Th}$ en serie con $R_{Th}$.
La tensión de circuito abierto, 12 V, es $V_{Th}$, y la corriente de cortocircuito, 20 A, es $V_{Th}/R_{Th}$.
La bombilla es un resistor de 2 Ω conectado a los bornes, por el que circula $i$.

*Ecuaciones.*

$$
R_{Th} = \frac{v_{ca}}{i_{cc}} = \frac{12}{20},
\qquad
i = \frac{V_{Th}}{R_{Th} + 2},
\qquad
p = 2\,i^2
$$

*Solución.*
$R_{Th} = 0.6\,\Omega$, $i = 12/2.6 = 4.61538\,\text{A}$ y

$$
p = 2 \cdot 4.61538^2 = 42.6036\,\text{W}
$$

*Verificación.*
Con el equivalente de Norton (20 A en paralelo con 0.6 Ω), el divisor de corriente da $i = 20 \cdot 0.6/(0.6 + 2) = 4.61538\,\text{A}$.
Balance de potencia: la fuente entrega $12 \cdot 4.61538 = 55.3846\,\text{W}$, la resistencia interna absorbe $0.6 \cdot 4.61538^2 = 12.7811\,\text{W}$ y queda $42.6036\,\text{W}$ para la bombilla.
