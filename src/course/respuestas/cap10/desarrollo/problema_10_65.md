*Planteo.*
En la figura 10.108, el capacitor de 1/4 F baja a la referencia desde el nodo izquierdo, del que sale el resistor de 2 Ω hasta el nodo $M$; de $M$ baja el inductor de 4 H con $i_o$ hacia abajo.
De $M$ sale la fuente de $5\cos 2t\,\text{V}$ ($+$ del lado de $M$) hasta el nodo $T$, del que baja el capacitor de 1/2 F.
Se pide $i_o$ con el teorema de Norton aplicado al inductor.

*Ecuaciones.*
A $\omega = 2\,\text{rad/s}$: $1/(j2 \cdot 1/4) = -j2\,\Omega$, $j2 \cdot 4 = j8\,\Omega$ y $1/(j2 \cdot 1/2) = -j1\,\Omega$; la fuente es $5\angle 0^\circ\,\text{V}$ y $\mathbf{V}_T = \mathbf{V}_M - 5$.
Sin el inductor y con la fuente en corto, desde $M$ se ven en paralelo la rama $2 - j2\,\Omega$ y el capacitor de $-j1\,\Omega$:

$$
\mathbf{Z}_N = (2 - j2) \parallel (-j1) = \frac{(2 - j2)(-j1)}{2 - j3} = 0.153846 - j0.769231\,\Omega
$$

Con $M$ unido a la referencia, la rama izquierda no tiene fuente y no conduce; $\mathbf{V}_T = -5\,\text{V}$, y la corriente del capacitor de $-j1\,\Omega$ llega desde $M$ a través de la fuente, así que por el corto baja

$$
\mathbf{I}_N = -\frac{-5}{-j1} = j5 = 5\angle 90^\circ\,\text{A}
$$

*Solución.*
Divisor de corriente entre $\mathbf{Z}_N$ y el inductor:

$$
\mathbf{I}_o = \mathbf{I}_N\,\frac{\mathbf{Z}_N}{\mathbf{Z}_N + j8} = j5\,\frac{0.153846 - j0.769231}{0.153846 + j7.23077} = 0.117647 - j0.529412 = 0.542326\angle -77.4712^\circ\,\text{A}
$$

$$
i_o(t) = 0.5423\cos(2t - 77.47^\circ)\,\text{A}
$$

*Verificación.*
Análisis nodal directo: con $\mathbf{V}_T = \mathbf{V}_M - 5$, la LCK en el supernodo de la fuente es $\mathbf{V}_M/(2 - j2) + \mathbf{V}_M/(j8) + (\mathbf{V}_M - 5)/(-j1) = 0$, es decir, $\mathbf{V}_M(0.25 + j1.125) = 5/(-j1) = j5$.
Da $\mathbf{V}_M = 4.23529 + j0.941176\,\text{V}$ e $\mathbf{I}_o = \mathbf{V}_M/(j8) = 0.117647 - j0.529412\,\text{A}$.
La netlist de la caja simula el circuito.
