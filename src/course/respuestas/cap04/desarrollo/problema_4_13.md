*Planteo.*
La fuente de 2 A sube por la izquierda hasta el nodo $N$, del que baja el resistor de 10 Ω.
De $N$ salen hacia el nodo derecho $R$ la fuente de 4 A (por arriba, con la flecha hacia $R$) y la rama del resistor de 8 Ω con la fuente de 12 V, cuyo $+$ está del lado del resistor; se llama $P$ al nodo entre los dos.
Del nodo $R$ baja el resistor de 5 Ω, sobre el que está $v_o$ con el $+$ arriba.
Por superposición se suman los aportes de las tres fuentes.

*Ecuaciones.*
Fuente de 2 A sola: su corriente se reparte entre el resistor de 10 Ω y la rama de $8 + 5 = 13\,\Omega$:

$$
v_o' = 5 \cdot 2 \cdot \frac{10}{10 + 13}
$$

Fuente de 4 A sola: entra a $R$ y vuelve a $N$ por dos caminos, el resistor de 8 Ω y la serie de 5 Ω y 10 Ω (15 Ω):

$$
v_o'' = 5 \cdot 4 \cdot \frac{8}{8 + 15}
$$

Fuente de 12 V sola: queda un lazo de $8 + 10 + 5 = 23\,\Omega$; la corriente sale por el $+$, recorre el resistor de 8 Ω y el de 10 Ω y sube por el de 5 Ω hasta $R$:

$$
v_o''' = -5 \cdot \frac{12}{23}
$$

*Solución.*
$v_o' = 100/23 = 4.3478\,\text{V}$, $v_o'' = 160/23 = 6.9565\,\text{V}$ y $v_o''' = -60/23 = -2.6087\,\text{V}$.
La suma es

$$
v_o = \frac{100 + 160 - 60}{23} = \frac{200}{23} = 8.6957\,\text{V}
$$

*Verificación.*
Por análisis nodal con las tres fuentes, con $v_P = v_R + 12$, la corriente del resistor de 8 Ω de $N$ a $P$ es $(v_N - v_R - 12)/8$ y sigue por la fuente de 12 V hasta $R$; la LCK en $N$ y en $R$ queda

$$
\begin{bmatrix} 0.225 & -0.125 \\ -0.125 & 0.325 \end{bmatrix}
\begin{bmatrix} v_N \\ v_R \end{bmatrix}
=
\begin{bmatrix} 2 - 4 + 1.5 \\ 4 - 1.5 \end{bmatrix}
$$

y da $v_N = 2.6087\,\text{V}$ y $v_R = v_o = 8.6957\,\text{V}$.
