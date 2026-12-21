*Planteo.*
La referencia es el nodo central, el que lleva el símbolo de tierra; los nodos $a$ (abajo), $b$ (derecha), $c$ (arriba) y $d$ (izquierda) lo rodean.
Al centro llegan los resistores de 5 Ω desde $c$, 20 Ω desde $d$, 8 Ω desde $b$ y 16 Ω desde $a$.
Por el contorno, el resistor de 10 Ω une $c$ con $d$ y el de 4 Ω, $c$ con $b$.
De $d$ a $a$ baja el resistor de 4 Ω en serie con la fuente de 30 V, con el terminal $+$ hacia $a$; de $b$ a $a$ baja el resistor de 8 Ω en serie con la fuente de 45 V, con el terminal $+$ hacia $b$.
Cada fuente está en serie con un resistor, así que las corrientes de esas ramas, de $d$ a $a$ y de $b$ a $a$, son

$$
i_d = \frac{v_d - (v_a - 30)}{4},
\qquad
i_b = \frac{v_b - (v_a + 45)}{8}
$$

*Ecuaciones.*
LCK en los cuatro nodos, con las corrientes que salen:

$$
\begin{aligned}
\text{nodo } a\text{:}\quad & \frac{v_a}{16} - i_d - i_b = 0 \\
\text{nodo } b\text{:}\quad & \frac{v_b - v_c}{4} + \frac{v_b}{8} + i_b = 0 \\
\text{nodo } c\text{:}\quad & \frac{v_c - v_d}{10} + \frac{v_c}{5} + \frac{v_c - v_b}{4} = 0 \\
\text{nodo } d\text{:}\quad & \frac{v_d - v_c}{10} + \frac{v_d}{20} + i_d = 0
\end{aligned}
$$

Multiplicadas por 80, con las fuentes pasadas al lado derecho:

$$
\begin{bmatrix}
35 & -10 & 0 & -20 \\
-10 & 40 & -20 & 0 \\
0 & -20 & 44 & -8 \\
-20 & 0 & -8 & 32
\end{bmatrix}
\begin{bmatrix} v_a \\ v_b \\ v_c \\ v_d \end{bmatrix}
=
\begin{bmatrix} 150 \\ 450 \\ 0 \\ -600 \end{bmatrix}
$$

*Solución.*
Por eliminación (en la caja de código, con `numpy.linalg.solve`):

$$
v_a = -\frac{95}{18} = -5.278\,\text{V},
\qquad
v_b = \frac{185}{18} = 10.28\,\text{V},
\qquad
v_c = \frac{25}{36} = 0.6944\,\text{V},
\qquad
v_d = -\frac{175}{8} = -21.87\,\text{V}
$$

*Verificación.*
Las corrientes de las ramas con fuente son $i_d = (-21.875 + 5.2778 + 30)/4 = 3.3507\,\text{A}$ e $i_b = (10.278 + 5.2778 - 45)/8 = -3.6806\,\text{A}$.
LCK en $a$: llegan $3.3507 - 3.6806 = -0.3299\,\text{A}$ y salen hacia el centro $-5.2778/16 = -0.3299\,\text{A}$.
Balance de potencia: la fuente de 30 V, recorrida de $-$ a $+$ por 3.3507 A, entrega 100.52 W, y la de 45 V, por la que suben 3.6806 A hacia su terminal $+$, entrega 165.63 W: en total, 266.15 W.
Los ocho resistores absorben, con $p = v^2/R$ o $p = Ri^2$ sobre cada uno, 266.15 W.
