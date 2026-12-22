*Planteo.*
En la figura 6.53 (valores en µF) se llama $P$ al nodo después del capacitor de 12 que sale de $a$, $Q$ al nodo del vértice superior derecho del capacitor de 40, y $D$ a la línea inferior a la derecha del capacitor de 60; $b$ es el vértice inferior izquierdo.
Entre $P$ y $Q$ están el de 80 y el de 40; de $P$ a $b$, el de 12 vertical; de $b$ a $Q$, el de 50 oblicuo; de $Q$ a $D$, el de 30, el de 20 oblicuo y el de 10 (cuyo extremo superior se une a $Q$ por un cable); y de $b$ a $D$, el de 60.
Se pide la capacitancia equivalente entre $a$ y $b$.

*Ecuaciones.*
Se reduce desde la derecha con las reglas de serie (inversa de la suma de inversas) y paralelo (suma).

*Solución.*
Entre $Q$ y $D$: $30 + 20 + 10 = 60$; en serie con el de 60 hasta $b$: 30; en paralelo con el de 50: 80 entre $Q$ y $b$.
Entre $P$ y $Q$: $80 + 40 = 120$; en serie con los 80 hasta $b$: $120 \cdot 80/200 = 48$; en paralelo con el de 12: 60 entre $P$ y $b$.
En serie con el de 12 de la entrada:

$$
C_{eq} = \frac{12 \cdot 60}{12 + 60} = 10\,\mu\text{F}
$$

*Verificación.*
Análisis nodal con 1 V en $a$ y $b$ como referencia, con las capacitancias como pesos de rama:

$$
\begin{aligned}
144\,v_P - 120\,v_Q &= 12 \\
-120\,v_P + 230\,v_Q - 60\,v_D &= 0 \\
-60\,v_Q + 120\,v_D &= 0
\end{aligned}
$$

da $v_P = 1/6$, $v_Q = 0.1$ y $v_D = 0.05\,\text{V}$; la carga que entra por $a$ es $12\,(1 - 1/6) = 10\,\mu\text{C}$, es decir 10 µF.
