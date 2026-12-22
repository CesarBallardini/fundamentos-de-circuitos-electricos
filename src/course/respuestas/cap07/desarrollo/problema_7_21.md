*Planteo.*
En la figura 7.101, la fuente de 60 V alimenta por el resistor de 40 Ω un nodo central $a$, del que bajan el resistor de 80 Ω y la rama formada por el resistor $R$ y el inductor de 2 H en serie.
Se pide el valor de $R$ con el que el inductor guarda 1 J en estado estable.

*Ecuaciones.*
La energía del inductor fija su corriente: $\tfrac{1}{2}Li^2 = 1\,\text{J}$.
En estado estable (cd) el inductor es un cortocircuito.
Visto desde $a$ hacia la izquierda, la fuente y los dos resistores equivalen a un Thevenin:

$$
V_{Th} = 60 \cdot \frac{80}{40 + 80},
\qquad
R_{Th} = \frac{40 \cdot 80}{40 + 80},
\qquad
i = \frac{V_{Th}}{R_{Th} + R}
$$

*Solución.*

$$
i = \sqrt{\frac{2 \cdot 1}{2}} = 1\,\text{A},
\qquad
V_{Th} = 40\,\text{V},
\qquad
R_{Th} = 26.667\,\Omega
$$

$$
R = \frac{V_{Th}}{i} - R_{Th} = 40 - 26.667 = 13.333\,\Omega
$$

*Verificación.*
Con $R = 13.333\,\Omega$, la fuente ve $40 + 80 \parallel 13.333 = 40 + 11.4286 = 51.4286\,\Omega$ y entrega $60/51.4286 = 1.16667\,\text{A}$.
El nodo $a$ queda a $60 - 40 \cdot 1.16667 = 13.333\,\text{V}$, la corriente del inductor es $13.333/13.333 = 1\,\text{A}$ y la energía, $\tfrac{1}{2} \cdot 2 \cdot 1^2 = 1\,\text{J}$.
