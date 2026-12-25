*Planteo.*
Un banco trifásico equilibrado en Δ-Y (figura 13.137) reduce la tensión de línea de 4500 V a 900 V eficaces y alimenta una carga de 120 kVA.
Errata del enunciado: el texto dice 120 kVA y la figura, 42 kVA; se toma 120 kVA, y al final se da también el resultado con 42 kVA.
Se piden a) la razón de vueltas de cada transformador y b) las corrientes de línea de los dos lados.

*Ecuaciones.*
En la delta del primario cada devanado recibe la tensión de línea, 4500 V; en la estrella del secundario cada devanado da la tensión de fase, $900/\sqrt{3}\,\text{V}$.
Las corrientes de línea salen de $S = \sqrt{3}\,V_L I_L$ en cada lado:

$$
n = \frac{900/\sqrt{3}}{4500},
\qquad
I_{L} = \frac{S}{\sqrt{3}\,V_L}
$$

*Solución.*
a)

$$
n = \frac{519.615}{4500} = 0.115470
$$

es decir, cada unidad es 8.66:1.

b)

$$
I_{Lp} = \frac{120\,000}{\sqrt{3} \cdot 4500} = 15.3960\,\text{A},
\qquad
I_{Ls} = \frac{120\,000}{\sqrt{3} \cdot 900} = 76.9800\,\text{A}
$$

Con los 42 kVA de la figura, $I_{Lp} = 5.38860\,\text{A}$ e $I_{Ls} = 26.9430\,\text{A}$.

*Verificación.*
Por unidad, 40 kVA: el devanado primario lleva $40\,000/4500 = 8.88889\,\text{A}$, y en la delta la línea lleva $\sqrt{3}$ veces eso, $15.3960\,\text{A}$; el secundario lleva $40\,000/519.615 = 76.9800\,\text{A}$, que en la estrella es la corriente de línea.
La relación de las corrientes de devanado, $8.88889/76.9800 = 0.115470$, es $n$, como en el transformador ideal.
