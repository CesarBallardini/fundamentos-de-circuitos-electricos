*Planteo.*
Con la línea inferior como referencia, se llama $A$ al nodo superior izquierdo, $B$ al central y $C$ al derecho.
De $A$ baja el resistor de 2 Ω, cuya tensión es $v_o = v_A$; el resistor de 3 Ω une $A$ con $B$ y el de 5 Ω une $B$ con $C$.
De $B$ baja la fuente de 3 V (terminal $+$ arriba) en serie con el resistor de 1 Ω.
La fuente dependiente fija $v_C = 4v_o$ respecto de tierra, así que $C$ no necesita ecuación y quedan dos incógnitas, $v_A$ y $v_B$.

*Ecuaciones.*
LCK en $A$ y en $B$, con las corrientes que salen de cada nodo; la rama de $B$ lleva hacia abajo $(v_B - 3)/1$:

$$
\begin{aligned}
\text{nodo } A\text{:}\quad & \frac{v_A}{2} + \frac{v_A - v_B}{3} = 0 \\
\text{nodo } B\text{:}\quad & \frac{v_B - v_A}{3} + \frac{v_B - 3}{1} + \frac{v_B - 4v_A}{5} = 0
\end{aligned}
$$

*Solución.*
La primera ecuación, multiplicada por 6, da $5v_A = 2v_B$, es decir $v_B = 2.5\,v_A$.
La segunda, multiplicada por 15, queda $23v_B - 17v_A = 45$; con $v_B = 2.5\,v_A$ resulta $40.5\,v_A = 45$:

$$
v_o = v_A = \frac{10}{9} = 1.111\,\text{V},
\qquad
v_B = \frac{25}{9} = 2.778\,\text{V},
\qquad
v_C = \frac{40}{9} = 4.444\,\text{V}
$$

*Verificación.*
Por el resistor de 5 Ω llegan a $B$ $(40/9 - 25/9)/5 = 1/3\,\text{A}$ y por la rama de la fuente de 3 V suben $(3 - 25/9)/1 = 2/9\,\text{A}$; los $5/9\,\text{A}$ que suman pasan por el de 3 Ω a $A$ y bajan por el de 2 Ω, $(10/9)/2 = 5/9\,\text{A}$.
Balance de potencia: la fuente de 3 V entrega $3 \cdot 2/9 = 0.6667\,\text{W}$ y la dependiente, $(40/9)(1/3) = 1.481\,\text{W}$; en total, $58/27 = 2.148\,\text{W}$.
Los resistores absorben $2(5/9)^2 + 3(5/9)^2 + 1(2/9)^2 + 5(1/3)^2 = (50 + 75 + 4 + 45)/81 = 174/81 = 2.148\,\text{W}$.
