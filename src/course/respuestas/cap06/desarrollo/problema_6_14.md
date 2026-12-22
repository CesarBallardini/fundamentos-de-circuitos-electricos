*Planteo.*
Entre los terminales $a$ y $b$ hay dos ramas en paralelo: una con capacitores de 20 pF y 60 pF en serie, y otra con capacitores de 30 pF y 70 pF en serie.
Se pide la capacitancia equivalente $C_{eq}$.

*Ecuaciones.*
Los capacitores en serie se combinan como los resistores en paralelo, y los capacitores en paralelo se suman:

$$
C_{serie} = \frac{C_1 C_2}{C_1 + C_2}, \qquad C_{paralelo} = C_1 + C_2
$$

*Solución.*

$$
\frac{20 \cdot 60}{20 + 60} = 15\,\text{pF},
\qquad
\frac{30 \cdot 70}{30 + 70} = 21\,\text{pF}
$$

$$
C_{eq} = 15 + 21 = 36\,\text{pF}
$$

*Verificación.*
Con 1 V entre $a$ y $b$, la primera rama toma una carga común de 15 pC (0.75 V sobre 20 pF y 0.25 V sobre 60 pF, que suman 1 V) y la segunda 21 pC (0.7 V y 0.3 V); la carga total, 36 pC, da 36 pF.
La netlist de la caja aplica una rampa de 1 V/ps y mide la misma capacitancia.
