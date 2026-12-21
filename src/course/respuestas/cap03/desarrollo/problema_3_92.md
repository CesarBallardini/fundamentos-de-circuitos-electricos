*Planteo.*
Se toma la línea inferior como referencia.
La pila de 12 V ($+$ arriba) alimenta el colector a través del resistor de 5 kΩ; $V_C$ es la tensión del colector.
El resistor de 10 kΩ une el colector con la base (polarización por realimentación de colector), y el emisor va por el resistor de 4 kΩ a tierra.
Se usa el modelo de continua en la región activa: $V_{BE} = 0.7\,\text{V}$, $I_C = \beta I_B$ e $I_E = (1 + \beta) I_B$, con $\beta = 100$.
Por el resistor de 5 kΩ circula $I_C + I_B = 101\, I_B$, porque se reparte entre el colector y el resistor de 10 kΩ; por el de 4 kΩ circula $I_E = 101\, I_B$.

*Ecuaciones.*
LTK por el camino pila → 5 kΩ → 10 kΩ → base-emisor → 4 kΩ → tierra:

$$
12 = 5\,\text{k}\Omega \cdot 101\, I_B + 10\,\text{k}\Omega \cdot I_B + V_{BE} + 4\,\text{k}\Omega \cdot 101\, I_B
$$

y la tensión del colector:

$$
V_C = 12 - 5\,\text{k}\Omega \cdot 101\, I_B
$$

*Solución.*

$$
I_B = \frac{12 - 0.7}{505\,000 + 10\,000 + 404\,000} = \frac{11.3}{919\,000} = 12.3\,\mu\text{A}
$$

Por el resistor de 5 kΩ circulan $101 \cdot 12.296\,\mu\text{A} = 1.2419\,\text{mA}$, y

$$
V_C = 12 - 5000 \cdot 1.2419 \times 10^{-3} = 12 - 6.2095 = 5.791\,\text{V}
$$

*Verificación.*
Por el otro camino, del colector a tierra pasando por la base: $V_C = 10\,000 \cdot I_B + 0.7 + 4000 \cdot 101\, I_B = 0.1230 + 0.7 + 4.9676 = 5.7905\,\text{V}$, el mismo valor.
El emisor queda a 4.968 V, así que $V_{CE} = 5.791 - 4.968 = 0.823\,\text{V}$: positiva y por encima de la tensión de saturación (unos 0.2 V), con lo que el modelo de la región activa vale.
