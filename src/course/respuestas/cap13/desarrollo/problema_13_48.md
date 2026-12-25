*Planteo.*
En la figura 13.113, la fuente $100\angle 0^\circ\,\text{V}$ ($+$ arriba) envía $\mathbf{I}_1$ por el resistor de 8 Ω al borne superior del primario de un transformador ideal 2:1, con los dos puntos arriba.
Los bornes inferiores de los dos devanados están unidos en un nodo $m$, que llega a la línea inferior por el capacitor de $-j4\,\Omega$, con $\mathbf{I}_x$ hacia abajo.
Del borne superior del secundario, $\mathbf{I}_2$ recorre el resistor de 10 Ω y la bobina de $j6\,\Omega$ y vuelve por la línea inferior.
Se pide $\mathbf{I}_x$.

*Ecuaciones.*
La relación 2:1 da $n = N_2/N_1 = 1/2$.
Con los dos puntos arriba, las tensiones de los devanados (con el $+$ en el punto, medidas desde $m$) cumplen $\mathbf{V}_2 = n\mathbf{V}_1 = \mathbf{V}_1/2$.
$\mathbf{I}_1$ entra por el punto del primario e $\mathbf{I}_2$ sale por el del secundario, así que $\mathbf{I}_1 = n\mathbf{I}_2$, es decir, $\mathbf{I}_2 = 2\mathbf{I}_1$.
Los dos lados comparten el capacitor, de modo que no se puede reflejar: se plantean las mallas.
Por el capacitor baja $\mathbf{I}_x = \mathbf{I}_1 - \mathbf{I}_2$, y la tensión del nodo $m$ es $\mathbf{V}_m = -j4\,\mathbf{I}_x$:

$$
\begin{aligned}
100 &= 8\,\mathbf{I}_1 + \mathbf{V}_1 - j4\,(\mathbf{I}_1 - \mathbf{I}_2) \\
\mathbf{V}_2 - j4\,(\mathbf{I}_1 - \mathbf{I}_2) &= (10 + j6)\,\mathbf{I}_2
\end{aligned}
$$

*Solución.*
Con $\mathbf{I}_2 = 2\mathbf{I}_1$, la corriente del capacitor es $\mathbf{I}_x = -\mathbf{I}_1$, y la segunda ecuación da $\mathbf{V}_1 = 2\,[(20 + j12)\,\mathbf{I}_1 - j4\,\mathbf{I}_1] = (40 + j16)\,\mathbf{I}_1$.
En la primera:

$$
100 = (8 + 40 + j16 + j4)\,\mathbf{I}_1 = (48 + j20)\,\mathbf{I}_1,
\qquad
\mathbf{I}_1 = 1.77515 - j0.739645 = 1.92308\angle -22.6199^\circ\,\text{A}
$$

$$
\mathbf{I}_2 = 3.84615\angle -22.6199^\circ\,\text{A},
\qquad
\mathbf{I}_x = \mathbf{I}_1 - \mathbf{I}_2 = -1.77515 + j0.739645 = 1.92308\angle 157.380^\circ\,\text{A}
$$

Las tensiones de los devanados son $\mathbf{V}_1 = 82.8487\angle -0.818455^\circ\,\text{V}$ y $\mathbf{V}_2 = 41.4243\angle -0.818455^\circ\,\text{V}$.

*Verificación.*
Balance de potencia: la fuente entrega $100\,\mathbf{I}_1^* = 177.515 + j73.9645\,\text{VA}$ (en W y var si el fasor es eficaz).
Los resistores disipan $8 \cdot 1.92308^2 + 10 \cdot 3.84615^2 = 29.5858 + 147.929 = 177.515\,\text{W}$; la bobina absorbe $6 \cdot 3.84615^2 = 88.7574\,\text{var}$ y el capacitor $-4 \cdot 1.92308^2 = -14.7929\,\text{var}$, que suman $73.9645\,\text{var}$.
El transformador no absorbe potencia: $\mathbf{V}_1\mathbf{I}_1^* = \mathbf{V}_2\mathbf{I}_2^* = 147.929 + j59.1716\,\text{VA}$.
La netlist de la caja simula el circuito y da el mismo fasor.
