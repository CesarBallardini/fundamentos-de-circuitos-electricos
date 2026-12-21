*Planteo.*
Las tensiones de nodo $v_1$, $v_2$ y $v_3$ se miden respecto de la línea inferior.
La fuente de 12 V une $v_2$ (terminal $+$) con tierra; la de 10 V va de $v_1$ ($-$) a $v_2$ ($+$) y la de 20 V, de $v_2$ ($+$) a $v_3$ ($-$).
Al nodo $v_1$ llega además la fuente de 4 mA desde tierra, el resistor de 5 kΩ une $v_1$ con $v_3$ y el de 10 kΩ baja de $v_3$ a tierra.
Las tres fuentes de tensión forman un supernodo que incluye la referencia, así que fijan las tres tensiones sin ninguna LCK.

*Ecuaciones.*
Cada fuente de tensión da una relación entre dos nodos:

$$
v_2 = 12,
\qquad
v_2 - v_1 = 10,
\qquad
v_2 - v_3 = 20
$$

*Solución.*

$$
v_1 = 12 - 10 = 2\,\text{V},
\qquad
v_2 = 12\,\text{V},
\qquad
v_3 = 12 - 20 = -8\,\text{V}
$$

La fuente de 4 mA y los resistores no intervienen en las tensiones: sólo fijan las corrientes de las fuentes de tensión.

*Verificación.*
Con las tensiones halladas se calculan las corrientes y se comprueba la LCK en cada nodo.
Por el resistor de 5 kΩ circulan $(2 - (-8))/5000 = 2\,\text{mA}$ de $v_1$ a $v_3$, y por el de 10 kΩ, $8/10\,000 = 0.8\,\text{mA}$ de tierra a $v_3$.
En $v_1$ entran 4 mA por la fuente de corriente y salen 2 mA por el resistor: los otros 2 mA pasan por la fuente de 10 V hacia $v_2$.
En $v_3$ llegan $2 + 0.8 = 2.8\,\text{mA}$, que pasan por la fuente de 20 V hacia $v_2$; en $v_2$ se juntan $2 + 2.8 = 4.8\,\text{mA}$ que bajan por la fuente de 12 V, y en tierra $4.8 = 4 + 0.8$.
Balance de potencia: la fuente de 4 mA entrega $2 \cdot 4 = 8\,\text{mW}$, la de 10 V $10 \cdot 2 = 20\,\text{mW}$ y la de 20 V $20 \cdot 2.8 = 56\,\text{mW}$, en total 84 mW; la fuente de 12 V absorbe $12 \cdot 4.8 = 57.6\,\text{mW}$ y los resistores $5000 \cdot 0.002^2 + 10\,000 \cdot 0.0008^2 = 20 + 6.4 = 26.4\,\text{mW}$, también 84 mW.
