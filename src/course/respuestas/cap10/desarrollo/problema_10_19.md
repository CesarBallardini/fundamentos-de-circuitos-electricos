*Planteo.*
En la figura 10.68, la fuente de $12\angle 0^\circ\,\text{V}$ está entre el nodo $L$ de la izquierda ($+$) y el nodo central $M$ ($-$).
De $L$ baja el resistor de 2 Ω, con $\mathbf{V}_o$ ($+$ arriba), y por arriba sale la reactancia de $j2\,\Omega$ hasta el nodo $R$ de la derecha; de $M$ baja la reactancia de $-j4\,\Omega$ y sale el resistor de 4 Ω hacia $R$.
La fuente de corriente controlada $0.2\mathbf{V}_o$ sube desde la línea inferior hacia $R$.
Se pide $\mathbf{V}_o$ con el análisis nodal.

*Ecuaciones.*
$L$ y $M$ forman un supernodo, con $\mathbf{V}_L - \mathbf{V}_M = 12$ y $\mathbf{V}_o = \mathbf{V}_L$.
LCK en el supernodo y en $R$:

$$
\frac{\mathbf{V}_L}{2} + \frac{\mathbf{V}_M}{-j4} + \frac{\mathbf{V}_L - \mathbf{V}_R}{j2} + \frac{\mathbf{V}_M - \mathbf{V}_R}{4} = 0,
\qquad
\frac{\mathbf{V}_L - \mathbf{V}_R}{j2} + \frac{\mathbf{V}_M - \mathbf{V}_R}{4} + 0.2\mathbf{V}_L = 0
$$

*Solución.*
Al restar la segunda ecuación de la primera desaparece $\mathbf{V}_R$:

$$
0.5\mathbf{V}_L + j0.25\mathbf{V}_M - 0.2\mathbf{V}_L = 0
\quad\Rightarrow\quad
0.3\mathbf{V}_L + j0.25(\mathbf{V}_L - 12) = 0
$$

$$
\mathbf{V}_o = \mathbf{V}_L = \frac{j3}{0.3 + j0.25} = 4.91803 + j5.90164 = 7.68221\angle 50.1944^\circ\,\text{V}
$$

Con $\mathbf{V}_M = -7.08197 + j5.90164\,\text{V}$, la segunda ecuación da $\mathbf{V}_R = 1.41639 + j3.61967\,\text{V}$.

*Verificación.*
Balance de potencia compleja.
La LCK en $L$ da la corriente que entra por el $+$ de la fuente de tensión: $-(\mathbf{V}_L/2 + (\mathbf{V}_L - \mathbf{V}_R)/(j2)) = -3.6 - j1.2\,\text{A}$, así que la fuente entrega $-\tfrac{1}{2} \cdot 12\,(-3.6 - j1.2)^* = 21.6 - j7.2\,\text{VA}$; la fuente controlada entrega $\tfrac{1}{2}\mathbf{V}_R(0.2\mathbf{V}_L)^* = 2.83279 + j0.944262\,\text{VA}$.
En total, $24.4328 - j6.25574\,\text{VA}$: los resistores disipan $\tfrac{1}{2} \cdot 7.68221^2/2 + \tfrac{1}{2}|\mathbf{V}_M - \mathbf{V}_R|^2/4 = 24.4328\,\text{W}$ y las reactancias absorben $-6.25574\,\text{var}$.
La netlist de la caja simula el circuito y da el mismo fasor.
