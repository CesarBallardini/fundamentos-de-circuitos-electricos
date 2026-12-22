*Planteo.*
a) La fuente de 20 V (con el $+$ arriba) y el resistor de 10 Ω llegan al terminal 1, del que baja el resistor de 40 Ω al terminal 2, la línea inferior.
b) La fuente de 2 A sube hasta el conductor superior, que es el terminal 1; de él bajan el resistor de 30 Ω y sale el de 60 Ω hacia la fuente de 30 V, con el $+$ arriba; el terminal 2 es la línea inferior.
En los dos circuitos, $V_{Th}$ es la tensión entre 1 y 2 a circuito abierto y $R_{Th}$ la resistencia entre ellos con las fuentes apagadas (las de tensión en cortocircuito, las de corriente abiertas).

*Ecuaciones.*
a) Divisor de tensión y, con la fuente en cortocircuito, los dos resistores en paralelo:

$$
V_{Th} = 20 \cdot \frac{40}{10 + 40},
\qquad
R_{Th} = 10 \parallel 40
$$

b) LCK en el terminal 1 a circuito abierto y, con la fuente de 2 A abierta y la de 30 V en cortocircuito, los dos resistores en paralelo:

$$
2 = \frac{V_{Th}}{30} + \frac{V_{Th} - 30}{60},
\qquad
R_{Th} = 30 \parallel 60
$$

*Solución.*
a) $V_{Th} = 16\,\text{V}$ y $R_{Th} = 400/50 = 8\,\Omega$.
b) Multiplicada por 60, la LCK da $120 = 3\,V_{Th} - 30$, así que $V_{Th} = 50\,\text{V}$, y $R_{Th} = 1800/90 = 20\,\Omega$.

*Verificación.*
La corriente de cortocircuito entre 1 y 2 tiene que ser $V_{Th}/R_{Th}$.
a) Con 1 y 2 en corto, el resistor de 40 Ω queda anulado y la fuente entrega $20/10 = 2\,\text{A}$, igual a $16/8$.
b) Con 1 y 2 en corto, el resistor de 30 Ω queda anulado y por el corto bajan los 2 A de la fuente más $30/60 = 0.5\,\text{A}$ del lado derecho: 2.5 A, igual a $50/20$.
