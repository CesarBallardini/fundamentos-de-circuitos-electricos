*Planteo.*
En la figura 7.94, el inductor de 5 mH baja desde un nodo central hasta la línea inferior.
A la izquierda, el resistor de 20 kΩ une ese nodo con el de 40 kΩ, que baja a la línea inferior; a la derecha, el de 10 kΩ lo une con el de 30 kΩ, que también baja.
Se pide la constante de tiempo.

*Ecuaciones.*
La constante de tiempo es $\tau = L/R_{Th}$, con la resistencia vista desde los terminales del inductor.
Desde ellos hay dos caminos en paralelo, 20 kΩ + 40 kΩ y 10 kΩ + 30 kΩ:

$$
R_{Th} = \frac{60 \cdot 40}{60 + 40}\ \text{k}\Omega
$$

*Solución.*

$$
R_{Th} = 24\,\text{k}\Omega,
\qquad
\tau = \frac{5 \times 10^{-3}}{24 \times 10^3} = 0.20833\,\mu\text{s}
$$

*Verificación.*
Con una fuente de prueba de 1 mA en lugar del inductor, la tensión es 24 V: por el camino de 60 kΩ circulan 0.4 mA y por el de 40 kΩ 0.6 mA, que suman 1 mA.
