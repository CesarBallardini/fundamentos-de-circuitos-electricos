*Planteo.*
A la izquierda, la fuente de 5 mA (con la flecha hacia arriba) alimenta el resistor de 10 kΩ, cuya tensión es $V_o$ (con el $+$ arriba).
A la derecha, la fuente de corriente controlada por tensión $0.01V_o$ (con la flecha hacia arriba) alimenta los resistores de 5 kΩ y 20 kΩ en paralelo; se llama $v$ a la tensión de ese paralelo, con el $+$ arriba.
La ganancia 0.01 de la fuente controlada se toma en A/V, para que $0.01V_o$ sea una corriente.

*Ecuaciones.*
Ley de Ohm en la red izquierda y en el paralelo de la derecha:

$$
V_o = 5\,\text{mA} \cdot 10\,\text{k}\Omega,
\qquad
v = 0.01V_o \cdot (5\,\text{k}\Omega \parallel 20\,\text{k}\Omega)
$$

*Solución.*
$V_o = 50\,\text{V}$, así que la fuente controlada entrega $0.01 \cdot 50 = 0.5\,\text{A}$.
El paralelo vale $5 \cdot 20/(5 + 20) = 4\,\text{k}\Omega$, y

$$
v = 0.5 \cdot 4000 = 2000\,\text{V},
\qquad
i_{20\,\text{k}\Omega} = \frac{2000}{20\,000} = 0.1\,\text{A},
\qquad
p_{20\,\text{k}\Omega} = 2000 \cdot 0.1 = 200\,\text{W}
$$

*Verificación.*
Por divisor de corriente, el resistor de 20 kΩ recibe $0.5 \cdot 5/(5 + 20) = 0.1\,\text{A}$, el mismo valor.
Balance de potencia en la red derecha: la fuente controlada entrega $2000 \cdot 0.5 = 1000\,\text{W}$, y los resistores absorben $2000^2/5000 + 200 = 800 + 200 = 1000\,\text{W}$.
