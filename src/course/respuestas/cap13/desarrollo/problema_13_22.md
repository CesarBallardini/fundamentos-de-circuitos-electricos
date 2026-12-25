*Planteo.*
En la figura 13.91, la fuente $50\angle 0^\circ\,\text{V}$ ($+$ arriba) fija el nodo $s$; de $s$, el capacitor de $-j50\,\Omega$ llega por arriba al nodo $r$, con $\mathbf{I}_o$ hacia la derecha, y de $r$ baja el resistor de 100 Ω.
Tres bobinas van al nodo central $m$: la de $j40\,\Omega$ desde $s$ (punto en $s$), la de $j60\,\Omega$ desde $r$ (punto en $r$) y la de $j80\,\Omega$ desde la línea inferior (punto abajo).
Las mutuas son $j20\,\Omega$ (40–60), $j10\,\Omega$ (40–80) y $j30\,\Omega$ (60–80); se pide $\mathbf{I}_o$.

*Ecuaciones.*
Sean $\mathbf{I}_a$, $\mathbf{I}_b$ e $\mathbf{I}_c$ las corrientes de las tres bobinas hacia $m$, desde $s$, $r$ y la referencia: las tres entran por los puntos, así que las tres mutuas suman.
Las tensiones de las bobinas, la LCK en $m$ y en $r$ son

$$
\begin{aligned}
50 - \mathbf{V}_m &= j40\,\mathbf{I}_a + j20\,\mathbf{I}_b + j10\,\mathbf{I}_c \\
\mathbf{V}_r - \mathbf{V}_m &= j20\,\mathbf{I}_a + j60\,\mathbf{I}_b + j30\,\mathbf{I}_c \\
0 - \mathbf{V}_m &= j10\,\mathbf{I}_a + j30\,\mathbf{I}_b + j80\,\mathbf{I}_c \\
\mathbf{I}_a + \mathbf{I}_b + \mathbf{I}_c &= 0 \\
\frac{50 - \mathbf{V}_r}{-j50} &= \mathbf{I}_b + \frac{\mathbf{V}_r}{100}
\end{aligned}
$$

e $\mathbf{I}_o = (50 - \mathbf{V}_r)/(-j50)$.

*Solución.*
El sistema de cinco ecuaciones da $\mathbf{V}_m = 28.0769 + j5.38462\,\text{V}$, $\mathbf{V}_r = -8.07692 + j29.6154\,\text{V}$, $\mathbf{I}_a = -0.403846 - j1.01923\,\text{A}$, $\mathbf{I}_b = 0.673077 + j0.865385\,\text{A}$ e $\mathbf{I}_c = -0.269231 + j0.153846\,\text{A}$.

$$
\mathbf{I}_o = \frac{50 - (-8.07692 + j29.6154)}{-j50} = 0.592308 + j1.16154 = 1.30384\angle 62.9814^\circ\,\text{A}
$$

*Verificación.*
Por mallas: $\mathbf{J}_A$ (fuente, $j40$, $j80$), $\mathbf{J}_B$ ($j60$, 100 Ω, $j80$) y $\mathbf{J}_C$ (capacitor, $j60$, $j40$), con las corrientes de rama $\mathbf{I}_a = \mathbf{J}_A - \mathbf{J}_C$, $\mathbf{I}_b = \mathbf{J}_C - \mathbf{J}_B$ e $\mathbf{I}_c = \mathbf{J}_B - \mathbf{J}_A$; la matriz de mallas, armada con la matriz de impedancias de las tres bobinas, da $\mathbf{J}_C = \mathbf{I}_o = 0.592308 + j1.16154\,\text{A}$.
Balance de potencia: la fuente entrega la corriente $\mathbf{I}_a + \mathbf{I}_o = 0.188462 + j0.142308\,\text{A}$, y $\operatorname{Re}(50\,(\mathbf{I}_a + \mathbf{I}_o)^*) = 9.42308$, igual a $|\mathbf{V}_r|^2/100 = 9.42308$ en el resistor (el factor $\tfrac{1}{2}$ de los fasores de pico afecta a los dos lados por igual).
La netlist de la caja simula el circuito con un elemento K por par y da la misma corriente.
