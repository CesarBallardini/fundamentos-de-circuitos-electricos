*Planteo.*
La tensión trapezoidal de la figura 6.46 se aplica a un capacitor de 30 µF: sube de 0 a 10 V entre 0 y 2 ms, se mantiene hasta 4 ms, baja a $-10\,\text{V}$ en 8 ms, se mantiene hasta 10 ms y vuelve a 0 en 12 ms.
Se pide la forma de onda de la corriente, con la convención pasiva.

*Ecuaciones.*
En cada tramo recto, $i = C\,\Delta v/\Delta t$; en los tramos horizontales la tensión no cambia y la corriente es nula.

*Solución.*

$$
0 < t < 2\,\text{ms}: \quad \frac{10}{2 \times 10^{-3}} = 5000\,\text{V/s}, \quad i = 30 \times 10^{-6} \cdot 5000 = 150\,\text{mA}
$$

$$
4 < t < 8\,\text{ms}: \quad \frac{-20}{4 \times 10^{-3}} = -5000\,\text{V/s}, \quad i = -150\,\text{mA}
$$

$$
10 < t < 12\,\text{ms}: \quad \frac{10}{2 \times 10^{-3}} = 5000\,\text{V/s}, \quad i = 150\,\text{mA}
$$

En $2 < t < 4\,\text{ms}$ y $8 < t < 10\,\text{ms}$ la corriente es 0.
La forma de onda son tres pulsos rectangulares: 150 mA durante 2 ms, $-150\,\text{mA}$ durante 4 ms y 150 mA durante 2 ms.

*Verificación.*
La carga neta es $150 \cdot 2 - 150 \cdot 4 + 150 \cdot 2 = 0\,\text{mA}\cdot\text{ms}$: la tensión termina en 0 V, como empieza.
El primer pulso lleva $150\,\text{mA} \cdot 2\,\text{ms} = 300\,\mu\text{C}$, y $300\,\mu\text{C}/30\,\mu\text{F} = 10\,\text{V}$, la meseta de la figura.
