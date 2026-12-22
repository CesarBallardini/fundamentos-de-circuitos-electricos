*Planteo.*
En la figura 7.145, la fuente de 120 V ($+$ arriba) carga por el resistor de 4 MΩ el capacitor de 6 µF, con la lámpara de neón en paralelo; $v$ es la tensión del capacitor.
La lámpara enciende cuando $v$ llega a 75 V y se apaga cuando baja a 30 V; encendida tiene 120 Ω, y apagada es un circuito abierto.
Se pide a) cuánto tiempo está encendida en cada descarga y b) el intervalo entre destellos.

*Ecuaciones.*
Encendida, el capacitor ve el Thevenin de la fuente con los dos resistores:

$$
V_{Th} = 120 \cdot \frac{120}{4 \times 10^6 + 120} = 0.0036\,\text{V},
\qquad
R_{Th} = 4\,\text{M}\Omega \parallel 120\,\Omega = 119.9964\,\Omega
$$

y se descarga de 75 V hacia $V_{Th}$ con $\tau_1 = R_{Th} \cdot 6\,\mu\text{F}$; el tiempo hasta 30 V es

$$
t_1 = \tau_1\ln\frac{75 - V_{Th}}{30 - V_{Th}}
$$

Apagada, el capacitor se carga de 30 V hacia 120 V con $\tau_2 = 4 \times 10^6 \cdot 6 \times 10^{-6}$; el tiempo hasta 75 V es

$$
t_2 = \tau_2\ln\frac{120 - 30}{120 - 75} = \tau_2\ln 2
$$

*Solución.*
a)

$$
\tau_1 = 0.719978\,\text{ms},
\qquad
t_1 = 0.719978 \cdot \ln\frac{74.9964}{29.9964} = 0.65976\,\text{ms}
$$

b) Se toma como el tiempo con la lámpara apagada:

$$
\tau_2 = 24\,\text{s},
\qquad
t_2 = 24\ln 2 = 16.6355\,\text{s}
$$

El período completo suma los dos tiempos: $16.6355 + 0.00066 = 16.6362\,\text{s}$.

*Verificación.*
La simulación de la netlist de la caja, una copia del circuito por cada estado de la lámpara, da $t_1 = 0.66015\,\text{ms}$, que difiere del valor analítico en un 0.06 % por el paso de tiempo de la simulación, $t_2 = 16.6355\,\text{s}$ y un período de 16.6362 s.
Caso límite: sin el término $V_{Th}$, $t_1 = 0.72\,\text{ms} \cdot \ln 2.5 = 0.65973\,\text{ms}$, prácticamente el mismo valor, porque la fuente casi no aporta corriente a través de 4 MΩ.
