*Planteo.*
Se toma la línea inferior como referencia.
El nodo $S$ es el terminal $+$ de la fuente de 50 V; de él sale el resistor de 10 Ω, por el que circula $i_x$ hacia el nodo superior $T$.
El nodo $N$, en el medio, tiene el resistor de 2 Ω a tierra, sobre el que se mide $v_x$, y de él suben hacia $T$ la fuente de 3 A y la fuente dependiente $v_x/4$.
De $T$ baja el resistor de 5 Ω hasta el nodo $U$, terminal $+$ de la fuente dependiente $4i_x$, que tiene el $-$ en tierra.
Las incógnitas son $v_x = v_N$ y $v_T$; $v_S = 50\,\text{V}$ y $v_U = 4 i_x$ quedan fijadas por las fuentes.

*Ecuaciones.*
LCK en $N$, con las corrientes que salen (por el resistor y por las dos fuentes hacia $T$):

$$
\frac{v_x}{2} + 3 + \frac{v_x}{4} = 0
$$

LCK en $T$: llegan $i_x$ y la corriente de las dos fuentes, y sale la del resistor de 5 Ω:

$$
i_x + 3 + \frac{v_x}{4} = \frac{v_T - 4 i_x}{5},
\qquad
i_x = \frac{50 - v_T}{10}
$$

*Solución.*
La primera ecuación da $\tfrac{3}{4} v_x = -3$:

$$
v_x = -4\,\text{V}
$$

Las fuentes de $N$ llevan entonces $3 - 1 = 2\,\text{A}$ hacia $T$.
Con $v_T = 50 - 10 i_x$, la LCK en $T$ queda $5 i_x + 10 = 50 - 10 i_x - 4 i_x$, es decir $19 i_x = 40$:

$$
i_x = \frac{40}{19} = 2.105\,\text{A}
$$

y $v_T = 50 - 21.0526 = 28.9474\,\text{V}$, $v_U = 4 i_x = 8.4211\,\text{V}$.

*Verificación.*
Por el resistor de 5 Ω bajan $(28.9474 - 8.4211)/5 = 4.1053\,\text{A}$, que es $i_x + 2$: la LCK en $T$ se cumple.
Balance de potencia: la fuente de 50 V entrega $50 \cdot 2.1053 = 105.26\,\text{W}$ y la de 3 A, que lleva su corriente de $-4\,\text{V}$ a $28.947\,\text{V}$, entrega $3 \cdot 32.947 = 98.84\,\text{W}$: en total, 204.11 W.
La fuente $v_x/4 = -1\,\text{A}$ lleva en realidad 1 A de $T$ a $N$ y absorbe $32.95\,\text{W}$; la fuente $4i_x$ recibe 4.1053 A por su terminal $+$ y absorbe $8.4211 \cdot 4.1053 = 34.57\,\text{W}$.
Los resistores absorben $10 \cdot 2.1053^2 + 4^2/2 + 5 \cdot 4.1053^2 = 44.32 + 8 + 84.27 = 136.59\,\text{W}$, y $32.95 + 34.57 + 136.59 = 204.11\,\text{W}$.
