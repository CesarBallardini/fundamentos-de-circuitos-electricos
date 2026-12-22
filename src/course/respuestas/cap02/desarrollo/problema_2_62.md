*Planteo.*
Dos fuentes de 110 V en serie forman un sistema de tres hilos con el hilo central a tierra: la de arriba alimenta la carga $A$ (un motor que toma 8 A) y la de abajo la carga $B$ (una computadora que toma 2 A).
El sistema funciona 10 h por día durante 365 días, y la energía cuesta 6 centavos de dólar por kWh.
Se pide la potencia, la energía anual y su costo.

*Ecuaciones.*
Cada carga tiene la tensión de su fuente, 110 V; la potencia total es la suma de los productos $v\,i$, la energía es la potencia por el tiempo de uso y el costo es la energía por la tarifa:

$$
p = 110 \cdot 8 + 110 \cdot 2,
\qquad
W = p \cdot t,
\qquad
t = 10 \cdot 365 = 3650\,\text{h}
$$

*Solución.*

$$
p = 880 + 220 = 1100\,\text{W},
\qquad
W = 1.1\,\text{kW} \cdot 3650\,\text{h} = 4015\,\text{kWh}
$$

El costo anual es $4015 \cdot 0.06 = 240.90$ USD.

*Verificación.*
Por carga: el motor consume $0.88 \cdot 3650 = 3212\,\text{kWh}$ (192.72 USD) y la computadora $0.22 \cdot 3650 = 803\,\text{kWh}$ (48.18 USD); los dos suman 4015 kWh y 240.90 USD.
Por el hilo central circula la diferencia de las corrientes de las cargas, $8 - 2 = 6\,\text{A}$, sin pérdidas, porque el hilo es ideal; el reparto en tres hilos no cambia la potencia de cada carga.
