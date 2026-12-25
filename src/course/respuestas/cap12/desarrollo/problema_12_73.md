*Planteo.*
En la figura 12.74, dos fuentes contra una línea común puesta a tierra fijan las líneas exteriores en $\mathbf{V}_t = 240\angle -60^\circ\,\text{V}$ (la superior) y $\mathbf{V}_b = 240\angle -120^\circ\,\text{V}$ (la inferior, con el + abajo), y alimentan una delta de $\mathbf{Z} = 10 + j30\,\Omega$ por rama: entre la superior y la común, entre la común y la inferior, y entre las dos exteriores.
$W_1$ y $W_2$ miden la corriente de cada línea exterior y su tensión respecto de la común.
Se piden sus lecturas.

*Ecuaciones.*
El conductor de las bobinas de tensión cruza sin puente la línea común: por la convención del libro es una unión, así que cada bobina queda entre su línea y la común.
La tensión entre las líneas exteriores es $\mathbf{V}_t - \mathbf{V}_b = 240\angle 0^\circ\,\text{V}$, de modo que las tres ramas reciben 240 V y la delta está balanceada.
La LCK en cada línea exterior da su corriente, y cada lectura es la parte real de la potencia de su par:

$$
\mathbf{I}_1 = \frac{\mathbf{V}_t}{\mathbf{Z}} + \frac{\mathbf{V}_t - \mathbf{V}_b}{\mathbf{Z}}, \qquad \mathbf{I}_2 = \frac{\mathbf{V}_b}{\mathbf{Z}} - \frac{\mathbf{V}_t - \mathbf{V}_b}{\mathbf{Z}}, \qquad W_1 = \text{Re}(\mathbf{V}_t\mathbf{I}_1^*), \qquad W_2 = \text{Re}(\mathbf{V}_b\mathbf{I}_2^*)
$$

*Solución.*
Con $\mathbf{Z} = 31.6228\angle 71.5651^\circ\,\Omega$:

$$
\mathbf{I}_1 = 13.1453\angle -101.565^\circ\,\text{A}, \qquad \mathbf{I}_2 = 13.1453\angle 138.435^\circ\,\text{A}
$$

$$
W_1 = 240 \cdot 13.1453\cos(-60^\circ + 101.565^\circ) = 2360.49\,\text{W}, \qquad W_2 = 240 \cdot 13.1453\cos(-120^\circ - 138.435^\circ) = -632.492\,\text{W}
$$

*Verificación.*
La suma, 1728 W, es la potencia de la delta, $3 \cdot 240^2 \cdot 10/|\mathbf{Z}|^2 = 1728\,\text{W}$; la diferencia por $\sqrt{3}$, $\sqrt{3}(2360.49 + 632.492) = 5184\,\text{var}$, es su reactiva, $3 \cdot 240^2 \cdot 30/1000$.
La línea común lleva $-(\mathbf{I}_1 + \mathbf{I}_2) = 12.4708 + j4.15692\,\text{A}$ hacia la carga, de módulo 13.1453 A, como las otras dos.
La netlist de la caja simula las dos fuentes y la delta.
