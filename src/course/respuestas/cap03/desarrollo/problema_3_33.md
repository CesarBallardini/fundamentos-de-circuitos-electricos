*Planteo.*
Un circuito es plano si se puede dibujar sin que dos ramas se crucen.
Para decidirlo se reduce cada circuito a su grafo: los nodos (cada conductor con todo lo que toca) y las ramas entre ellos.
El salto que dibuja el libro en cada cruce indica que los conductores no se conectan allí.
Si se encuentra un dibujo sin cruces, sus lazos son las regiones que encierran las ramas, y su número debe ser $b - n + 1$.

*Circuito a).*
Se llaman $A$ a la esquina superior izquierda, $B$ al conductor superior a la derecha del resistor de 1 Ω (con el lateral derecho y el extremo derecho de la fuente), $C$ al conductor horizontal del medio (con el lateral inferior izquierdo y el extremo izquierdo de la fuente) y $D$ al pie del resistor de 5 Ω.
Las ramas son: 1 Ω entre $A$ y $B$, 3 Ω entre $A$ y $D$ (la diagonal que salta sobre el conductor del 4 Ω), 2 Ω entre $A$ y $C$, 4 Ω entre $B$ y $C$, 5 Ω entre $B$ y $D$, 6 Ω entre $C$ y $D$, y la fuente de 2 A de $C$ a $B$.
Son $n = 4$ nodos y $b = 7$ ramas: los cuatro nodos unidos de a pares, con una rama doble entre $B$ y $C$.
Un dibujo sin cruces pone $A$, $B$ y $C$ en los vértices de un triángulo, con el resistor de 1 Ω, la fuente de 2 A y el resistor de 2 Ω en los lados, el nodo $D$ adentro, unido a los tres vértices por los resistores de 3 Ω, 5 Ω y 6 Ω, y el resistor de 4 Ω junto a la fuente, del lado de adentro.
El circuito a) es plano, con $7 - 4 + 1 = 4$ lazos: $\{1\,\Omega, 5\,\Omega, 3\,\Omega\}$, $\{4\,\Omega, 6\,\Omega, 5\,\Omega\}$, $\{2\,\Omega, 3\,\Omega, 6\,\Omega\}$ y $\{4\,\Omega, 2\,\text{A}\}$; el contorno exterior es $\{1\,\Omega, 2\,\text{A}, 2\,\Omega\}$.

*Circuito b).*
Se llaman $a$, $b$, $c$ y $d$ a las esquinas, en sentido horario desde la superior izquierda.
Las ramas son: la fuente de 12 V entre $a$ y $d$, 3 Ω entre $a$ y $b$, 2 Ω entre $b$ y $c$, 1 Ω entre $d$ y $c$, y las dos diagonales, 4 Ω entre $a$ y $c$ y 5 Ω entre $b$ y $d$, que se cruzan con un salto.
Son $n = 4$ nodos y $b = 6$ ramas: los cuatro nodos unidos de a pares.
Basta llevar la diagonal de 4 Ω por fuera del rectángulo, rodeando la esquina $d$ (o la $b$), para que no cruce la de 5 Ω.
El circuito b) es plano, con $6 - 4 + 1 = 3$ lazos: $\{3\,\Omega, 5\,\Omega, 12\,\text{V}\}$, $\{2\,\Omega, 1\,\Omega, 5\,\Omega\}$ y $\{4\,\Omega, 12\,\text{V}, 1\,\Omega\}$; el contorno exterior es $\{3\,\Omega, 2\,\Omega, 4\,\Omega\}$.

*Verificación.*
Un dibujo plano y conexo cumple la fórmula de Euler $n - b + f = 2$, donde $f$ cuenta las regiones, incluida la exterior.
En a), $4 - 7 + 5 = 2$, y en b), $4 - 6 + 4 = 2$.
Además, en un dibujo sin cruces cada rama separa exactamente dos regiones: en las listas de arriba, contorno exterior incluido, cada elemento aparece dos veces.
El resultado era previsible, porque todo grafo de cuatro nodos es plano; el grafo no plano más chico es el de cinco nodos unidos de a pares.
