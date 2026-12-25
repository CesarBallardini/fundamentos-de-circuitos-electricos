*Planteo.*
Tres transformadores monofásicos de 12 470/7200 V eficaces se conectan en Δ-Y (esquema propio): los primarios forman una delta sobre una línea de 12 470 V y los secundarios, una estrella que entrega 60 MVA a una carga.
Se piden a) la razón de vueltas de cada transformador, b) las corrientes de los devanados primario y secundario y c) las corrientes de línea de entrada, $I_{LP}$, y de salida, $I_{LS}$.

*Ecuaciones.*
En la delta, cada primario está entre dos líneas y recibe la tensión de línea, 12 470 V, que es su tensión nominal; en la estrella, cada secundario da la tensión de fase, 7200 V.
El banco equilibrado reparte la potencia entre las tres unidades, 20 MVA cada una; la corriente de cada devanado es la potencia de la unidad sobre su tensión, y las de línea salen de las relaciones de cada conexión:

$$
n = \frac{7200}{12\,470},
\qquad
I_{devanado} = \frac{S/3}{V_{devanado}},
\qquad
I_{L,\Delta} = \sqrt{3}\,I_{devanado},
\qquad
I_{L,Y} = I_{devanado}
$$

*Solución.*
a)

$$
n = \frac{7200}{12\,470} = 0.577386
$$

b)

$$
I_{P} = \frac{20 \cdot 10^6}{12\,470} = 1603.85\,\text{A},
\qquad
I_{S} = \frac{20 \cdot 10^6}{7200} = 2777.78\,\text{A}
$$

c)

$$
I_{LP} = \sqrt{3} \cdot 1603.85 = 2777.95\,\text{A},
\qquad
I_{LS} = 2777.78\,\text{A}
$$

*Verificación.*
La tensión de línea de salida es $\sqrt{3} \cdot 7200 = 12\,470.8\,\text{V}$, y en los dos lados $\sqrt{3}\,V_L I_L = \sqrt{3} \cdot 12\,470 \cdot 2777.95 = \sqrt{3} \cdot 12\,470.8 \cdot 2777.78 = 60\,\text{MVA}$.
Cada unidad cumple $I_P/I_S = n = 0.577386$, la relación de corrientes del transformador ideal.
Las corrientes de línea de los dos lados casi coinciden porque la conexión Δ-Y multiplica la tensión de línea por $\sqrt{3}\,n = 1.00006$: la razón de cada unidad es casi $1/\sqrt{3}$.
