*Planteo.*
Se pide la resistencia entre los terminales 1 y 2, 1 y 3, y 1 y 4 del arreglo; en cada caso los otros dos terminales quedan libres.
Como en la nota, el rectángulo del dibujo es el contorno del encapsulado (la muesca lo indica), no un conductor.
Se llaman $A$ al conductor vertical de la izquierda, al que llegan los resistores de 20 Ω (desde el terminal 4), 80 Ω (desde el 1) y los extremos izquierdos de los dos de 10 Ω, y $B$ al nodo entre el de 20 Ω que baja del terminal 3 y el de 40 Ω.
Las ramas son: 80 Ω de 1 a $A$, 20 Ω de 4 a $A$, 20 Ω de 3 a $B$, 10 Ω de $A$ a $B$, 40 Ω de $B$ al terminal 2 y 10 Ω de $A$ al terminal 2.

*Ecuaciones.*
Un terminal libre no lleva corriente, así que su resistor no interviene.
a) Entre 1 y 2: el de 80 Ω en serie con el camino de $A$ a 2, que es el de 10 Ω directo en paralelo con 10 Ω + 40 Ω por $B$.
b) Entre 1 y 3: el de 80 Ω, el camino de $A$ a $B$ (10 Ω directo en paralelo con 10 Ω + 40 Ω por el terminal 2) y el de 20 Ω hasta 3.
c) Entre 1 y 4: sólo los de 80 Ω y 20 Ω, unidos en $A$.

$$
R_{12} = 80 + 10 \parallel 50,
\qquad
R_{13} = 80 + 10 \parallel 50 + 20,
\qquad
R_{14} = 80 + 20
$$

*Solución.*
$10 \parallel 50 = 500/60 = 8.333\,\Omega$:

$$
R_{12} = 88.33\,\Omega,
\qquad
R_{13} = 108.33\,\Omega,
\qquad
R_{14} = 100\,\Omega
$$

*Verificación.*
En a), con 1 A de prueba de 1 a 2, el divisor de corriente da $50/60 = 0.8333\,\text{A}$ por el de 10 Ω directo y $0.1667\,\text{A}$ por el camino de 50 Ω; las dos ramas tienen $10 \cdot 0.8333 = 50 \cdot 0.1667 = 8.333\,\text{V}$, y con los 80 V del de 80 Ω, $v_{12} = 88.33\,\text{V}$.
En b), con 1 A de prueba de 1 a 3, el mismo reparto se da entre $A$ y $B$: 0.8333 A por el de 10 Ω directo y 0.1667 A por el camino que pasa por el terminal 2 (10 Ω y 40 Ω), con $v_A - v_B = 8.333\,\text{V}$ en las dos ramas; con los 80 V y 20 V de los resistores de los terminales, $v_{13} = 108.33\,\text{V}$.
Balance de potencia en a): $80 \cdot 1 + 10 \cdot 0.8333^2 + 50 \cdot 0.1667^2 = 80 + 6.944 + 1.389 = 88.33\,\text{W}$, igual a $1^2 \cdot R_{12}$.
