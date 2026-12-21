*Planteo.*
Cada línea de la lista da un elemento, sus dos nodos y su valor; el nodo 0 es la referencia.
El esquema del bloque es la red trazada: $R_1 = 2\,\text{k}\Omega$ une los nodos 1 y 2, $R_5 = 3\,\text{k}\Omega$ los nodos 1 y 3, y $R_4 = 6\,\text{k}\Omega$ los nodos 3 y 4; $R_2 = 4\,\text{k}\Omega$ baja del nodo 2 y $R_3 = 8\,\text{k}\Omega$ del nodo 3.
`V_VS 4 0 DC 100` es una fuente de 100 V con el $+$ en el nodo 4, y `I_IS 0 1 DC 4` lleva 4 A desde tierra hacia el nodo 1 (en SPICE la corriente circula por dentro de la fuente del primer nodo al segundo).
`E_E1 3 2 1 3 3` es una fuente de tensión controlada por tensión, con el $+$ en el nodo 3 y el $-$ en el 2, que vale $3(v_1 - v_3)$.
`F_F1 1 3 VF_F1 2` es una fuente de corriente controlada por corriente, del nodo 1 al 3, que vale el doble de la corriente $i_F$ de la fuente de 0 V `VF_F1`; esa fuente va del nodo 5 a tierra.

*Ecuaciones.*
El nodo 5 no tiene ninguna otra conexión, así que por `VF_F1` no circula corriente: $i_F = 0$ y $F_1$ no aporta.
Con $v_4 = 100\,\text{V}$ y $E_1$ uniendo los nodos 2 y 3 en un supernodo, se trabaja en kΩ, mA y V (4 A = 4000 mA):

$$
\begin{aligned}
\text{nodo 1:}\quad & \frac{v_1 - v_2}{2} + \frac{v_1 - v_3}{3} = 4000 \\
\text{supernodo 2–3:}\quad & \frac{v_2 - v_1}{2} + \frac{v_2}{4} + \frac{v_3}{8} + \frac{v_3 - 100}{6} + \frac{v_3 - v_1}{3} = 0 \\
E_1\text{:}\quad & v_3 - v_2 = 3(v_1 - v_3) \quad\Rightarrow\quad v_2 = 4v_3 - 3v_1
\end{aligned}
$$

*Solución.*
En el nodo 1, con $v_2 = 4v_3 - 3v_1$, queda $2(v_1 - v_3) + (v_1 - v_3)/3 = 4000$, es decir $v_1 - v_3 = 12000/7 = 1714.29\,\text{V}$.
La suma de las dos LCK es la del corte que separa la tierra: $v_2/4 + v_3/8 + (v_3 - 100)/6 = 4000$.
Con $v_2 = v_3 - 36000/7$ y multiplicada por 24, da $13 v_3 = 96400 + 216000/7$:

$$
v_3 = \frac{890800}{91} = 9789\,\text{V},
\qquad
v_1 = \frac{1046800}{91} = 11503\,\text{V} \approx 1.15 \times 10^{4}\,\text{V},
\qquad
v_2 = \frac{422800}{91} = 4646\,\text{V}
$$

y $v_4 = 100\,\text{V}$.
Las tensiones son de kilovolts porque una fuente de 4 A alimenta resistencias de kilohms.

*Verificación.*
LCK en el nodo 1: por $R_1$ salen $6857.14/2000 = 3.4286\,\text{A}$ y por $R_5$, $1714.29/3000 = 0.5714\,\text{A}$, que suman los 4 A de la fuente.
A tierra bajan $4646.15/4000 + 9789.01/8000 + 9689.01/6000 = 1.1615 + 1.2236 + 1.6148 = 4\,\text{A}$.
Balance de potencia: la fuente de 4 A entrega $4 \cdot 11503.3 = 46013.2\,\text{W}$ y $E_1$, que lleva $3.4286 - 1.1615 = 2.2670\,\text{A}$ del nodo 2 al 3, entrega $2.2670 \cdot 5142.86 = 11659.0\,\text{W}$; la fuente de 100 V recibe 1.6148 A por su $+$ y absorbe 161.5 W.
Los resistores absorben $23510.2 + 979.6 + 5396.7 + 11978.1 + 15646.2 = 57510.7\,\text{W}$ ($R_1$, $R_5$, $R_2$, $R_3$, $R_4$), y $46013.2 + 11659.0 - 161.5 = 57510.7\,\text{W}$.
La simulación de la pestaña SPICE de la caja de código da las mismas tensiones.
