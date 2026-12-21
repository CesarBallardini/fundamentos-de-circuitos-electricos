*Planteo.*
Se toma la línea inferior como referencia.
El circuito de base es la fuente $v_s$, el resistor de 10 kΩ hasta la base y, desde el emisor, el resistor de 500 Ω a tierra, sobre el que se mide $v_o = 4\,\text{V}$.
El colector va por el resistor de 1 kΩ al terminal $+$ de la pila de 18 V.
Se usa el modelo de continua en la región activa: $V_{BE} = 0.7\,\text{V}$, $I_C = \beta I_B$ e $I_E = (1 + \beta) I_B$, con $\beta = 150$.
El dato es la salida y la incógnita es la entrada: se recorre el circuito desde el emisor hacia la fuente.

*Ecuaciones.*
La tensión del resistor de emisor da $I_E$, y la LTK en la malla de base relaciona $v_s$ con $I_B$:

$$
I_E = \frac{v_o}{500},
\qquad
I_B = \frac{I_E}{1 + \beta},
\qquad
v_s = 10\,\text{k}\Omega \cdot I_B + V_{BE} + v_o
$$

*Solución.*
$I_E = 4/500 = 8\,\text{mA}$ e $I_B = 8/151\,\text{mA} = 52.980\,\mu\text{A}$; entonces

$$
v_s = 10\,000 \cdot 52.980 \times 10^{-6} + 0.7 + 4 = 0.5298 + 4.7 = 5.23\,\text{V}
$$

*Verificación.*
Cálculo directo, de la entrada a la salida: con $v_s = 5.2298\,\text{V}$, la LTK de base da $I_B = (v_s - 0.7)/(10\,000 + 151 \cdot 500) = 4.5298/85\,500 = 52.980\,\mu\text{A}$, y $v_o = 151 \cdot I_B \cdot 500 = 4.000\,\text{V}$.
El colector queda a $18 - 1000 \cdot 150 \cdot 52.980 \times 10^{-6} = 10.053\,\text{V}$, así que $V_{CE} = 10.053 - 4 = 6.053\,\text{V}$: el transistor está en la región activa y el modelo vale.
