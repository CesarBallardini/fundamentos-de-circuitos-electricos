*Planteo.*
En la figura 13.119, un amplificador, con equivalente de Thevenin $V_{Th} = 10\,\text{V}$ y $Z_{Th} = 128\,\Omega$, alimenta el primario de un transformador ideal $1:n$ (puntos arriba) cuyo secundario tiene una carga de 8 Ω.
Se piden a) la razón de vueltas para la máxima transferencia de potencia, b) las corrientes del primario y del secundario y c) sus tensiones.

*Ecuaciones.*
La carga se ve desde el primario como $8/n^2$, y la potencia es máxima cuando esa resistencia iguala a $Z_{Th}$.
Con la carga acoplada, el primario es un divisor entre 128 Ω y la reflejada; luego, con las relaciones del ideal:

$$
\frac{8}{n^2} = 128,
\qquad
I_1 = \frac{V_{Th}}{128 + 128},
\qquad
I_2 = \frac{I_1}{n},
\qquad
V_1 = 128\,I_1,
\qquad
V_2 = nV_1
$$

*Solución.*
a) $n^2 = 8/128 = 1/16$, $n = 0.25$: un reductor 4:1.

b)

$$
I_1 = \frac{10}{256} = 0.0390625\,\text{A},
\qquad
I_2 = \frac{0.0390625}{0.25} = 0.15625\,\text{A}
$$

c)

$$
V_1 = 128 \cdot 0.0390625 = 5\,\text{V},
\qquad
V_2 = 0.25 \cdot 5 = 1.25\,\text{V}
$$

Los valores son del mismo tipo que $V_{Th}$ (eficaces si lo es, como en el libro desde la sección 11.4).

*Verificación.*
Del lado del secundario: $V_2/I_2 = 1.25/0.15625 = 8\,\Omega$, la carga.
El transformador no tiene pérdidas: $V_1 I_1 = 5 \cdot 0.0390625 = 0.195313\,\text{W}$ y $V_2 I_2 = 1.25 \cdot 0.15625 = 0.195313\,\text{W}$, que es la máxima $V_{Th}^2/(4 \cdot 128)$.
La netlist de la caja simula el circuito con $n = 0.25$ y da las mismas corrientes y tensiones.
