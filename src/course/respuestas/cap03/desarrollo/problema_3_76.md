*Planteo.*
Es el circuito del problema 3.27, que se describe a ngspice con una línea por elemento; los nodos $v_1$, $v_2$ y $v_3$ son los nodos 1, 2 y 3, y la línea inferior es el nodo 0.
Los elementos están dados por su conductancia, y ngspice pide resistencias: cada $G$ pasa a $1/G$ (2 S → 0.5 Ω, 1 S → 1 Ω, 4 S → 0.25 Ω).
Las fuentes de 2 A y de 4 A entran a $v_1$ y a $v_3$ desde tierra.
La fuente dependiente $i_o$ lleva corriente de $v_1$ a $v_3$ y vale la corriente que baja por la conductancia de 4 S de $v_2$, $i_o = 4v_2$: es una fuente de corriente controlada por tensión, `Gio 1 3 2 0 4`, de 4 S.

*Ecuaciones.*
ngspice resuelve las LCK de los tres nodos (análisis `.op`); escritas con las corrientes que salen, en S, A y V:

$$
\begin{aligned}
v_1\text{:}\quad & 2v_1 + (v_1 - v_2) + 4(v_1 - v_3) + 4v_2 = 2 \\
v_2\text{:}\quad & (v_2 - v_1) + 4v_2 + (v_2 - v_3) = 0 \\
v_3\text{:}\quad & 2v_3 + (v_3 - v_2) + 4(v_3 - v_1) - 4v_2 = 4
\end{aligned}
\quad\Rightarrow\quad
\begin{bmatrix} 7 & 3 & -4 \\ -1 & 6 & -1 \\ -4 & -5 & 7 \end{bmatrix}
\begin{bmatrix} v_1 \\ v_2 \\ v_3 \end{bmatrix}
=
\begin{bmatrix} 2 \\ 0 \\ 4 \end{bmatrix}
$$

*Solución.*
El determinante es 176, y la solución, igual a la que informa ngspice:

$$
v_1 = \frac{79}{88} = 0.8977\,\text{V},
\qquad
v_2 = \frac{3}{8} = 0.375\,\text{V},
\qquad
v_3 = \frac{119}{88} = 1.352\,\text{V}
$$

*Verificación.*
LCK en $v_2$: $-0.8977 + 6 \cdot 0.375 - 1.3523 = 0$.
Balance de potencia: las fuentes de 2 A y de 4 A entregan $2 \cdot 0.8977 + 4 \cdot 1.3523 = 1.7955 + 5.4091 = 7.2045\,\text{W}$, y la dependiente, que lleva $i_o = 1.5\,\text{A}$ de $v_1$ a $v_3$, $1.5 \cdot 0.4545 = 0.6818\,\text{W}$: en total, 7.8864 W.
Las conductancias absorben $G v^2$: $1.6118 + 3.6573 + 0.2732 + 0.9551 + 0.5625 + 0.8264 = 7.8864\,\text{W}$ (2 S en $v_1$ y en $v_3$, 1 S de $v_1$ a $v_2$ y de $v_2$ a $v_3$, 4 S en $v_2$ y 4 S de $v_1$ a $v_3$).
