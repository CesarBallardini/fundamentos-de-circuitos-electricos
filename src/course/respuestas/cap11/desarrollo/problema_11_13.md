*Planteo.*
Una fuente se describe por su equivalente de Thevenin: $\mathbf{Z}_{Th} = 120 + j60\,\Omega$ y $\mathbf{V}_{Th} = 110\angle 0^\circ\,\text{V}$ de pico.
Se pide la máxima potencia promedio que puede entregar, es decir, la que recibe la carga de máxima transferencia.

*Ecuaciones.*
La potencia es máxima con la carga conjugada de la impedancia de Thevenin, y con amplitudes de pico vale

$$
\mathbf{Z}_L = \mathbf{Z}_{Th}^*,
\qquad
P_{máx} = \frac{|\mathbf{V}_{Th}|^2}{8R_{Th}}
$$

*Solución.*

$$
\mathbf{Z}_L = 120 - j60\,\Omega
$$

$$
P_{máx} = \frac{110^2}{8 \cdot 120} = \frac{12100}{960} = 12.6042\,\text{W}
$$

*Verificación.*
Con la carga conjugada, las reactancias se cancelan y el lazo es resistivo, $\mathbf{Z}_{Th} + \mathbf{Z}_L = 240\,\Omega$.
La corriente de pico es $110/240 = 0.458333\,\text{A}$, y la carga absorbe $\tfrac{1}{2} \cdot 0.458333^2 \cdot 120 = 12.6042\,\text{W}$, la misma potencia; la fuente entrega el doble, la mitad de la cual se disipa en $R_{Th}$.
