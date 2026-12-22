*Planteo.*
Se pide $R_{ab}$ en las dos redes.
En a), el resistor de 30 Ω está entre $a$ y $b$, y en paralelo con él hay un puente: a la izquierda 10 Ω de $a$ a $M_1$ y 10 Ω de $M_1$ a $b$, a la derecha 20 Ω de $a$ a $M_2$ y 20 Ω de $M_2$ a $b$, y 10 Ω de $M_1$ a $M_2$.
En b), el de 25 Ω une $a$ con el nodo $A$; se llama $M$ al nodo entre los de 10 Ω y 20 Ω, y $C$ al de la derecha.
Así quedan una delta $A$–$M$–$C$ (10 Ω entre $A$ y $M$, 20 Ω entre $M$ y $C$, 30 Ω entre $A$ y $C$), 5 Ω de $M$ a $b$ y 15 Ω de $C$ a $b$.

*Ecuaciones.*
En a), $10/10 = 20/20$: $M_1$ y $M_2$ quedan a la mitad de $v_{ab}$ y el resistor central no conduce:

$$
R_{ab} = 30 \parallel \big( (10 + 10) \parallel (20 + 20) \big)
$$

En b), la delta pasa a una estrella de brazos $R_A$, $R_M$ y $R_C$, con la suma de lados $10 + 20 + 30 = 60\,\Omega$:

$$
R_A = \frac{10 \cdot 30}{60},
\qquad
R_M = \frac{10 \cdot 20}{60},
\qquad
R_C = \frac{30 \cdot 20}{60},
\qquad
R_{ab} = 25 + R_A + (R_M + 5) \parallel (R_C + 15)
$$

*Solución.*
En a), $20 \parallel 40 = 13.333\,\Omega$ y

$$
R_{ab} = \frac{30 \cdot 13.333}{43.333} = 9.231\,\Omega
$$

En b), $R_A = 5\,\Omega$, $R_M = 3.333\,\Omega$ y $R_C = 10\,\Omega$; las dos ramas valen 8.333 Ω y 25 Ω, en paralelo 6.25 Ω:

$$
R_{ab} = 25 + 5 + 6.25 = 36.25\,\Omega
$$

*Verificación.*
En b), los lados de la delta y los resistores a $b$ forman también un puente: $10/5 = 30/15$.
Está equilibrado, así que el de 20 Ω entre $M$ y $C$ no conduce y basta la reducción serie-paralelo: $(10 + 5) \parallel (30 + 15) = 15 \parallel 45 = 11.25\,\Omega$ y $R_{ab} = 25 + 11.25 = 36.25\,\Omega$, lo mismo que con la estrella.
Con 1 A de prueba, $v_A = 11.25\,\text{V}$ y $v_M = v_C = 3.75\,\text{V}$ ($b$ como referencia).
En a), con 1 A de prueba, $v_{ab} = 9.231\,\text{V}$; las corrientes son $0.3077\,\text{A}$ por el de 30 Ω, $0.4615\,\text{A}$ por la columna de 10 Ω y $0.2308\,\text{A}$ por la de 20 Ω, que suman 1 A, y $v_{M1} = v_{M2} = 4.615\,\text{V}$.
