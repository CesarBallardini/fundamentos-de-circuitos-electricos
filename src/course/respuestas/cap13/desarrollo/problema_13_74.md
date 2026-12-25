*Planteo.*
En la figura 13.136, tres transformadores 4:1 tienen los primarios conectados entre las líneas de una fuente trifásica de 2.4 kV eficaces de línea y los secundarios, entre las líneas que van a una carga equilibrada de 120 kW con fp 0.8.
La figura marca la corriente de línea $I_{LP}$ y la de un devanado $I_{PP}$ del primario, y la de un devanado $I_{PS}$ y la de línea $I_{LS}$ del secundario.
Se piden a) el tipo de conexión, b) $I_{LS}$ e $I_{PS}$, c) $I_{LP}$ e $I_{PP}$ y d) la potencia nominal de cada fase del banco.

*Ecuaciones.*
Cada devanado, de los dos lados, está entre dos líneas: la tensión de línea del secundario es la del primario dividida por 4.
La potencia aparente de la carga se reparte entre las tres unidades; las corrientes de línea salen de $S = \sqrt{3}\,V_L I_L$ y las de los devanados de una delta son $\sqrt{3}$ veces menores:

$$
S = \frac{P}{\text{fp}},
\qquad
V_{LS} = \frac{2400}{4},
\qquad
I_L = \frac{S}{\sqrt{3}\,V_L},
\qquad
I_{devanado} = \frac{I_L}{\sqrt{3}}
$$

*Solución.*
a) Los primarios y los secundarios forman deltas: la conexión es Δ-Δ.

Con $S = 120/0.8 = 150\,\text{kVA}$ y $V_{LS} = 600\,\text{V}$:

b)

$$
I_{LS} = \frac{150\,000}{\sqrt{3} \cdot 600} = 144.338\,\text{A},
\qquad
I_{PS} = \frac{144.338}{\sqrt{3}} = 83.3333\,\text{A}
$$

c)

$$
I_{LP} = \frac{150\,000}{\sqrt{3} \cdot 2400} = 36.0844\,\text{A},
\qquad
I_{PP} = \frac{36.0844}{\sqrt{3}} = 20.8333\,\text{A}
$$

d) Cada fase lleva $150/3 = 50\,\text{kVA}$.

*Verificación.*
Cada unidad: $2400 \cdot 20.8333 = 600 \cdot 83.3333 = 50\,\text{kVA}$, y $I_{PP}/I_{PS} = 1/4$, la relación de corrientes de un transformador 4:1.
Del lado primario, $\sqrt{3} \cdot 2400 \cdot 36.0844 = 150\,\text{kVA}$, la misma potencia aparente que entrega el secundario: el banco ideal no la consume.
