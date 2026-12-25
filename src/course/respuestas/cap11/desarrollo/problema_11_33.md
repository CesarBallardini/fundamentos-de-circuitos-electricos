*Planteo.*
La señal de la figura 11.64 es un trapecio: sube de 0 a 5 A en 1 s, queda en 5 A hasta los 3 s, baja a 0 a los 4 s y queda en 0 hasta los 6 s; el período es $T = 6\,\text{s}$.
Se pide su valor eficaz.

*Ecuaciones.*
Los tramos son $i = 5t$ ($0 < t < 1$), $i = 5$ ($1 < t < 3$), $i = 20 - 5t$ ($3 < t < 4$) e $i = 0$ ($4 < t < 6$):

$$
I_{rms}^2 = \frac{1}{6}\left(\int_0^1 25t^2\,dt + \int_1^3 25\,dt + \int_3^4 (20 - 5t)^2\,dt\right)
$$

*Solución.*
Las dos rampas valen $25/3\,\text{A}^2\,\text{s}$ cada una, y el tramo constante $50\,\text{A}^2\,\text{s}$:

$$
I_{rms}^2 = \frac{50/3 + 50}{6} = \frac{100}{9} = 11.1111\,\text{A}^2,
\qquad
I_{rms} = \frac{10}{3} = 3.33333\,\text{A}
$$

*Verificación.*
Cada rampa entre 0 y 5 A tiene un cuadrado medio de $5^2/3$ sobre su segundo de duración, y el tramo plano $5^2$ sobre 2 s: $(25/3 + 25/3 + 50)/6 = 100/9\,\text{A}^2$, sin integrar polinomios.
El valor eficaz queda entre el medio de la onda, $(2.5 + 10 + 2.5)/6 = 2.5\,\text{A}$, y el pico de 5 A.
