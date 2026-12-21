*Planteo.*
La fuente $i_s$ inyecta corriente en el nodo superior izquierdo, que tiene el resistor de 30 Ω a tierra (sobre él se mide $v_o$, $+$ arriba).
De ese nodo sale el resistor de 20 Ω hacia el nodo central, donde está la fuente dependiente $5v_o$ con el terminal $-$ arriba y el $+$ en la línea inferior.
Del nodo central, el resistor de 10 Ω llega al de 40 Ω, por el que baja $i_o$.
Se toman tres lazos en sentido horario: $i_1$ el de la fuente $i_s$, $i_2$ el central (30 Ω, 20 Ω y la fuente dependiente) e $i_3$ el de la derecha (fuente dependiente, 10 Ω y 40 Ω).
La ganancia no depende del valor de $i_s$, porque el circuito es lineal y no tiene otras fuentes independientes.

*Ecuaciones.*
La fuente de corriente fija $i_1 = i_s$; por el resistor de 30 Ω bajan $i_1 - i_2$, así que $v_o = 30 (i_1 - i_2)$.
En el lazo 2, $i_2$ baja por la fuente dependiente de $-$ a $+$ (una subida de $5v_o$); en el lazo 3, $i_3$ la sube de $+$ a $-$ (una caída):

$$
\begin{aligned}
\text{lazo 2:}\quad & 20\, i_2 - 5 v_o + 30 (i_2 - i_1) = 0 \\
\text{lazo 3:}\quad & 5 v_o + 10\, i_3 + 40\, i_3 = 0
\end{aligned}
$$

*Solución.*
Con $v_o = 30(i_1 - i_2)$, el lazo 2 queda $20 i_2 - 150(i_1 - i_2) - 30(i_1 - i_2) = 0$, es decir $200 i_2 = 180 i_1$ e $i_2 = 0.9\, i_s$.
Entonces $v_o = 30 \cdot 0.1\, i_s = 3\, i_s$ y el lazo 3 da $50 i_3 = -15\, i_s$.
Como $i_3$ baja por el resistor de 40 Ω, $i_o = i_3$:

$$
\frac{i_o}{i_s} = -0.3
$$

*Verificación.*
Por análisis nodal: el nodo central está a $-5v_o$, y la LCK en el nodo de $i_s$ da

$$
i_s = \frac{v_o}{30} + \frac{v_o - (-5 v_o)}{20} = \frac{v_o}{30} + \frac{3 v_o}{10} = \frac{v_o}{3}
$$

así que $v_o = 3 i_s$ e $i_o = -5v_o/(10 + 40) = -15 i_s/50 = -0.3\, i_s$.
Balance de potencia con $i_s = 1\,\text{A}$: $v_o = 3\,\text{V}$ y el nodo central está a $-15\,\text{V}$.
La fuente $i_s$ entrega 3 W; la dependiente recibe $0.9 + 0.3 = 1.2\,\text{A}$ por su terminal $-$, a $-15\,\text{V}$, los saca por el $+$, a 0 V, y entrega $1.2 \cdot 15 = 18\,\text{W}$.
Los resistores absorben $3^2/30 + 20 \cdot 0.9^2 + 50 \cdot 0.3^2 = 0.3 + 16.2 + 4.5 = 21\,\text{W}$, lo mismo que entregan las fuentes.
