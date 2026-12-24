*Planteo.*
En la figura 10.55, una fuente de tensión controlada de $4\mathbf{V}_x$ ($+$ arriba) fija el nodo $A$ de la izquierda; de $A$ sale el resistor de 20 Ω hasta el nodo $B$, al que la fuente de $3\angle 0^\circ\,\text{A}$ inyecta su corriente desde la línea inferior.
De $B$ sale la reactancia de $j10\,\Omega$ hacia el nodo $C$, del que baja el resistor de 20 Ω con $\mathbf{V}_x$ ($+$ arriba).
Se pide $\mathbf{V}_x$.

*Ecuaciones.*
Con la línea inferior como referencia, $\mathbf{V}_A = 4\mathbf{V}_x$ y $\mathbf{V}_C = \mathbf{V}_x$.
La rama de $j10\,\Omega$ y 20 Ω lleva la corriente $\mathbf{V}_x/20$, así que

$$
\mathbf{V}_B = \mathbf{V}_x\,\frac{20 + j10}{20} = (1 + j0.5)\,\mathbf{V}_x
$$

y la LCK en $B$ es

$$
\frac{4\mathbf{V}_x - \mathbf{V}_B}{20} + 3 = \frac{\mathbf{V}_x}{20}
$$

*Solución.*
Al sustituir $\mathbf{V}_B$ y multiplicar por 20: $(4 - 1 - j0.5)\,\mathbf{V}_x - \mathbf{V}_x = -60$, es decir, $(2 - j0.5)\,\mathbf{V}_x = -60$:

$$
\mathbf{V}_x = \frac{-60}{2 - j0.5} = -28.2353 - j7.05882 = 29.1043\angle -165.964^\circ\,\text{V}
$$

con $\mathbf{V}_A = -112.941 - j28.2353\,\text{V}$ y $\mathbf{V}_B = -24.7059 - j21.1765\,\text{V}$.

*Verificación.*
Balance de potencia compleja.
Por el resistor de la izquierda circula, de $A$ a $B$, $(\mathbf{V}_A - \mathbf{V}_B)/20 = -4.41176 - j0.352941\,\text{A}$, la corriente que sale por el $+$ de la fuente controlada; ésta entrega $\tfrac{1}{2}\mathbf{V}_A(-4.41176 - j0.352941)^* = 254.118 + j42.3529\,\text{VA}$, y la fuente de corriente, $\tfrac{1}{2}\mathbf{V}_B \cdot 3 = -37.0588 - j31.7647\,\text{VA}$.
En total entregan $217.059 + j10.5882\,\text{VA}$.
Los resistores disipan $\tfrac{1}{2} \cdot 20\,(4.42586^2 + 1.45521^2) = 217.059\,\text{W}$, y el inductor absorbe $\tfrac{1}{2} \cdot 10 \cdot 1.45521^2 = 10.5882\,\text{var}$.
La netlist de la caja simula el circuito y da el mismo fasor.
