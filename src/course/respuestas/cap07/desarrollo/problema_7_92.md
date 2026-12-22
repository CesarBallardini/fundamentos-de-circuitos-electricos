*Planteo.*
Las placas de deflexión forman un capacitor de 4 nF, y la figura 7.151 da su tensión $v$: sube linealmente de 0 a 10 V en 2 ms y baja a 0 en 5 µs, y el ciclo se repite.
Se pide la corriente que circula por las placas.

*Ecuaciones.*
La corriente de un capacitor es $i = C\,dv/dt$, y en cada tramo la pendiente es constante:

$$
\left.\frac{dv}{dt}\right|_{subida} = \frac{10}{2 \times 10^{-3}}\,\text{V/s},
\qquad
\left.\frac{dv}{dt}\right|_{bajada} = -\frac{10}{5 \times 10^{-6}}\,\text{V/s}
$$

*Solución.*

$$
i_{subida} = 4 \times 10^{-9} \cdot 5000 = 20\,\mu\text{A},
\qquad
i_{bajada} = -4 \times 10^{-9} \cdot 2 \times 10^6 = -8\,\text{mA}
$$

La gráfica de la corriente es una onda rectangular que se repite: 20 µA durante los 2 ms de subida y $-8\,\text{mA}$ durante los 5 µs de bajada.

*Verificación.*
Balance de carga en un ciclo: en la subida entran $20\,\mu\text{A} \cdot 2\,\text{ms} = 40\,\text{nC}$ y en la bajada salen $8\,\text{mA} \cdot 5\,\mu\text{s} = 40\,\text{nC}$, que es $Cv = 4\,\text{nF} \cdot 10\,\text{V}$; la carga neta por ciclo es nula, como corresponde a una tensión periódica.
