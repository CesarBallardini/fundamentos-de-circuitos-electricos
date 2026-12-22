*Planteo.*
En la figura 7.148 *a*), la fuente $v_i$ alimenta el resistor de 300 kΩ en serie con el capacitor de 200 pF; según la figura 7.148 *b*), $v_i$ es un pulso de amplitud $V_m$ y duración $T$.
El circuito actúa como diferenciador si $\tau < 0.1T$, con la salida en el resistor, y como integrador si $\tau > 10T$, con la salida en el capacitor.
Se pide a) la duración mínima del pulso para que el circuito diferencie y b) la duración máxima para que integre.

*Ecuaciones.*

$$
\tau = RC = 300 \times 10^3 \cdot 200 \times 10^{-12}
$$

Diferenciador: $\tau < 0.1T$, es decir, $T > 10\tau$.
Integrador: $\tau > 10T$, es decir, $T < \tau/10$.
Con la salida en el capacitor el circuito no diferencia; por eso a) se interpreta, como en la nota, como la duración mínima con que el circuito actúa como diferenciador, con la salida en el resistor.

*Solución.*

$$
\tau = 60\,\mu\text{s}
$$

a) $T_{min} = 10 \cdot 60 = 600\,\mu\text{s}$.
b) $T_{max} = 60/10 = 6\,\mu\text{s}$.

*Verificación.*
Con $T = 600\,\mu\text{s}$, $\tau/T = 0.1$, el borde de la condición del diferenciador; con $T = 6\,\mu\text{s}$, $\tau/T = 10$, el borde de la del integrador.
La simulación de la netlist de la caja (escalón de 1 V) mide $\tau = 59.9998\,\mu\text{s}$.
