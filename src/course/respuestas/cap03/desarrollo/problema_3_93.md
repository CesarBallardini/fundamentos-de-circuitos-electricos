*Planteo.*
Errata del enunciado: remite al «ejercicio 3.11» sin decir si es el ejemplo o el problema; se toma el ejemplo 3.11, que el libro resuelve con PSpice (el problema 3.11 ya se resolvió a mano más arriba).
El circuito es el de la figura 3.34, con la línea inferior como referencia.
La fuente de 24 V ($+$ arriba) y el resistor de 4 Ω llegan al nodo $A$, del que baja el resistor de 2 Ω por el que circula $i_1$.
De $A$ a $B$ hay dos ramas: por arriba, el resistor de 1 Ω; abajo, el resistor de 2 Ω en serie con la fuente dependiente $3v_o$, que tiene el $+$ del lado de $B$.
De $B$ bajan el resistor de 8 Ω, con $i_2$, y el de 4 Ω, con $i_3$; $v_o$ es la tensión de este último, así que $v_o = v_B$.

*Ecuaciones.*
El punto entre el resistor de 2 Ω y la fuente dependiente está a $v_B - 3v_o = -2v_B$, así que por esa rama circulan $(v_A + 2v_B)/2$ de $A$ a $B$.
LCK en $A$ y en $B$, con las corrientes que salen:

$$
\begin{aligned}
A\text{:}\quad & \frac{v_A - 24}{4} + \frac{v_A}{2} + \frac{v_A + 2v_B}{2} + \frac{v_A - v_B}{1} = 0 \\
B\text{:}\quad & \frac{v_B - v_A}{1} + \frac{v_B}{8} + \frac{v_B}{4} - \frac{v_A + 2v_B}{2} = 0
\end{aligned}
$$

*Solución.*
En la ecuación de $A$ los términos en $v_B$ se anulan: $2.25\, v_A = 6$, es decir $v_A = 8/3\,\text{V}$.
La de $B$ queda $0.375\, v_B = 1.5\, v_A$, así que $v_B = 4 v_A = 32/3\,\text{V}$.
Entonces

$$
i_1 = \frac{v_A}{2} = \frac{4}{3} = 1.333\,\text{A},
\qquad
i_2 = \frac{v_B}{8} = \frac{4}{3} = 1.333\,\text{A},
\qquad
i_3 = \frac{v_B}{4} = \frac{8}{3} = 2.667\,\text{A}
$$

que son los valores que el libro obtiene con PSpice.

*Verificación.*
LCK en $A$: llegan $(24 - 8/3)/4 = 5.333\,\text{A}$ desde la fuente; salen $i_1 = 1.333\,\text{A}$, 12 A por la rama de la fuente dependiente y $-8\,\text{A}$ por el resistor de 1 Ω (8 A vuelven de $B$ a $A$): $1.333 + 12 - 8 = 5.333\,\text{A}$.
Balance de potencia: la fuente de 24 V entrega $24 \cdot 5.333 = 128\,\text{W}$, y la dependiente, que vale $3v_o = 32\,\text{V}$ y lleva 12 A de su $-$ a su $+$, entrega $384\,\text{W}$: en total, 512 W.
Los resistores absorben $113.78 + 3.56 + 288 + 64 + 14.22 + 28.44 = 512\,\text{W}$ (4 Ω, 2 Ω de $i_1$, 2 Ω en serie con la fuente, 1 Ω, 8 Ω y 4 Ω).
