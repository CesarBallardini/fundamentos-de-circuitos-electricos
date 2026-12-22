*Planteo.*
Se dispone de muchos resistores de 1.8 Ω, 20 Ω, 300 Ω, 24 kΩ y 56 kΩ, y se busca obtener 5 Ω, 311.8 Ω, 40 kΩ y 52.32 kΩ con combinaciones serie-paralelo del menor número posible de resistores.
Como dice la nota, puede haber otras combinaciones con el mismo número mínimo.

*Ecuaciones.*
Toda red serie-paralelo de $k$ resistores es la serie o el paralelo de dos redes de $j$ y $k - j$ resistores:

$$
R = R_j + R_{k-j}
\qquad\text{o}\qquad
R = \frac{R_j R_{k-j}}{R_j + R_{k-j}}
$$

Partiendo de los cinco valores ($k = 1$), se generan todos los valores con $k = 2, 3, \dots$ y se toma el primer $k$ en que aparece cada valor pedido.

*Solución.*
Con 1, 2 y 3 resistores se obtienen 5, 30 y 226 valores distintos, y ninguno es uno de los pedidos; las combinaciones mínimas son:

a) 5 Ω, con cuatro resistores de 20 Ω en paralelo: $20/4 = 5\,\Omega$.

b) 311.8 Ω, con cuatro resistores: $300 + 1.8 + 20 \parallel 20 = 300 + 1.8 + 10 = 311.8\,\Omega$.

c) 40 kΩ, con cuatro resistores de 24 kΩ: $24 + 24 \parallel (24 + 24) = 24 + 16 = 40\,\text{k}\Omega$.

d) 52.32 kΩ, con cinco resistores: $56 \parallel 56 + 24 + 0.3 + 0.02 = 28 + 24 + 0.32 = 52.32\,\text{k}\Omega$.

*Verificación.*
Cada combinación da el valor exacto: $1/(4/20) = 5$; $300 + 1.8 + 200/20 = 311.8$; $24000 + 24000 \cdot 48000/72000 = 40000$; $56000/2 + 24000 + 300 + 20 = 52320$.
En d), la búsqueda con cuatro resistores genera 2015 valores nuevos y ninguno es 52.32 kΩ; el primero que lo alcanza es el nivel de cinco.
En a), ningún resistor solo ni un par da 5 Ω, y con tres el valor más cercano es $1.8 + 1.8 + 1.8 = 5.4\,\Omega$.
