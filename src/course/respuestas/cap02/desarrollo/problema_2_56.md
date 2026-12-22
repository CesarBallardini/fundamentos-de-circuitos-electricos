*Planteo.*
La fuente de 100 V con el resistor de 16 Ω en serie alimenta el nodo $A$, donde se mide $V$ sobre el resistor de 35 Ω (terminal $+$ arriba).
Se llaman $B$ al nodo entre los resistores de 15 Ω y 10 Ω, y $C$ al nodo de la derecha.
Las ramas son: 35 Ω de $A$ a la línea inferior, 15 Ω de $A$ a $B$, 30 Ω de $A$ a $C$, 12 Ω de $B$ a la línea inferior, 10 Ω de $B$ a $C$ y 20 Ω de $C$ a la línea inferior.

*Ecuaciones.*
La delta $A$–$B$–$C$ ($R_a = 10\,\Omega$ entre $B$ y $C$, $R_b = 30\,\Omega$ entre $C$ y $A$, $R_c = 15\,\Omega$ entre $A$ y $B$; suma 55 Ω) pasa a una estrella:

$$
R_A = \frac{30 \cdot 15}{55},
\qquad
R_B = \frac{15 \cdot 10}{55},
\qquad
R_C = \frac{10 \cdot 30}{55}
$$

La red vista desde $A$ y el divisor de tensión con el de 16 Ω:

$$
R_{A0} = 35 \parallel \big( R_A + (R_B + 12) \parallel (R_C + 20) \big),
\qquad
V = 100 \cdot \frac{R_{A0}}{16 + R_{A0}}
$$

*Solución.*
$R_A = 8.1818\,\Omega$, $R_B = 2.7273\,\Omega$ y $R_C = 5.4545\,\Omega$.
Las ramas valen 14.7273 Ω y 25.4545 Ω, en paralelo 9.3295 Ω; con $R_A$ suman 17.5113 Ω, y en paralelo con el de 35 Ω, $R_{A0} = 11.6717\,\Omega$:

$$
V = 100 \cdot \frac{11.6717}{27.6717} = 42.18\,\text{V}
$$

*Verificación.*
Por análisis nodal en el circuito original, con la línea inferior como referencia:

$$
\begin{aligned}
A:\quad & \frac{v_A - 100}{16} + \frac{v_A}{35} + \frac{v_A - v_B}{15} + \frac{v_A - v_C}{30} = 0 \\
B:\quad & \frac{v_B - v_A}{15} + \frac{v_B}{12} + \frac{v_B - v_C}{10} = 0 \\
C:\quad & \frac{v_C - v_A}{30} + \frac{v_C - v_B}{10} + \frac{v_C}{20} = 0
\end{aligned}
$$

da $v_A = 42.179\,\text{V}$, $v_B = 18.310\,\text{V}$ y $v_C = 17.656\,\text{V}$: $V = v_A = 42.18\,\text{V}$.
La fuente entrega $(100 - 42.179)/16 = 3.614\,\text{A}$, y por el de 35 Ω bajan $42.179/35 = 1.205\,\text{A}$.
