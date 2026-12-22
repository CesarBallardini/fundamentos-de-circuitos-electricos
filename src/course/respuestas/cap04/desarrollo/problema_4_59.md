*Planteo.*
La fuente de 8 A sube hasta el nodo superior $T$, del que bajan dos ramas hasta la línea inferior: la izquierda, con el resistor de 10 Ω, el terminal $a$ y el resistor de 50 Ω; la derecha, con el de 20 Ω, el terminal $b$ y el de 40 Ω.
$V_{Th} = v_a - v_b$, con la línea inferior como referencia.

*Ecuaciones.*
Las dos ramas tienen $10 + 50 = 60\,\Omega$ y $20 + 40 = 60\,\Omega$, así que cada una lleva la mitad de los 8 A:

$$
v_a = 4 \cdot 50,
\qquad
v_b = 4 \cdot 40
$$

Con la fuente abierta, desde $a$-$b$ se ve el camino por arriba, $10 + 20$, en paralelo con el camino por abajo, $50 + 40$:

$$
R_{Th} = (10 + 20) \parallel (50 + 40)
$$

*Solución.*

$$
V_{Th} = 200 - 160 = 40\,\text{V},
\qquad
R_{Th} = R_N = \frac{30 \cdot 90}{120} = 22.5\,\Omega,
\qquad
I_N = \frac{40}{22.5} = 1.77778\,\text{A}
$$

*Verificación.*
Con $a$ unido a $b$ en un nodo $x$, los resistores de 10 Ω y 20 Ω quedan en paralelo entre $T$ y $x$, y los de 50 Ω y 40 Ω entre $x$ y tierra: $v_x = 8 \cdot (50 \parallel 40) = 177.778\,\text{V}$ y $v_T - v_x = 8 \cdot (10 \parallel 20) = 53.333\,\text{V}$.
Por el de 10 Ω llegan a $a$ $53.333/10 = 5.3333\,\text{A}$ y por el de 50 Ω bajan $177.778/50 = 3.5556\,\text{A}$: por el cortocircuito pasan $1.7778\,\text{A}$ de $a$ a $b$, igual a $I_N$.
