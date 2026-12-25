*Planteo.*
En la figura 13.117, la fuente $120\angle 0^\circ\,\text{V}$ eficaces ($+$ arriba) alimenta, por un resistor de 40 Ω, el primario de un transformador ideal $1:n$ con los dos puntos arriba, cuyo secundario tiene una carga de 10 Ω.
Se piden la razón de vueltas $n$ que da la máxima transferencia de potencia promedio a la carga y esa potencia máxima.

*Ecuaciones.*
Vista desde el primario, la carga es $10/n^2$; la fuente y su resistor de 40 Ω forman el equivalente de Thevenin del lado primario.
La potencia en la carga es máxima cuando la resistencia reflejada iguala a la de la fuente, y entonces vale $V^2/(4R)$:

$$
\frac{10}{n^2} = 40,
\qquad
P_{máx} = \frac{V^2}{4 \cdot 40}
$$

*Solución.*

$$
n^2 = \frac{10}{40} = 0.25,
\qquad
n = 0.5,
\qquad
P_{máx} = \frac{120^2}{160} = 90\,\text{W}
$$

El transformador es reductor 2:1.

*Verificación.*
Con $n = 0.5$, la corriente del primario es $120/(40 + 40) = 1.5\,\text{A}$, la del secundario $1.5/0.5 = 3\,\text{A}$, y la carga recibe $3^2 \cdot 10 = 90\,\text{W}$, la mitad de los $180\,\text{W}$ que entrega la fuente.
Las razones vecinas dan menos: con $n = 0.4$ la reflejada es $62.5\,\Omega$ y la carga recibe $85.6633\,\text{W}$; con $n = 0.6$, $27.7778\,\Omega$ y $87.0734\,\text{W}$.
La netlist de la caja simula el circuito con $n = 0.5$ y da la misma potencia.
