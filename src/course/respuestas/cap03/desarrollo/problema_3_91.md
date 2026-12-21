*Planteo.*
Se toma la línea inferior como referencia.
La base se alimenta desde un divisor: la pila de 3 V, el resistor de 6 kΩ hasta la base y el de 2 kΩ de la base a tierra.
La pila de 3 V no tiene polaridad marcada; se toma su terminal $+$ arriba, como el de la pila de 9 V (ver la nota).
El colector va por el resistor de 5 kΩ al terminal $+$ de la pila de 9 V, y el emisor, por el resistor de 400 Ω a tierra, sobre el que se mide $v_o$.
Se usa el modelo de continua en la región activa: $V_{BE} = 0.7\,\text{V}$, $I_C = \beta I_B$ e $I_E = (1 + \beta) I_B$, con $\beta = 200$.

*Ecuaciones.*
Visto desde la base, el divisor equivale a una fuente de Thevenin:

$$
V_{\text{Th}} = 3 \cdot \frac{2}{6 + 2} = 0.75\,\text{V},
\qquad
R_{\text{Th}} = \frac{6 \cdot 2}{6 + 2} = 1.5\,\text{k}\Omega
$$

LTK en la malla de base y en la de colector:

$$
V_{\text{Th}} = R_{\text{Th}} I_B + V_{BE} + 400\,(1 + \beta) I_B,
\qquad
9 = 5\,\text{k}\Omega \cdot \beta I_B + V_{CE} + v_o
$$

*Solución.*

$$
I_B = \frac{0.75 - 0.7}{1500 + 201 \cdot 400} = \frac{0.05}{81\,900} = 0.6105\,\mu\text{A}
$$

Entonces $v_o = 201 \cdot 0.6105\,\mu\text{A} \cdot 400\,\Omega$ e $I_C = 200\, I_B = 122.10\,\mu\text{A}$:

$$
v_o = 0.04908\,\text{V},
\qquad
V_{CE} = 9 - 5000 \cdot 122.10 \times 10^{-6} - 0.04908 = 9 - 0.6105 - 0.0491 = 8.34\,\text{V}
$$

*Verificación.*
Sin Thevenin, por LCK en la base: $v_B = 0.7 + v_o = 0.74908\,\text{V}$; por el resistor de 6 kΩ llegan $(3 - 0.74908)/6000 = 375.153\,\mu\text{A}$ y por el de 2 kΩ bajan $0.74908/2000 = 374.542\,\mu\text{A}$.
La diferencia, $0.611\,\mu\text{A}$, es la corriente que entra a la base: coincide con $I_B$.
$V_{CE} = 8.34\,\text{V}$ es positiva y mayor que la de saturación, así que el transistor está en la región activa.
