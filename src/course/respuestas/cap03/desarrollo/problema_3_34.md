*Planteo.*
Como en el problema 3.33, cada circuito se reduce a su grafo, se busca un dibujo sin cruces y se cuentan sus lazos, que deben ser $b - n + 1$.
El salto de un conductor sobre otro indica que no se conectan; una línea que toca otra sin salto, que se unen.
Con cinco nodos, el único grafo simple no plano es el que une los cinco de a pares (diez ramas); cualquier otro de cinco nodos es plano.

*Circuito a).*
Se llaman $A$ al conductor superior izquierdo, del que arranca la diagonal del resistor de 6 Ω, $E$ al punto entre el resistor de 1 Ω y la fuente de 10 V, $B$ a la esquina superior derecha, $C$ al conductor inferior izquierdo, del que arranca la línea del resistor de 5 Ω, y $D$ a la esquina inferior derecha.
Las ramas son: 1 Ω entre $A$ y $E$, la fuente de 10 V entre $E$ ($+$) y $C$, 2 Ω entre $A$ y $B$, 3 Ω entre $B$ y $D$, 4 Ω entre $C$ y $D$, 7 Ω entre $E$ y $B$, 5 Ω entre $B$ y $C$ y 6 Ω entre $A$ y $D$; las líneas del 7 Ω y del 5 Ω saltan sobre la diagonal del 6 Ω.
Son $n = 5$ nodos y $b = 8$ ramas, con $B$ unido a los otros cuatro: el grafo es una rueda.
Un dibujo sin cruces pone $B$ en el centro y $A$, $E$, $C$, $D$ en un contorno, con el resistor de 1 Ω, la fuente de 10 V y los resistores de 4 Ω y 6 Ω en el contorno, y los de 2 Ω, 7 Ω, 5 Ω y 3 Ω como rayos.
El circuito a) es plano, con $8 - 5 + 1 = 4$ lazos: $\{1\,\Omega, 7\,\Omega, 2\,\Omega\}$, $\{10\,\text{V}, 5\,\Omega, 7\,\Omega\}$, $\{4\,\Omega, 3\,\Omega, 5\,\Omega\}$ y $\{6\,\Omega, 2\,\Omega, 3\,\Omega\}$; el contorno exterior es $\{1\,\Omega, 10\,\text{V}, 4\,\Omega, 6\,\Omega\}$.

*Circuito b).*
Se llaman $A$ al lado izquierdo por encima del resistor de 1 Ω (con el 8 Ω, el 5 Ω y el arranque de la diagonal del 6 Ω), $B$ al lado derecho (con el 8 Ω, el 3 Ω, el extremo del 4 Ω y el de la fuente), $M$ a la unión de los resistores de 5 Ω, 4 Ω y 7 Ω, $C$ a la esquina inferior izquierda y $D$ a la inferior derecha.
Las ramas son: 8 Ω entre $A$ y $B$, 5 Ω entre $A$ y $M$, 4 Ω entre $M$ y $B$, 7 Ω entre $M$ y $C$, 6 Ω entre $A$ y $D$, 1 Ω entre $A$ y $C$, 2 Ω entre $C$ y $D$, 3 Ω entre $B$ y $D$, y la fuente de 4 A de $C$ a $B$.
Son $n = 5$ nodos y $b = 9$ ramas: los cinco nodos unidos de a pares salvo $M$ y $D$.
Un dibujo sin cruces pone $A$, $B$ y $C$ en un triángulo (resistores de 8 Ω y 1 Ω y fuente de 4 A), $M$ adentro, unido a los tres vértices por los resistores de 5 Ω, 4 Ω y 7 Ω, y $D$ afuera, unido por los de 6 Ω, 3 Ω y 2 Ω.
El circuito b) es plano, con $9 - 5 + 1 = 5$ lazos: $\{8\,\Omega, 4\,\Omega, 5\,\Omega\}$, $\{4\,\text{A}, 7\,\Omega, 4\,\Omega\}$, $\{1\,\Omega, 5\,\Omega, 7\,\Omega\}$, $\{8\,\Omega, 3\,\Omega, 6\,\Omega\}$ y $\{4\,\text{A}, 2\,\Omega, 3\,\Omega\}$; el contorno exterior es $\{1\,\Omega, 6\,\Omega, 2\,\Omega\}$.
La línea del 4 Ω toca el lado derecho sin salto y se toma como unión; si fuera un cruce, el 4 Ω y la fuente de 4 A quedarían en serie entre $M$ y $C$, y el circuito también sería plano.

*Verificación.*
Fórmula de Euler para un dibujo plano y conexo, $n - b + f = 2$ con $f$ regiones contando la exterior: en a), $5 - 8 + 5 = 2$, y en b), $5 - 9 + 6 = 2$.
En las listas de arriba, contorno exterior incluido, cada elemento aparece exactamente dos veces, como corresponde a una rama que separa dos regiones.
Ninguno de los dos grafos tiene las diez ramas del grafo de cinco nodos unidos de a pares, así que ambos tenían que ser planos.
