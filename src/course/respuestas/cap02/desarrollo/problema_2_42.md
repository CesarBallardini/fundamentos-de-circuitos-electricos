*Planteo.*
a) El resistor de 5 Ω une directamente $a$ con $b$.
Por abajo, el de 8 Ω va de $a$ a un nodo $X$, y de $X$ a $b$ hay dos caminos, el de 20 Ω y el de 30 Ω, unidos en sus extremos por conductores verticales: están en paralelo.

b) Desde $a$, el resistor de 2 Ω llega al nodo $P$, el conductor vertical de la izquierda.
De $P$ salen tres ramas hacia el nodo central $Q$: la de 4 Ω (arriba), la de 5 Ω en serie con 3 Ω (en el medio) y la de 8 Ω (abajo).
Los dos tramos verticales del centro, apenas desplazados en el dibujo, se toman como un mismo nodo $Q$, al que llegan 4 Ω, 3 Ω, 8 Ω, 5 Ω, 10 Ω y 4 Ω (como en la nota).
De $Q$ salen tres ramas hacia el conductor vertical de la derecha, que es $b$: 5 Ω, 10 Ω y 4 Ω.

*Ecuaciones.*

$$
\text{a)}\quad R_{ab} = 5 \parallel \bigl(8 + 20 \parallel 30\bigr),
\qquad
\text{b)}\quad R_{ab} = 2 + 4 \parallel 8 \parallel (5 + 3) + 5 \parallel 10 \parallel 4
$$

*Solución.*
a) $20 \parallel 30 = 600/50 = 12\,\Omega$, con 8 Ω en serie $20\,\Omega$, y

$$
R_{ab} = \frac{5 \cdot 20}{5 + 20} = 4\,\Omega
$$

b) Entre $P$ y $Q$: $1/(1/4 + 1/8 + 1/8) = 1/0.5 = 2\,\Omega$; entre $Q$ y $b$: $1/(1/5 + 1/10 + 1/4) = 1/0.55 = 1.81818\,\Omega$:

$$
R_{ab} = 2 + 2 + 1.81818 = 5.818\,\Omega
$$

*Verificación.*
Se inyecta 1 A por $a$ y se suman las tensiones.
a) La corriente se reparte en proporción inversa a las resistencias de las dos ramas, 5 Ω y 20 Ω: 0.8 A por el de 5 Ω, que da 4 V, y 0.2 A por la rama de abajo, que da $0.2 \cdot 8 + 0.2 \cdot 12 = 1.6 + 2.4 = 4\,\text{V}$, la misma tensión.
b) Entre $P$ y $Q$ las tres ramas llevan 0.5, 0.25 y 0.25 A con 2 V; entre $Q$ y $b$ hay $1.81818\,\text{V}$, y las ramas llevan $0.36364 + 0.18182 + 0.45455 = 1\,\text{A}$.
La tensión total es $2 + 2 + 1.81818 = 5.81818\,\text{V}$ por ampere, es decir $R_{ab} = 5.818\,\Omega$.
