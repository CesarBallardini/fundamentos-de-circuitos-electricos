*Planteo.*
Se pide la resistencia equivalente entre los terminales $a$ y $b$ de las dos redes de la figura.
En a), los resistores de 5 Ω y 20 Ω unen el terminal $a$ con un nodo intermedio, y de ese nodo bajan los de 10 Ω y 40 Ω hasta la línea de $b$.
En b), el resistor de 80 Ω está entre $a$ y $b$; de $a$ sale además el de 10 Ω hasta un nodo del que bajan los de 60 Ω, 20 Ω y 30 Ω hasta la línea de $b$.

*Ecuaciones.*
Dos resistores entre los mismos dos nodos están en paralelo; dos que comparten un nodo sin otra derivación, en serie:

$$
R_1 \parallel R_2 = \frac{R_1 R_2}{R_1 + R_2},
\qquad
\frac{1}{R_1 \parallel R_2 \parallel R_3} = \frac{1}{R_1} + \frac{1}{R_2} + \frac{1}{R_3}
$$

*Solución.*
En a), los dos pares en paralelo quedan en serie:

$$
R_{ab} = \frac{5 \cdot 20}{25} + \frac{10 \cdot 40}{50} = 4 + 8 = 12\,\Omega
$$

En b), $1/60 + 1/20 + 1/30 = (1 + 3 + 2)/60 = 1/10$, así que el grupo de tres vale 10 Ω; con el de 10 Ω en serie suma 20 Ω, en paralelo con el de 80 Ω:

$$
R_{ab} = \frac{80 \cdot 20}{100} = 16\,\Omega
$$

*Verificación.*
Con una fuente de prueba de 1 A entre $a$ y $b$, en a) la corriente se divide en 0.8 A por el de 5 Ω y 0.2 A por el de 20 Ω (caída de 4 V), y en 0.8 A por el de 10 Ω y 0.2 A por el de 40 Ω (caída de 8 V): $v_{ab} = 12\,\text{V}$, es decir 12 Ω.
En b), con $v_{ab} = 16\,\text{V}$ el resistor de 80 Ω lleva 0.2 A y la otra rama 0.8 A; el de 10 Ω cae 8 V y los tres de abajo, con 8 V, llevan $8/60 + 8/20 + 8/30 = 0.1333 + 0.4 + 0.2667 = 0.8\,\text{A}$: la LCK se cumple.
