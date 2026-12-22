*Planteo.*
Se pide la resistencia $R_\text{eq}$ que ve la fuente de 20 V y la corriente $I$ que sale de su terminal $+$ por el resistor de 4 Ω.
Se llama $A$ al nodo después del de 4 Ω y se toma como referencia la línea inferior.
En la columna izquierda, de arriba abajo, $C$ y $E$ son los nodos de los resistores horizontales de 12 Ω y 4 Ω; en la derecha, $D$ y $F$; $B$ es la esquina superior derecha y $H$ la inferior derecha.
Las ramas son: 2 Ω de $A$ a $B$, 1 Ω de $B$ a $D$, 6 Ω de $A$ a $C$, 12 Ω de $C$ a $D$, 8 Ω de $C$ a $E$, 2 Ω de $D$ a $F$, 4 Ω de $E$ a $F$, 10 Ω de $E$ a la referencia, 3 Ω de $F$ a $H$ y 5 Ω de $H$ a la referencia.

*Ecuaciones.*
$B$ y $H$ son nodos de paso: 2 Ω + 1 Ω = 3 Ω entre $A$ y $D$, y 3 Ω + 5 Ω = 8 Ω entre $F$ y la referencia.
Lo que queda tiene dos puentes y no se reduce en serie-paralelo; con 1 A inyectado en $A$, la LCK en cada nodo es

$$
\begin{aligned}
A:\quad & \frac{v_A - v_C}{6} + \frac{v_A - v_D}{3} = 1 \\
C:\quad & \frac{v_C - v_A}{6} + \frac{v_C - v_D}{12} + \frac{v_C - v_E}{8} = 0 \\
D:\quad & \frac{v_D - v_A}{3} + \frac{v_D - v_C}{12} + \frac{v_D - v_F}{2} = 0 \\
E:\quad & \frac{v_E - v_C}{8} + \frac{v_E - v_F}{4} + \frac{v_E}{10} = 0 \\
F:\quad & \frac{v_F - v_D}{2} + \frac{v_F - v_E}{4} + \frac{v_F}{8} = 0
\end{aligned}
$$

*Solución.*
El sistema da $v_A = 8.21157$, $v_C = 6.39210$, $v_D = 6.12130$, $v_E = 4.14669$ y $v_F = 4.68265\,\text{V}$.
La resistencia de la red entre $A$ y la referencia es 8.21157 Ω, y con el de 4 Ω en serie:

$$
R_\text{eq} = 4 + 8.21157 = 12.2116\,\Omega,
\qquad
I = \frac{20}{12.2116} = 1.6378\,\text{A}
$$

*Verificación.*
Por dos transformaciones delta-estrella.
La delta $A$–$C$–$D$ (6 Ω, 12 Ω y 3 Ω; suma 21 Ω) pasa a una estrella de centro $O$ con brazos $6 \cdot 3/21 = 0.85714\,\Omega$ en $A$, $6 \cdot 12/21 = 3.42857\,\Omega$ en $C$ y $3 \cdot 12/21 = 1.71429\,\Omega$ en $D$.
La delta $E$–$F$–referencia (4 Ω, 8 Ω y 10 Ω; suma 22 Ω) pasa a una estrella de centro $N$ con brazos $4 \cdot 10/22 = 1.81818\,\Omega$ en $E$, $4 \cdot 8/22 = 1.45455\,\Omega$ en $F$ y $10 \cdot 8/22 = 3.63636\,\Omega$ en la referencia.
Entre $O$ y $N$ quedan las ramas $3.42857 + 8 + 1.81818 = 13.24675\,\Omega$ y $1.71429 + 2 + 1.45455 = 5.16883\,\Omega$, en paralelo 3.71806 Ω, y

$$
R_\text{eq} = 4 + 0.85714 + 3.71806 + 3.63636 = 12.2116\,\Omega
$$
