*Planteo.*
Un resistor de 10 Ω tiene aplicada la tensión $v(t) = 5 + 3\cos(t + 10^\circ) + \cos(2t + 30^\circ)\,\text{V}$, con amplitudes de pico.
Se piden el valor eficaz de la tensión y la potencia promedio del resistor.

*Ecuaciones.*
Las tres componentes tienen pulsaciones distintas (0, 1 y 2 rad/s), así que los productos cruzados de $v^2$ promedian cero:

$$
V_{rms}^2 = V_0^2 + \frac{V_{m1}^2}{2} + \frac{V_{m2}^2}{2},
\qquad
P = \frac{V_{rms}^2}{R}
$$

*Solución.*

$$
V_{rms}^2 = 25 + \frac{9}{2} + \frac{1}{2} = 30\,\text{V}^2,
\qquad
V_{rms} = \sqrt{30} = 5.47723\,\text{V}
$$

$$
P = \frac{30}{10} = 3\,\text{W}
$$

*Verificación.*
Superposición de potencias, válida porque las pulsaciones son distintas: la componente continua entrega $5^2/10 = 2.5\,\text{W}$, la de 1 rad/s $\tfrac{1}{2} \cdot 3^2/10 = 0.45\,\text{W}$ y la de 2 rad/s $\tfrac{1}{2} \cdot 1^2/10 = 0.05\,\text{W}$; en total, 3 W.
