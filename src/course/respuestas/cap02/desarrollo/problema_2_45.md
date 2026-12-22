*Planteo.*
Se pide la resistencia entre los terminales de cada red; en b) los terminales no tienen rótulo y se toma $a$ el de arriba y $b$ el de abajo.
En a), los resistores de 10 Ω y 40 Ω y el par de 20 Ω y 30 Ω unen el terminal $a$ con el conductor de la derecha, del que bajan en serie el de 5 Ω y el de 50 Ω hasta $b$.
En b), se llama $A$ al nodo después del resistor de 5 Ω, $B$ al nodo después del de 15 Ω, $M$ al nodo central de la derecha y $C$ al conductor de la derecha, que une el extremo del resistor de 30 Ω, el extremo superior del de 12 Ω, el inferior del de 60 Ω y el extremo del de 10 Ω.
Así quedan 25 Ω entre $A$ y $B$, 30 Ω entre $A$ y $C$, 20 Ω entre $A$ y $M$, 12 Ω y 60 Ω entre $M$ y $C$, y 10 Ω entre $C$ y $B$.

*Ecuaciones.*
En a):

$$
R_{ab} = (10 \parallel 40 \parallel 20 \parallel 30) + 5 + 50
$$

En b), de adentro hacia afuera:

$$
R_{AB} = 25 \parallel \Big( \big( (20 + 12 \parallel 60) \parallel 30 \big) + 10 \Big),
\qquad
R_{ab} = 5 + R_{AB} + 15
$$

*Solución.*
En a), $1/10 + 1/40 + 1/20 + 1/30 = (12 + 3 + 6 + 4)/120 = 25/120$, así que el grupo vale 4.8 Ω y

$$
R_{ab} = 4.8 + 5 + 50 = 59.8\,\Omega
$$

En b), $12 \parallel 60 = 10\,\Omega$; con el de 20 Ω suma 30 Ω, en paralelo con el de 30 Ω da 15 Ω; con el de 10 Ω, 25 Ω, y en paralelo con el de 25 Ω, $R_{AB} = 12.5\,\Omega$:

$$
R_{ab} = 5 + 12.5 + 15 = 32.5\,\Omega
$$

*Verificación.*
En b), con una corriente de prueba de 1 A de $A$ a $B$ y $B$ como referencia: $v_A = 12.5\,\text{V}$, el de 25 Ω lleva 0.5 A y el otro camino 0.5 A, que por el de 10 Ω fija $v_C = 5\,\text{V}$.
Entre $A$ y $C$ hay 7.5 V: 0.25 A por el de 30 Ω y 0.25 A por el de 20 Ω, de modo que $v_M = 12.5 - 20 \cdot 0.25 = 7.5\,\text{V}$.
La LCK en $M$ se cumple: $(7.5 - 12.5)/20 + (7.5 - 5)/12 + (7.5 - 5)/60 = -0.25 + 0.2083 + 0.0417 = 0$.
En a), la misma prueba da 4.8 V sobre el grupo en paralelo, con $0.48 + 0.12 + 0.24 + 0.16 = 1\,\text{A}$ en sus cuatro ramas, y 55 V sobre los de 5 Ω y 50 Ω: 59.8 V.
