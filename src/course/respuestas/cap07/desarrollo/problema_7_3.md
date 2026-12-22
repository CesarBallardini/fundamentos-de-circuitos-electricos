*Planteo.*
En la figura 7.83, el capacitor de 100 pF está a la izquierda; de su terminal superior sale el resistor de 10 kΩ hasta un nodo central, del que bajan el de 40 kΩ a la línea inferior y la rama formada por el de 20 kΩ y el de 30 kΩ en serie.
No hay fuentes: el circuito es *RC* sin fuente, y se pide su constante de tiempo.

*Ecuaciones.*
La constante de tiempo es $\tau = R_{Th}C$, con la resistencia vista desde los terminales del capacitor.
La rama de 20 kΩ y 30 kΩ suma 50 kΩ y queda en paralelo con el de 40 kΩ; el de 10 kΩ está en serie con ese paralelo:

$$
R_{Th} = 10 + \frac{40 \cdot 50}{40 + 50}\ \text{k}\Omega
$$

*Solución.*

$$
R_{Th} = 10 + 22.2222 = 32.2222\,\text{k}\Omega,
\qquad
\tau = 32\,222.2 \cdot 100 \times 10^{-12} = 3.2222\,\mu\text{s}
$$

*Verificación.*
Con una fuente de prueba de 1 mA en lugar del capacitor, el nodo central queda a $v$ con $v/40 + v/50 = 1\,\text{mA}$ (en kΩ y mA), de donde $v = 22.2222\,\text{V}$: 0.5556 mA bajan por el de 40 kΩ y 0.4444 mA por la rama de 50 kΩ.
La tensión de la fuente de prueba es $10 \cdot 1 + 22.2222 = 32.2222\,\text{V}$, es decir, 32.2222 kΩ.
