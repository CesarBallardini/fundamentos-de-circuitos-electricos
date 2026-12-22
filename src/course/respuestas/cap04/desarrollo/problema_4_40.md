*Planteo.*
La fuente de 70 V (con el $+$ arriba), el resistor de 10 kΩ, el de 20 kΩ y la fuente dependiente $4V_o$ (con el $+$ arriba) forman un lazo; el terminal $a$ es el nodo entre los dos resistores y $b$ la línea inferior.
$V_o$ es la tensión del resistor de 10 kΩ, con el $+$ del lado de la fuente, así que $V_o = 70 - v_a$ mientras la fuente de 70 V está encendida.
Como hay una fuente dependiente, $R_{Th}$ se calcula con una fuente de prueba.

*Ecuaciones.*
A circuito abierto, la corriente del lazo es la misma en los dos resistores (en kΩ y mA):

$$
\frac{70 - v_a}{10} = \frac{v_a - 4(70 - v_a)}{20}
$$

Para $R_{Th}$, la fuente de 70 V se pone en cortocircuito, así que $V_o = -v_a$ y la dependiente vale $-4v_a$; con una fuente de prueba $I$ que entra a $a$:

$$
I = \frac{v_a}{10} + \frac{v_a + 4v_a}{20} = 0.35\, v_a
$$

*Solución.*
La primera ecuación, multiplicada por 20, es $140 - 2v_a = 5v_a - 280$, así que $7v_a = 420$ y

$$
V_{Th} = 60\,\text{V},
\qquad
R_{Th} = \frac{v_a}{I} = \frac{1}{0.35} = 2.857\,\text{k}\Omega
$$

*Verificación.*
Con $a$ en cortocircuito con $b$, $V_o = 70\,\text{V}$ y la fuente dependiente vale 280 V; por el corto bajan $70/10 + 280/20 = 7 + 14 = 21\,\text{mA}$, igual a $V_{Th}/R_{Th} = 60/2.857$.
