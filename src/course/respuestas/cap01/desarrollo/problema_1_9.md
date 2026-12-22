*Planteo.*
La figura 1.26 da la corriente por un elemento: 10 A entre 0 y 1 s, baja en línea recta a 5 A en 2 s, queda en 5 A hasta 4 s y baja en línea recta a 0 en 5 s.
Se pide la carga total que pasó hasta $t = 1$, 3 y 5 s, partiendo de $t = 0$.
No hay circuito: sólo la relación entre corriente y carga.

*Ecuaciones.*

$$
q(t) = \int_0^t i(\tau)\,d\tau
$$

es decir, el área bajo $i(t)$ hasta cada instante, calculada por rectángulos y trapecios.

*Solución.*

$$
\begin{aligned}
\text{a)}\quad & q(1) = 10 \cdot 1 = 10\,\text{C} \\
\text{b)}\quad & q(3) = q(1) + \tfrac{1}{2}(10 + 5) \cdot 1 + 5 \cdot 1 = 10 + 7.5 + 5 = 22.5\,\text{C} \\
\text{c)}\quad & q(5) = q(3) + 5 \cdot 1 + \tfrac{1}{2} \cdot 5 \cdot 1 = 22.5 + 5 + 2.5 = 30\,\text{C}
\end{aligned}
$$

*Verificación.*
El área total se divide de otra manera, en dos franjas horizontales.
La franja de 0 a 5 A es un rectángulo de 0 a 4 s más un triángulo de 4 a 5 s: $5 \cdot 4 + \tfrac{1}{2} \cdot 5 \cdot 1 = 22.5\,\text{C}$.
La franja de 5 a 10 A es un rectángulo de 0 a 1 s más un triángulo de 1 a 2 s: $5 \cdot 1 + \tfrac{1}{2} \cdot 5 \cdot 1 = 7.5\,\text{C}$.
La suma, 30 C, coincide con c).
