*Planteo.*
La fuente de 48 V alimenta una sola malla formada por cinco tramos en serie: el resistor de 4 Ω, el par de 20 Ω y 5 Ω, los tres de 15 Ω en paralelo, el de 5 Ω y el par de 24 Ω y 8 Ω.
Se pide la corriente $I$, que sale del terminal $+$ de la fuente y recorre la malla en sentido horario.

*Ecuaciones.*
Cada grupo en paralelo se reemplaza por su equivalente y la malla queda con una sola resistencia:

$$
R_\text{eq} = 4 + (20 \parallel 5) + (15 \parallel 15 \parallel 15) + 5 + (24 \parallel 8),
\qquad
I = \frac{48}{R_\text{eq}}
$$

*Solución.*
$20 \parallel 5 = 100/25 = 4\,\Omega$, $15 \parallel 15 \parallel 15 = 15/3 = 5\,\Omega$ y $24 \parallel 8 = 192/32 = 6\,\Omega$:

$$
R_\text{eq} = 4 + 4 + 5 + 5 + 6 = 24\,\Omega,
\qquad
I = \frac{48}{24} = 2\,\text{A}
$$

*Verificación.*
Las caídas en los tramos son 8, 8, 10, 10 y 12 V, que suman los 48 V de la fuente (LTK).
Balance de potencia, resistor por resistor: el de 4 Ω absorbe 16 W; con 8 V, el de 20 Ω 3.2 W y el de 5 Ω 12.8 W; con 10 V, cada uno de 15 Ω $100/15 = 6.667\,\text{W}$ (20 W los tres); el de 5 Ω en serie 20 W; con 12 V, el de 24 Ω 6 W y el de 8 Ω 18 W.
En total $16 + 3.2 + 12.8 + 20 + 20 + 6 + 18 = 96\,\text{W}$, igual a lo que entrega la fuente, $48 \cdot 2 = 96\,\text{W}$.
