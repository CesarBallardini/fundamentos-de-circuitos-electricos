*Planteo.*
La fuente de 1 A inyecta su corriente en el nodo superior izquierdo, del que baja el resistor de 8 Ω y sale el de 5 Ω hacia el nodo central.
Del nodo central baja el resistor de 6 Ω y sale el de 4 Ω hacia el nodo derecho, donde el resistor de 2 Ω baja a la línea inferior; $v_o$ es la tensión del resistor de 2 Ω, con el $+$ arriba.
Se llaman $v_1$ y $v_2$ a las tensiones del nodo izquierdo y del central.
La escalera se reduce desde la derecha y la corriente se reparte con divisores de corriente; la respuesta a 1 µA sale de la linealidad.

*Ecuaciones.*
Desde la derecha, la rama de 4 Ω y 2 Ω suma 6 Ω y queda en paralelo con el resistor de 6 Ω:

$$
6 \parallel 6 = 3\,\Omega,
\qquad
5 + 3 = 8\,\Omega,
\qquad
8 \parallel 8 = 4\,\Omega
$$

*Solución.*
Las dos ramas del nodo izquierdo valen 8 Ω cada una, así que el 1 A se reparte en partes iguales: por el resistor de 5 Ω pasan 0.5 A.
En el nodo central, esos 0.5 A se reparten otra vez entre dos ramas de 6 Ω: por la rama de 4 Ω y 2 Ω pasan 0.25 A, y

$$
v_o = 2 \cdot 0.25 = 0.5\,\text{V}
$$

Con una fuente de 1 µA, un millón de veces menor, la salida también es un millón de veces menor:

$$
v_o = 0.5\,\mu\text{V}
$$

*Verificación.*
Por las tensiones de nodo con 1 A: $v_1 = 1 \cdot 4 = 4\,\text{V}$ y $v_2 = 4 - 5 \cdot 0.5 = 1.5\,\text{V}$; el divisor de tensión de la rama derecha da $v_o = 1.5 \cdot 2/(4 + 2) = 0.5\,\text{V}$, como antes.
Balance de potencia con 1 A: la fuente entrega $v_1 \cdot 1 = 4\,\text{W}$ y los resistores absorben $4^2/8 + 5 \cdot 0.5^2 + 6 \cdot 0.25^2 + (4 + 2) \cdot 0.25^2 = 2 + 1.25 + 0.375 + 0.375 = 4\,\text{W}$.
