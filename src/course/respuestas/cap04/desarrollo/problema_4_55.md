*Planteo.*
A la izquierda, la fuente de 2 V (con el $+$ arriba) y el resistor de 8 kΩ, con $I$ hacia la derecha, llegan a la fuente de tensión dependiente $0.001V_{ab}$ (con el $+$ arriba), que baja hasta la línea inferior.
A la derecha, la fuente de corriente dependiente $80I$ baja desde el terminal $a$ hasta la línea inferior, que es el terminal $b$, y el resistor de 50 kΩ, con $V_{ab}$, está en paralelo con ella.
Hay fuentes dependientes, así que se calculan la corriente de cortocircuito $I_N$ y la resistencia con una fuente de prueba.

*Ecuaciones.*
Con $a$ unido a $b$, $V_{ab} = 0$ y la fuente $0.001V_{ab}$ se anula:

$$
I = \frac{2}{8\,\text{k}\Omega},
\qquad
I_N = -80I
$$

porque la fuente $80I$ lleva su corriente de $a$ hacia $b$ y el cortocircuito la devuelve de $b$ a $a$.
Con la fuente de 2 V en cortocircuito se inyecta 1 A de prueba en $a$:

$$
I = -\frac{0.001V_{ab}}{8000},
\qquad
V_{ab} = 50\,000\,(1 - 80I)
$$

*Solución.*
$I = 0.25\,\text{mA}$ e

$$
I_N = -80 \cdot 0.25\,\text{mA} = -20\,\text{mA}
$$

Con la fuente de prueba, $80I = -10^{-5}V_{ab}$ y $V_{ab} = 50\,000 + 0.5V_{ab}$, así que $V_{ab} = 100\,000\,\text{V}$ y

$$
R_N = 100\,\text{k}\Omega
$$

*Verificación.*
A circuito abierto, $V_{ab} = -50\,000 \cdot 80I = -4 \cdot 10^6 I$ y la LTK de la izquierda da $8000\,I = 2 - 0.001V_{ab} = 2 + 4000\,I$: $I = 0.5\,\text{mA}$ y $V_{ab} = -2000\,\text{V}$.
Coincide con $I_N R_N = -20\,\text{mA} \cdot 100\,\text{k}\Omega = -2000\,\text{V}$.
