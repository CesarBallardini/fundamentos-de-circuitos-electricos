*Planteo.*
La fuente de 9 V (terminal $+$ arriba) y el resistor de 1 kΩ llegan al único nodo superior que no está fijado por una fuente; se llama $v$ a su tensión respecto de la línea inferior.
De ese nodo bajan el resistor de 2 kΩ, por el que circula $I_x$ hacia abajo, y sale el resistor de 4 kΩ hacia el terminal $+$ de la fuente de 6 V.
Las otras dos tensiones de nodo son las de las fuentes: 9 V y 6 V.
Con una sola incógnita basta una ecuación de LCK.

*Ecuaciones.*
Con las corrientes que salen del nodo por cada resistor:

$$
\frac{v - 9}{1\,\text{k}\Omega} + \frac{v}{2\,\text{k}\Omega} + \frac{v - 6}{4\,\text{k}\Omega} = 0
$$

*Solución.*
Multiplicada por $4\,\text{k}\Omega$, la ecuación queda $4(v - 9) + 2v + (v - 6) = 0$, es decir $7v = 42$ y $v = 6\,\text{V}$.
Entonces

$$
I_x = \frac{v}{2\,\text{k}\Omega} = \frac{6}{2000} = 3\,\text{mA}
$$

*Verificación.*
El nodo queda a la misma tensión que la fuente de 6 V, así que por el resistor de 4 kΩ no circula corriente y la fuente de 6 V no entrega ni absorbe potencia.
Por el resistor de 1 kΩ llegan $(9 - 6)/1000 = 3\,\text{mA}$, los mismos que bajan por el de 2 kΩ: la LCK se cumple.
Balance de potencia: la fuente de 9 V entrega $9 \cdot 3 = 27\,\text{mW}$, y los resistores absorben $1000 \cdot 0.003^2 + 2000 \cdot 0.003^2 = 9 + 18 = 27\,\text{mW}$.
