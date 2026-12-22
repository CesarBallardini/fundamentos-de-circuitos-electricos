*Planteo.*
Todos los resistores son de 1 Ω y se pide la resistencia equivalente entre los dos terminales de la izquierda.
El terminal de arriba llega por un resistor al nodo $A$ y el de abajo por otro al nodo $F$.
Se llaman $C$ a la esquina superior derecha, $D$ y $E$ a los extremos izquierdo y derecho del resistor horizontal del medio, y $G$ a la esquina inferior derecha.
Las ramas son: $A$–$C$, $A$–$D$, $C$–$D$ (diagonal), $C$–$E$, $D$–$E$, $D$–$F$, $E$–$F$ (diagonal), $E$–$G$ y $F$–$G$.

*Ecuaciones.*
$G$ sólo une $E$ con $F$: los dos resistores en serie (2 Ω) quedan en paralelo con la diagonal $E$–$F$, es decir $2 \parallel 1 = 2/3\,\Omega$ entre $E$ y $F$.
Lo que queda no se reduce en serie-paralelo; se resuelve por análisis nodal, con $F$ como referencia y 1 A inyectado en $A$ (la tensión $v_A$ en volts es la resistencia entre $A$ y $F$ en ohms).
En conductancias (1 S por resistor de 1 Ω y 1.5 S entre $E$ y $F$):

$$
\begin{aligned}
A:\quad & 2v_A - v_C - v_D = 1 \\
C:\quad & -v_A + 3v_C - v_D - v_E = 0 \\
D:\quad & -v_A - v_C + 4v_D - v_E = 0 \\
E:\quad & -v_C - v_D + 3.5v_E = 0
\end{aligned}
$$

*Solución.*
El sistema da

$$
v_A = \frac{59}{55},
\quad
v_C = \frac{35}{55},
\quad
v_D = \frac{28}{55},
\quad
v_E = \frac{18}{55}\,\text{V}
$$

Por ejemplo, en $D$: $(-59 - 35 + 4 \cdot 28 - 18)/55 = 0$.
Con los dos resistores de los terminales en serie:

$$
R_\text{eq} = 1 + \frac{59}{55} + 1 = \frac{169}{55} = 3.0727\,\Omega
$$

*Verificación.*
Por transformaciones delta-estrella: la delta $A$–$C$–$D$ (tres de 1 Ω) pasa a una estrella de $1/3\,\Omega$ con centro $O$; la rama $O$–$C$–$E$ suma $1/3 + 1 = 4/3\,\Omega$.
La delta $D$–$E$–$F$ (1 Ω entre $D$ y $E$, 1 Ω entre $D$ y $F$, 2/3 Ω entre $E$ y $F$; suma 8/3 Ω) pasa a una estrella de centro $N$ con brazos $3/8\,\Omega$ en $D$, $1/4\,\Omega$ en $E$ y $1/4\,\Omega$ en $F$.
Entre $O$ y $N$ quedan dos ramas, $1/3 + 3/8 = 17/24\,\Omega$ y $4/3 + 1/4 = 38/24\,\Omega$, en paralelo $646/1320 = 0.48939\,\Omega$, y

$$
R_{AF} = \frac{1}{3} + 0.48939 + \frac{1}{4} = 1.07273\,\Omega = \frac{59}{55}\,\Omega
$$

En $F$ llegan $28/55\,\text{A}$ desde $D$ y $1.5 \cdot 18/55 = 27/55\,\text{A}$ desde $E$: el 1 A inyectado.
