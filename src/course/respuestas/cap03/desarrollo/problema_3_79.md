*Planteo.*
Es el circuito del problema 3.28, que se describe a ngspice con una línea por elemento; el nodo central, el del símbolo de tierra, es el nodo 0, y $a$, $b$, $c$, $d$ conservan sus nombres.
Las ramas con fuente necesitan un nodo intermedio cada una: $p$ entre el resistor de 4 Ω y la fuente de 30 V, y $q$ entre el resistor de 8 Ω y la fuente de 45 V.
La fuente de 30 V tiene el $+$ hacia $a$ (`V30 a p DC 30`) y la de 45 V, el $+$ hacia $b$ (`V45 q a DC 45`).
Los otros seis resistores van de nodo a nodo como en la figura: 10 Ω ($c$–$d$), 4 Ω ($c$–$b$) y, hacia el centro, 5 Ω desde $c$, 20 Ω desde $d$, 8 Ω desde $b$ y 16 Ω desde $a$.

*Ecuaciones.*
El análisis `.op` resuelve las LCK de los nodos más las ecuaciones de las dos fuentes, $v_a - v_p = 30$ y $v_q - v_a = 45$.
Son las mismas ecuaciones del problema 3.28 una vez eliminados $p$ y $q$: por la rama de $d$ a $a$ circula $i_d = (v_d - v_a + 30)/4$ y por la de $b$ a $a$, $i_b = (v_b - v_a - 45)/8$.

*Solución.*
ngspice informa

$$
v_a = -5.278\,\text{V},
\qquad
v_b = 10.28\,\text{V},
\qquad
v_c = 0.6944\,\text{V},
\qquad
v_d = -21.87\,\text{V}
$$

que son los valores exactos $-95/18$, $185/18$, $25/36$ y $-175/8$ de la solución a mano del problema 3.28.

*Verificación.*
LCK en los nodos $b$, $c$ y $d$ con las corrientes de rama, en amperes y con las que salen del nodo:

$$
\begin{aligned}
b\text{:}\quad & \tfrac{10.2778 - 0.6944}{4} + \tfrac{10.2778}{8} + \tfrac{10.2778 + 5.2778 - 45}{8} = 2.3958 + 1.2847 - 3.6806 = 0 \\
c\text{:}\quad & \tfrac{0.6944 + 21.875}{10} + \tfrac{0.6944}{5} + \tfrac{0.6944 - 10.2778}{4} = 2.2569 + 0.1389 - 2.3958 = 0 \\
d\text{:}\quad & \tfrac{-21.875 - 0.6944}{10} + \tfrac{-21.875}{20} + \tfrac{-21.875 + 5.2778 + 30}{4} = -2.2569 - 1.0938 + 3.3507 = 0
\end{aligned}
$$

Con la LCK en $a$ y el balance de potencia del problema 3.28 (266.15 W), las cuatro tensiones quedan comprobadas.
