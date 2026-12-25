*Planteo.*
Un amplificador de potencia equivale a una fuente de 146 V en vacío a 300 Hz con una impedancia de salida de $40 + j8\,\Omega$ (esquema propio); la tensión se toma eficaz.
Se piden la impedancia de carga que recibe la potencia máxima y esa potencia.

*Ecuaciones.*
El amplificador es un equivalente de Thevenin, $\mathbf{V}_{Th} = 146\,\text{V}$ y $\mathbf{Z}_{Th} = 40 + j8\,\Omega$; la transferencia de potencia máxima pide la carga conjugada:

$$
\mathbf{Z}_L = \mathbf{Z}_{Th}^*,
\qquad
P_{máx} = \frac{V_{Th,rms}^2}{4R_{Th}}
$$

Con $\mathbf{Z}_L = \mathbf{Z}_{Th}^*$ la impedancia total es $2R_{Th}$, y $P = (V_{Th}/2R_{Th})^2R_{Th}$.

*Solución.*
a)

$$
\mathbf{Z}_L = 40 - j8\,\Omega
$$

A $\omega = 2\pi \cdot 300 = 1884.96\,\text{rad/s}$, la reactancia $-j8\,\Omega$ es un capacitor de $C = 1/(1884.96 \cdot 8) = 66.3146\,\mu\text{F}$ en serie con 40 Ω.

b)

$$
P_{máx} = \frac{146^2}{4 \cdot 40} = 133.225\,\text{W}
$$

*Verificación.*
La corriente es $146/(40 + 40) = 1.825\,\text{A}$, y la carga recibe $1.825^2 \cdot 40 = 133.225\,\text{W}$, la misma potencia; otro tanto se disipa en la impedancia de salida, de modo que el rendimiento es del 50 %.
Si los 146 V fueran de pico, la potencia sería la mitad, 66.6125 W.
La netlist de la caja simula el amplificador con la carga hallada (40 Ω y el capacitor de 66.3146 µF) a 300 Hz y da la misma potencia.
