*Planteo.*
Se toma como referencia el conductor inferior y se llaman $A$ al nodo de la fuente de 6 A (que le inyecta corriente) y del resistor de 2 Ω, $B$ al nodo entre los resistores de 1 Ω, 4 Ω y 1.2 Ω, y $C$ al nodo de los resistores de 8 Ω y 12 Ω.
La tensión $v_x$ del resistor de 1 Ω tiene el $+$ en $A$.
De $B$ a la referencia hay dos ramas: el resistor de 4 Ω en serie con el paralelo de 3 Ω y 6 Ω, y el de 1.2 Ω en serie con el paralelo de 8 Ω y 12 Ω.
Se reduce la red desde la derecha y después se reparten corrientes y tensiones con divisores.

*Ecuaciones.*

$$
R_B = \bigl(4 + 3 \parallel 6\bigr) \parallel \bigl(1.2 + 8 \parallel 12\bigr),
\qquad
v_A = 6 \cdot \bigl[2 \parallel (1 + R_B)\bigr]
$$

*Solución.*
$3 \parallel 6 = 2\,\Omega$ y $8 \parallel 12 = 4.8\,\Omega$, así que cada rama de $B$ vale $6\,\Omega$ y $R_B = 6 \parallel 6 = 3\,\Omega$.
Vista desde $A$, la red es $2 \parallel (1 + 3) = 2 \parallel 4 = 4/3\,\Omega$, y $v_A = 6 \cdot 4/3 = 8\,\text{V}$.
Por el resistor de 1 Ω circulan $8/4 = 2\,\text{A}$:

$$
v_x = 1 \cdot 2 = 2\,\text{V}
$$

La tensión de $B$ es $v_B = 8 - 2 = 6\,\text{V}$; por la rama de 1.2 Ω circulan $6/6 = 1\,\text{A}$, y $v_C = 6 - 1.2 \cdot 1 = 4.8\,\text{V}$:

$$
p_{12\,\Omega} = \frac{4.8^2}{12} = 1.92\,\text{W}
$$

*Verificación.*
Balance de potencia: la fuente entrega $6 \cdot 8 = 48\,\text{W}$.
Los resistores absorben: 2 Ω, $8^2/2 = 32\,\text{W}$; 1 Ω, $2^2 \cdot 1 = 4\,\text{W}$; 4 Ω, con 1 A, $4\,\text{W}$; 3 Ω y 6 Ω, con $1 \cdot 2 = 2\,\text{V}$, $4/3 + 4/6 = 2\,\text{W}$; 1.2 Ω, $1.2\,\text{W}$; 8 Ω, $4.8^2/8 = 2.88\,\text{W}$; 12 Ω, $1.92\,\text{W}$.
La suma es $32 + 4 + 4 + 2 + 1.2 + 2.88 + 1.92 = 48\,\text{W}$.
