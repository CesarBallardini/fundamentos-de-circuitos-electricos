*Planteo.*
En la figura 13.147, un transformador ideal de 7200/120 V alimenta diez focos en paralelo, cada uno modelado como un resistor de 144 Ω.
Se piden a) la razón de vueltas $n$ y b) la corriente del devanado primario.

*Ecuaciones.*
La razón es la de tensiones; los diez focos en paralelo equivalen a $144/10\,\Omega$, y la corriente del primario es la del secundario multiplicada por $n$:

$$
n = \frac{120}{7200},
\qquad
I_2 = \frac{120}{144/10},
\qquad
I_1 = n I_2
$$

*Solución.*
a)

$$
n = \frac{1}{60} = 0.0166667
$$

b)

$$
I_2 = \frac{120}{14.4} = 8.33333\,\text{A},
\qquad
I_1 = \frac{8.33333}{60} = 0.138889\,\text{A}
$$

Los valores son eficaces.

*Verificación.*
Balance: los focos toman $10 \cdot 120^2/144 = 1000\,\text{W}$, y el primario entrega $7200 \cdot 0.138889 = 1000\,\text{W}$.
Reflejada al primario, la carga vale $14.4 \cdot 60^2 = 51\,840\,\Omega$, y $7200/51\,840 = 0.138889\,\text{A}$.
La netlist de la caja simula el transformador con los diez resistores y da la misma corriente.
