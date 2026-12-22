*Planteo.*
Los capacitores de 20 µF y 30 µF se conectan a una fuente de 100 V, a) en paralelo y b) en serie; se pide la energía almacenada en cada uno, con los capacitores descargados antes de la conexión.

*Ecuaciones.*
En paralelo, cada capacitor tiene la tensión de la fuente; en serie, los dos llevan la misma carga $q = C_{eq} \cdot 100\,\text{V}$, y cada tensión es $q/C$:

$$
w = \frac{1}{2}Cv^2 = \frac{q^2}{2C},
\qquad
C_{eq} = \frac{20 \cdot 30}{20 + 30} = 12\,\mu\text{F}
$$

*Solución.*
a) En paralelo:

$$
w_{20} = \frac{1}{2} \cdot 20 \times 10^{-6} \cdot 100^2 = 100\,\text{mJ},
\qquad
w_{30} = \frac{1}{2} \cdot 30 \times 10^{-6} \cdot 100^2 = 150\,\text{mJ}
$$

b) En serie, $q = 12\,\mu\text{F} \cdot 100\,\text{V} = 1.2\,\text{mC}$, de modo que $v_{20} = 1.2\,\text{mC}/20\,\mu\text{F} = 60\,\text{V}$ y $v_{30} = 40\,\text{V}$:

$$
w_{20} = \frac{1}{2} \cdot 20 \times 10^{-6} \cdot 60^2 = 36\,\text{mJ},
\qquad
w_{30} = \frac{1}{2} \cdot 30 \times 10^{-6} \cdot 40^2 = 24\,\text{mJ}
$$

*Verificación.*
En serie, $60 + 40 = 100\,\text{V}$, la tensión de la fuente.
La energía total de cada conexión es la de su equivalente: en paralelo, $\frac{1}{2} \cdot 50\,\mu\text{F} \cdot 100^2 = 250\,\text{mJ} = 100 + 150$; en serie, $\frac{1}{2} \cdot 12\,\mu\text{F} \cdot 100^2 = 60\,\text{mJ} = 36 + 24$.
