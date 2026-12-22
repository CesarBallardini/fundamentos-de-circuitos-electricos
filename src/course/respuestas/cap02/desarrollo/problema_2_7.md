*Planteo.*
El circuito tiene seis elementos: la fuente de 12 V a la izquierda, el resistor de 1 Ω arriba, el de 8 Ω vertical, el de 4 Ω arriba, el de 5 Ω vertical y la fuente de 2 A a la derecha.
Cada elemento es una rama; un nodo es cada punto de unión de dos o más ramas, con todo el conductor que lo forma.
Se llaman $a$ a la unión del terminal $+$ de la fuente con el resistor de 1 Ω, $b$ a la unión de 1 Ω, 8 Ω y 4 Ω, $c$ a la unión de 4 Ω, 5 Ω y la fuente de 2 A, y $0$ al conductor inferior.

*Ecuaciones.*
Las ramas se cuentan como elementos, y con $b$ ramas y $n$ nodos el número de lazos independientes es $l = b - n + 1$.

*Solución.*
Las seis ramas, con sus nodos: 12 V ($a$–$0$), 1 Ω ($a$–$b$), 8 Ω ($b$–$0$), 4 Ω ($b$–$c$), 5 Ω ($c$–$0$) y 2 A ($c$–$0$).
Los nodos son $a$, $b$, $c$ y $0$:

$$
\text{ramas} = 6,
\qquad
\text{nodos} = 4
$$

*Verificación.*
Con esos números, $l = 6 - 4 + 1 = 3$, que coincide con las tres ventanas del dibujo: la de la fuente de 12 V con 1 Ω y 8 Ω, la de 8 Ω, 4 Ω y 5 Ω, y la de 5 Ω con la fuente de 2 A.
El conductor inferior es un solo nodo aunque se dibuje con varios tramos, porque no tiene ningún elemento intercalado.
