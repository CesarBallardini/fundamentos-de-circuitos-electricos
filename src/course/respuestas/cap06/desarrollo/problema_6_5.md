*Planteo.*
La tensión de un capacitor de 4 µF es la onda triangular de la figura 6.45: sube de 0 a 10 V entre 0 y 2 ms, baja hasta $-10\,\text{V}$ en 6 ms y vuelve a 0 en 8 ms.
Se pide la forma de onda de la corriente, con la convención pasiva.

*Ecuaciones.*
En cada tramo recto la pendiente $dv/dt$ es constante, así que la corriente también lo es:

$$
i = C\,\frac{dv}{dt} = C\,\frac{\Delta v}{\Delta t}
$$

*Solución.*
Las pendientes y las corrientes de los tres tramos son

$$
0 < t < 2\,\text{ms}: \quad \frac{10}{2 \times 10^{-3}} = 5000\,\text{V/s}, \quad i = 4 \times 10^{-6} \cdot 5000 = 20\,\text{mA}
$$

$$
2 < t < 6\,\text{ms}: \quad \frac{-20}{4 \times 10^{-3}} = -5000\,\text{V/s}, \quad i = -20\,\text{mA}
$$

$$
6 < t < 8\,\text{ms}: \quad \frac{10}{2 \times 10^{-3}} = 5000\,\text{V/s}, \quad i = 20\,\text{mA}
$$

Fuera de $0 < t < 8\,\text{ms}$ la tensión no cambia y la corriente es nula: la forma de onda es un pulso de 20 mA, otro de $-20\,\text{mA}$ y otro de 20 mA, de 2, 4 y 2 ms.

*Verificación.*
La carga neta que entra es $20 \cdot 2 - 20 \cdot 4 + 20 \cdot 2 = 0\,\text{mA}\cdot\text{ms}$, de acuerdo con que la tensión termina en el mismo valor en que empieza.
La carga del primer tramo, $20\,\text{mA} \cdot 2\,\text{ms} = 40\,\mu\text{C}$, da $\Delta v = 40\,\mu\text{C}/4\,\mu\text{F} = 10\,\text{V}$, el pico de la figura.
