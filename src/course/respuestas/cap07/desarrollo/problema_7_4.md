*Planteo.*
En la figura 7.84, el polo común de la llave está unido al terminal superior del capacitor de 10 µF (tensión $v$, $+$ arriba).
En la posición $A$, el capacitor queda conectado a la fuente de 40 V a través del resistor de 5 kΩ; en la posición $B$, al resistor de 2 kΩ, que baja a la línea inferior.
La llave pasa de $A$ a $B$ en $t = 0$, y se pide $v$ para $t > 0$.

*Ecuaciones.*
Antes de la maniobra el circuito está en cd y el capacitor es un circuito abierto: por el de 5 kΩ no circula corriente y no cae tensión, así que $v(0^-) = 40\,\text{V}$.
La tensión del capacitor no salta, $v(0^+) = v(0^-)$.
Después, el capacitor se descarga solo en el resistor de 2 kΩ:

$$
v(t) = v(0)\,e^{-t/\tau},
\qquad
\tau = RC = 2000 \cdot 10 \times 10^{-6}
$$

*Solución.*

$$
\tau = 20\,\text{ms},
\qquad
v(t) = 40e^{-50t}\,\text{V}, \quad t > 0
$$

*Verificación.*
LCK en el nodo superior para $t > 0$: $C\,dv/dt + v/2000 = 10 \times 10^{-6} \cdot (-2000e^{-50t}) + 0.02e^{-50t} = 0$.
Energía: el capacitor guarda al principio $\tfrac{1}{2} \cdot 10 \times 10^{-6} \cdot 40^2 = 8\,\text{mJ}$, y el resistor disipa $\int_0^\infty (40^2/2000)\,e^{-100t}\,dt = 0.8 \cdot 0.01 = 8\,\text{mJ}$.
