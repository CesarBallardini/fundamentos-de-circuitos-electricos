*Planteo.*
Un amplificador de tres etapas en cascada debe tener 42 dB de ganancia total; las dos primeras etapas tienen la misma ganancia $A$ y la tercera, $A/4$.
Se pide la ganancia de cada etapa; no hay un circuito, sólo las ganancias.

*Ecuaciones.*
En una cascada las ganancias se multiplican (y sus decibeles se suman):

$$
A \cdot A \cdot \frac{A}{4} = 10^{42/20} = 125.892541
$$

*Solución.*

$$
A^3 = 4 \cdot 125.892541 = 503.570165
\quad\Rightarrow\quad
A_1 = A_2 = A = 7.955851,
\qquad
A_3 = \frac{A}{4} = 1.988963
$$

En decibeles, $20\log_{10} 7.955851 = 18.0137\,\text{dB}$ para cada una de las dos primeras y $20\log_{10} 1.988963 = 5.9725\,\text{dB}$ para la tercera.

*Verificación.*
La suma en decibeles es $2 \cdot 18.0137 + 5.9725 = 42.0\,\text{dB}$, la ganancia pedida.
La tercera etapa tiene $20\log_{10} 4 = 12.0412\,\text{dB}$ menos que cada una de las otras: $18.0137 - 12.0412 = 5.9725\,\text{dB}$.
