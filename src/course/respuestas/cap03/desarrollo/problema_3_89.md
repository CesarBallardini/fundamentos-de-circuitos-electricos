*Planteo.*
El emisor está en la línea inferior, que se toma como referencia.
El circuito de base es una malla: la fuente de 3 V ($+$ arriba), la pila de 0.7 V, cuyo terminal $+$ mira hacia la base, y el resistor de 100 kΩ hasta la base; las dos fuentes quedan en serie y se suman.
El circuito de colector es otra malla: del colector, la pila de 15 V (con el $+$ del lado del colector) y el resistor de 1 kΩ hasta la línea inferior.
Se usa el modelo de continua del transistor en la región activa: $V_{BE} = 0.7\,\text{V}$ e $I_C = \beta I_B$, con $\beta = 100$.

*Ecuaciones.*
LTK en la malla de base y en la de colector:

$$
3 + 0.7 = 100\,\text{k}\Omega \cdot I_B + V_{BE},
\qquad
15 = 1\,\text{k}\Omega \cdot I_C + V_{CE}
$$

*Solución.*

$$
I_B = \frac{3 + 0.7 - 0.7}{100\,000} = 30\,\mu\text{A}
$$

Entonces $I_C = 100 \cdot 30\,\mu\text{A} = 3\,\text{mA}$ y

$$
V_{CE} = 15 - 1000 \cdot 0.003 = 12\,\text{V}
$$

*Verificación.*
$V_{CE} = 12\,\text{V}$ supera la tensión de saturación (unos 0.2 V), así que el transistor está en la región activa y el modelo usado vale.
Balance de potencia en la malla de colector: la pila de 15 V entrega $15 \cdot 3 = 45\,\text{mW}$; el resistor absorbe $1000 \cdot 0.003^2 = 9\,\text{mW}$ y el transistor, $V_{CE} I_C = 36\,\text{mW}$.
En la de base, las fuentes entregan $3.7 \cdot 30 = 111\,\mu\text{W}$; el resistor absorbe $100\,000 \cdot (30 \times 10^{-6})^2 = 90\,\mu\text{W}$ y la unión base-emisor, $0.7 \cdot 30 = 21\,\mu\text{W}$.
