*Planteo.*
La corriente de la figura 11.60 es triangular, de $\pm 10\,\text{A}$ y período $T = 20\,\text{s}$: sube de 0 a 10 A en los primeros 5 s, baja a $-10\,\text{A}$ a los 15 s y vuelve a 0 a los 20 s.
Se piden su valor eficaz y la potencia promedio de un resistor de 12 Ω recorrido por ella.

*Ecuaciones.*
Los tres tramos son rectas de pendiente $\pm 2\,\text{A/s}$: $i = 2t$ ($0 < t < 5$), $i = 20 - 2t$ ($5 < t < 15$) e $i = 2t - 40$ ($15 < t < 20$).

$$
I_{rms}^2 = \frac{1}{20}\left(\int_0^5 4t^2\,dt + \int_5^{15} (20 - 2t)^2\,dt + \int_{15}^{20} (2t - 40)^2\,dt\right),
\qquad
P = I_{rms}^2 R
$$

*Solución.*
Las tres integrales valen $500/3$, $1000/3$ y $500/3\,\text{A}^2\,\text{s}$:

$$
I_{rms}^2 = \frac{2000/3}{20} = 33.3333\,\text{A}^2,
\qquad
I_{rms} = \frac{10}{\sqrt{3}} = 5.7735\,\text{A}
$$

$$
P = 33.3333 \cdot 12 = 400\,\text{W}
$$

*Verificación.*
Por simetría, cada cuarto de período es una rampa entre 0 y $\pm 10\,\text{A}$, y $i^2$ tiene en todos el mismo promedio, $10^2/3$: el valor eficaz de una onda triangular es $I_p/\sqrt{3}$.
La potencia también resulta de promediar $12i^2$: $12 \cdot (2000/3)/20 = 400\,\text{W}$.
