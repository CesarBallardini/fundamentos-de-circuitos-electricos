*Planteo.*
En el esquema, entre los terminales $a$ y $b$ hay dos ramas en paralelo: una con los reactores de 16 mH y 14 mH en serie y otra con los de 24 mH y 36 mH en serie.
Se pide la inductancia equivalente.

*Ecuaciones.*
En serie las inductancias se suman; dos en paralelo se combinan como producto sobre suma:

$$
L_{eq} = \frac{L_1 L_2}{L_1 + L_2}
$$

*Solución.*
Las ramas valen $L_1 = 16 + 14 = 30\,\text{mH}$ y $L_2 = 24 + 36 = 60\,\text{mH}$:

$$
L_{eq} = \frac{30 \cdot 60}{30 + 60} = \frac{1800}{90} = 20\,\text{mH}
$$

*Verificación.*
Con una corriente que entra por $a$ y crece a 1 A/s, la tensión entre $a$ y $b$ es 20 mV: la rama de 30 mH toma $20/30 = 2/3\,\text{A/s}$ y la de 60 mH, $1/3\,\text{A/s}$, que suman 1 A/s.
La netlist de la caja simula esa rampa y mide los 20 mV.
