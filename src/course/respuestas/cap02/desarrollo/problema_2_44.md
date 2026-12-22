*Planteo.*
Se pide $R_{ab}$.
Se llama $M$ al nodo entre los dos resistores de 20 Ω, del que baja el de 10 Ω hasta la línea de $b$, y $C$ al nodo de la derecha, del que baja el de 5 Ω.
El conductor superior une el terminal $a$ con $C$, así que el primer resistor de 20 Ω va de $a$ a $M$ y el segundo de $M$ a $C$, que es el mismo nodo que $a$.

*Ecuaciones.*
Los dos resistores de 20 Ω quedan entre $a$ y $M$, en paralelo; la rama de $a$ a $b$ que pasa por $M$ queda en paralelo con el de 5 Ω:

$$
R_{ab} = 5 \parallel \big( (20 \parallel 20) + 10 \big)
$$

*Solución.*
$20 \parallel 20 = 10\,\Omega$; con el de 10 Ω en serie suma 20 Ω, y

$$
R_{ab} = \frac{5 \cdot 20}{5 + 20} = 4\,\Omega
$$

*Verificación.*
Con una fuente de prueba de 1 A entre $a$ y $b$, $v_{ab} = 4\,\text{V}$: el de 5 Ω lleva $4/5 = 0.8\,\text{A}$ y la rama de $M$, 0.2 A.
En esa rama el de 10 Ω cae 2 V, así que $v_M = 2\,\text{V}$, y cada resistor de 20 Ω, con $4 - 2 = 2\,\text{V}$, lleva 0.1 A: los dos suman los 0.2 A que bajan por el de 10 Ω.
