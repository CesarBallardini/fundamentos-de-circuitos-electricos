*Planteo.*
Todos los elementos son de 1 Ω y se pide $R_{ab}$.
Del terminal $a$, un resistor llega al nodo $n$, que se abre en dos resistores hacia los nodos $P$ (arriba) y $Q$ (abajo), unidos entre sí por otro resistor.
De $P$ y de $Q$ sale un puente igual: dos caminos de dos resistores hasta el conductor de la derecha, que es el terminal $b$, con un resistor entre los puntos medios de los caminos.

*Ecuaciones.*
Cada puente final es simétrico: sus dos caminos son iguales, los puntos medios quedan a la misma tensión y el resistor central no conduce.
Sin él quedan dos caminos de 2 Ω en paralelo, así que $R_{Pb} = R_{Qb} = 2 \parallel 2 = 1\,\Omega$.
Con eso, la red entre $n$ y $b$ es otro puente simétrico: 1 Ω de $n$ a $P$ y de $n$ a $Q$, 1 Ω de $P$ y de $Q$ a $b$, y 1 Ω entre $P$ y $Q$, que tampoco conduce:

$$
R_{nb} = (1 + 1) \parallel (1 + 1) = 1\,\Omega,
\qquad
R_{ab} = 1 + R_{nb}
$$

*Solución.*

$$
R_{ab} = 1 + 1 = 2\,\Omega
$$

*Verificación.*
Con una corriente de prueba de 1 A de $a$ a $b$: $v_n = 1\,\text{V}$, $v_P = v_Q = 0.5\,\text{V}$ y los puntos medios de los puentes finales, 0.25 V; por los resistores entre $n$ y $P$ o $Q$ circulan 0.5 A y por cada resistor de los puentes finales, 0.25 A, salvo los centrales y el de $P$ a $Q$, que no conducen.
LCK en $P$: llegan 0.5 A desde $n$ y salen $0.25 + 0.25$ A hacia su puente.
Balance de potencia: la fuente de prueba entrega $1^2 \cdot 2 = 2\,\text{W}$, y los resistores absorben $1^2 + 2 \cdot 0.5^2 + 8 \cdot 0.25^2 = 1 + 0.5 + 0.5 = 2\,\text{W}$.
