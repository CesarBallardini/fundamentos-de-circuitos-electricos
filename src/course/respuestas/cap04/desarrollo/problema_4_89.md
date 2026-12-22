*Planteo.*
El puente tiene los vértices $T$ (arriba), $L$ (izquierda), $N$ (derecha) y $B$ (abajo): 10 kΩ de $T$ a $L$, 20 kΩ de $T$ a $N$, 12 kΩ de $L$ a $B$ y 15 kΩ de $N$ a $B$.
La fuente de 12 V tiene el $+$ unido a $T$ y el $-$ unido a $B$; $R_L$ une $L$ y $N$.
a) $R_L$ se reemplaza por un amperímetro ideal (un cortocircuito); b) la fuente pasa a la diagonal $L$-$N$, con el $+$ en $L$, y el amperímetro a la diagonal $T$-$B$.
Las resistencias van en kΩ y las corrientes en mA.

*Ecuaciones.*
a) Con $B$ como referencia y $L$ unido a $N$ en un nodo $x$, la LCK en $x$ y la lectura (de $L$ a $N$) son

$$
\frac{12 - v_x}{10} + \frac{12 - v_x}{20} = \frac{v_x}{12} + \frac{v_x}{15},
\qquad
i_A = \frac{12 - v_x}{10} - \frac{v_x}{12}
$$

b) Con $T$ unido a $B$ (la referencia) y $v_L = v_N + 12$, la LCK en el supernodo $\{L, N\}$ y la lectura (de $T$ a $B$) son

$$
\frac{v_L}{10} + \frac{v_L}{12} + \frac{v_N}{20} + \frac{v_N}{15} = 0,
\qquad
i_A = \frac{v_L}{10} + \frac{v_N}{20}
$$

*Solución.*
a) $1.8 - 0.15\,v_x = 0.15\,v_x$, así que $v_x = 6\,\text{V}$ e $i_A = 0.6 - 0.5 = 0.1\,\text{mA} = 100\,\mu\text{A}$.
b) $0.183333\,(v_N + 12) + 0.116667\,v_N = 0$, así que $v_N = -7.33333\,\text{V}$, $v_L = 4.66667\,\text{V}$ e $i_A = 0.466667 - 0.366667 = 0.1\,\text{mA} = 100\,\mu\text{A}$.
Las dos lecturas coinciden, como anticipa el teorema de reciprocidad.

*Verificación.*
a) Por Thevenin entre $L$ y $N$: $v_L = 12 \cdot 12/22 = 6.54545\,\text{V}$, $v_N = 12 \cdot 15/35 = 5.14286\,\text{V}$, $V_{Th} = 1.40260\,\text{V}$ y $R_{Th} = 10 \parallel 12 + 20 \parallel 15 = 14.0260\,\text{k}\Omega$; la corriente de cortocircuito es $1.40260/14.0260 = 0.1\,\text{mA}$.
b) LCK en $B$: llegan $4.66667/12 = 0.388889\,\text{mA}$ desde $L$ y 0.1 mA por el amperímetro, y salen $7.33333/15 = 0.488889\,\text{mA}$ hacia $N$.
