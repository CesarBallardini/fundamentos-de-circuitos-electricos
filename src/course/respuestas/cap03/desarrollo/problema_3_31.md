*Planteo.*
Las tensiones de nodo $v_1$, $v_2$ y $v_3$ se miden respecto de la línea inferior.
Al nodo $v_1$ llegan la fuente de 1 A, que le inyecta corriente, y el resistor de 4 Ω a tierra; al nodo $v_2$, el resistor de 1 Ω a tierra; al nodo $v_3$, el resistor de 4 Ω a tierra, por el que circula $I_o$ hacia abajo, y el de 2 Ω, que lo une con el terminal $+$ de la fuente de 10 V.
Entre $v_1$ y $v_3$ está el resistor superior de 1 Ω, con $v_o = v_1 - v_3$.
La fuente dependiente $4I_o$ va de $v_1$ ($-$) a $v_2$ ($+$), y la fuente dependiente $2v_o$ lleva corriente de $v_3$ hacia $v_2$.
La fuente $4I_o$ une $v_1$ y $v_2$ en un supernodo; la otra ecuación es la LCK en $v_3$.

*Ecuaciones.*
Las variables de control, en función de las tensiones de nodo:

$$
I_o = \frac{v_3}{4},
\qquad
v_o = v_1 - v_3
$$

La fuente $4I_o$ fija $v_2 - v_1 = 4I_o = v_3$.
LCK en el supernodo, con las corrientes que salen por los resistores igualadas a las que entran por las fuentes, y en $v_3$, con todas las corrientes que salen:

$$
\begin{aligned}
\text{supernodo } v_1\text{–}v_2\text{:}\quad & \frac{v_1}{4} + \frac{v_1 - v_3}{1} + \frac{v_2}{1} = 1 + 2(v_1 - v_3) \\
\text{nodo } v_3\text{:}\quad & \frac{v_3 - v_1}{1} + \frac{v_3}{4} + \frac{v_3 - 10}{2} + 2(v_1 - v_3) = 0
\end{aligned}
$$

*Solución.*
El nodo $v_3$ da $v_1 - 0.25\,v_3 = 5$, y el supernodo, $-0.75\,v_1 + v_2 + v_3 = 1$.
Con $v_2 = v_1 + v_3$, el supernodo queda $0.25\,v_1 + 2v_3 = 1$; reemplazando $v_1 = 5 + 0.25\,v_3$:

$$
1.25 + 2.0625\,v_3 = 1
\quad\Rightarrow\quad
v_3 = -\frac{0.25}{2.0625} = -\frac{4}{33} = -0.1212\,\text{V}
$$

$$
v_1 = 5 + 0.25\,v_3 = \frac{164}{33} = 4.970\,\text{V},
\qquad
v_2 = v_1 + v_3 = \frac{160}{33} = 4.848\,\text{V}
$$

Las variables de control valen $v_o = 168/33 = 5.0909\,\text{V}$ e $I_o = -1/33 = -0.030303\,\text{A}$.

*Verificación.*
LCK en $v_1$ sola, que no se usó por separado: por la fuente $4I_o$ pasan de $v_2$ a $v_1$ los $2v_o - v_2 = 10.1818 - 4.8485 = 5.3333\,\text{A}$ que la fuente $2v_o$ entrega a $v_2$ y el resistor de 1 Ω no se lleva.
En $v_1$ entran $1 + 5.3333 = 6.3333\,\text{A}$ y salen $v_1/4 + v_o = 1.2424 + 5.0909 = 6.3333\,\text{A}$.
Balance de potencia: la fuente de 1 A entrega $4.9697\,\text{W}$; la de 10 V, que entrega $(10 - v_3)/2 = 5.0606\,\text{A}$, entrega $50.606\,\text{W}$; la fuente $2v_o$, con $10.1818\,\text{A}$ que suben de $v_3$ a $v_2$, entrega $(v_2 - v_3) \cdot 10.1818 = 50.601\,\text{W}$; la fuente $4I_o$, recorrida de $+$ a $-$ por $5.3333\,\text{A}$ con una tensión negativa, entrega $0.6465\,\text{W}$.
En total, $106.82\,\text{W}$; los resistores absorben $6.174 + 23.508 + 25.917 + 0.004 + 51.219 = 106.82\,\text{W}$ (4 Ω de $v_1$, 1 Ω de $v_2$, 1 Ω superior, 4 Ω de $v_3$ y 2 Ω).
