*Planteo.*
Una ciudad distribuye con 13.2 kV de línea; un transformador de poste conectado entre un conductor y tierra reduce la tensión a 120 V eficaces para una casa (figura 13.139).
Se piden a) la razón de vueltas para obtener 120 V y b) la corriente que toma de la línea de alta tensión un foco de 100 W conectado a los 120 V.

*Ecuaciones.*
Entre un conductor y tierra está la tensión de fase del sistema, $13\,200/\sqrt{3}\,\text{V}$.
El transformador ideal conserva la potencia, así que la corriente del primario es la del foco multiplicada por $n$:

$$
n = \frac{120}{13\,200/\sqrt{3}},
\qquad
I_2 = \frac{100}{120},
\qquad
I_1 = n\,I_2
$$

*Solución.*
a) $13\,200/\sqrt{3} = 7621.02\,\text{V}$:

$$
n = \frac{120}{7621.02} = 0.0157459
$$

una relación 63.5:1.

b)

$$
I_2 = 0.833333\,\text{A},
\qquad
I_1 = 0.0157459 \cdot 0.833333 = 13.1216\,\text{mA}
$$

Si en cambio los 13.2 kV que rotula la figura se aplican al primario, $n = 120/13\,200 = 1/110$ y la corriente es $100/13\,200 = 7.57576\,\text{mA}$.

*Verificación.*
Balance: $7621.02 \cdot 0.0131216 = 100\,\text{W}$, la potencia del foco, que equivale a $R = 120^2/100 = 144\,\Omega$; reflejada al primario es $144/n^2 = 580.8\,\text{k}\Omega$, y $7621.02/580\,800 = 13.1216\,\text{mA}$.
La netlist de la caja simula el transformador con ese foco y da la misma corriente.
La respuesta impresa en el apéndice G, $n = 1/110$ y 7.576 mA, aplica al primario los 13.2 kV que rotula la figura; el texto da 13.2 kV de línea, y entre un conductor y tierra hay $13.2\,\text{kV}/\sqrt{3}$.
