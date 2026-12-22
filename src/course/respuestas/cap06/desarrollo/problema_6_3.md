*Planteo.*
La tensión de un capacitor de 40 mF pasa de 160 V a 220 V en 5 s; se pide la corriente media en ese intervalo.
La corriente media es la carga que entra al capacitor dividida por el tiempo, sin importar la forma en que cambia la tensión.

*Ecuaciones.*
De $q = Cv$, la carga que entra es $\Delta q = C\,\Delta v$, y

$$
\bar{i} = \frac{\Delta q}{\Delta t} = C\,\frac{\Delta v}{\Delta t}
$$

*Solución.*

$$
\Delta q = 0.040 \cdot (220 - 160) = 2.4\,\text{C},
\qquad
\bar{i} = \frac{2.4}{5} = 0.48\,\text{A}
$$

*Verificación.*
Con una rampa de tensión de $60/5 = 12\,\text{V/s}$, la corriente es constante e igual a $C\,dv/dt = 0.040 \cdot 12 = 0.48\,\text{A}$, el mismo valor; la netlist de la caja simula esa rampa y mide 0.48 A a mitad del intervalo.
