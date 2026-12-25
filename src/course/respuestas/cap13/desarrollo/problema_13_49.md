*Planteo.*
En la figura 13.114, la fuente $12\cos 2t\,\text{V}$ ($+$ arriba) llega por el resistor de 2 Ω al nodo 1, borne superior del primario de un transformador ideal 1:3 con el punto del primario arriba y el del secundario abajo.
El borne superior del secundario es el nodo 2, del que baja el resistor de 6 Ω; el capacitor de $\tfrac{1}{20}\,\text{F}$ une el nodo 1 con el nodo 2 por arriba y lleva $i_x$ de izquierda a derecha.
Los dos devanados van a la línea inferior común.
Se pide $i_x$.

*Ecuaciones.*
A $\omega = 2\,\text{rad/s}$ el capacitor es $1/(j2 \cdot \tfrac{1}{20}) = -j10\,\Omega$; la fuente es $12\angle 0^\circ\,\text{V}$ (pico).
Con $n = 3$, la tensión del secundario con el $+$ en su punto (abajo) es $3\mathbf{V}_1$, de modo que el nodo 2 está a $\mathbf{V}_2 = -3\mathbf{V}_1$.
Si $\mathbf{I}_1$ entra por el punto del primario, la corriente que sale del secundario por su borne superior (el que no tiene punto) es $-\mathbf{I}_1/3$: así $\mathbf{V}_2\,(-\mathbf{I}_1/3)^* = \mathbf{V}_1\mathbf{I}_1^*$, sin pérdidas.
El capacitor une los dos lados y ve $\mathbf{V}_1 - \mathbf{V}_2 = 4\mathbf{V}_1$; las leyes de nodos en 1 y 2 son

$$
\begin{aligned}
\frac{12 - \mathbf{V}_1}{2} &= \mathbf{I}_1 + \frac{4\mathbf{V}_1}{-j10} \\
-\frac{\mathbf{I}_1}{3} + \frac{4\mathbf{V}_1}{-j10} &= \frac{-3\mathbf{V}_1}{6}
\end{aligned}
$$

*Solución.*
La segunda da $\mathbf{I}_1 = 3\,(0.5 + j0.4)\,\mathbf{V}_1 = (1.5 + j1.2)\,\mathbf{V}_1$; en la primera, $6 = (0.5 + 1.5 + j1.2 + j0.4)\,\mathbf{V}_1 = (2 + j1.6)\,\mathbf{V}_1$:

$$
\mathbf{V}_1 = 1.82927 - j1.46341 = 2.34261\angle -38.6598^\circ\,\text{V},
\qquad
\mathbf{I}_1 = 4.5\angle 0^\circ\,\text{A}
$$

$$
\mathbf{I}_x = \frac{4\mathbf{V}_1}{-j10} = 0.585366 + j0.731707 = 0.937043\angle 51.3402^\circ\,\text{A},
\qquad
i_x(t) = 0.937\cos(2t + 51.34^\circ)\,\text{A}
$$

*Verificación.*
Balance de potencia (pico): la corriente de la fuente es $(12 - \mathbf{V}_1)/2 = 5.13774\angle 8.1878^\circ\,\text{A}$ y la fuente entrega $\tfrac{1}{2} \cdot 12 \cdot 5.13774\angle -8.1878^\circ = 30.5122 - j4.39024\,\text{VA}$.
Los resistores disipan $\tfrac{1}{2} \cdot 2 \cdot 5.13774^2 + \tfrac{1}{2}\,|\mathbf{V}_2|^2/6 = 26.3963 + 4.11585 = 30.5122\,\text{W}$, con $|\mathbf{V}_2| = 7.02782\,\text{V}$, y el capacitor absorbe $-\tfrac{1}{2} \cdot 10 \cdot 0.937043^2 = -4.39024\,\text{var}$.
El transformador no absorbe potencia: $\mathbf{V}_1\mathbf{I}_1^* = \mathbf{V}_2\,(-\mathbf{I}_1/3)^* = 8.23171 - j6.58537\,\text{VA}$.
La netlist de la caja simula el circuito y da el mismo fasor.
