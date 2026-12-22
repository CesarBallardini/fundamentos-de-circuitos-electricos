*Planteo.*
La fuente de 12 V alimenta una escalera: el resistor de 20 Ω en serie; el primero de 40 Ω vertical; los de 8 Ω (arriba) y 12 Ω (abajo) en serie hacia el segundo de 40 Ω vertical; y, cerrando la escalera, los de 10 Ω (arriba), 20 Ω (vertical) y 10 Ω (abajo) en serie.
Se reduce desde el extremo derecho y la potencia total es la que entrega la fuente.

*Ecuaciones.*

$$
R_\text{eq} = 20 + 40 \parallel \bigl[8 + 12 + 40 \parallel (10 + 20 + 10)\bigr],
\qquad
p = \frac{12^2}{R_\text{eq}}
$$

*Solución.*
La rama del extremo vale $40\,\Omega$, y en paralelo con el segundo de 40 Ω da $20\,\Omega$; con 8 Ω y 12 Ω en serie, $40\,\Omega$; en paralelo con el primero de 40 Ω, otra vez $20\,\Omega$:

$$
R_\text{eq} = 20 + 20 = 40\,\Omega,
\qquad
p = \frac{144}{40} = 3.6\,\text{W}
$$

*Verificación.*
Por la fuente circulan $12/40 = 0.3\,\text{A}$, que se reparten por mitades en cada paralelo de dos ramas iguales: 0.15 A en el primero de 40 Ω y en la rama de 8 Ω y 12 Ω, y 0.075 A en el segundo de 40 Ω y en la rama del extremo.
Suma de las potencias de los resistores: $20 \cdot 0.3^2 + 40 \cdot 0.15^2 + 20 \cdot 0.15^2 + 40 \cdot 0.075^2 + 40 \cdot 0.075^2 = 1.8 + 0.9 + 0.45 + 0.225 + 0.225 = 3.6\,\text{W}$.
