*Planteo.*
En la figura 12.75, dos fuentes contra una línea común fijan las líneas exteriores en $\mathbf{V}_t = 208\angle 0^\circ\,\text{V}$ (la superior) y $\mathbf{V}_b = 208\angle -60^\circ\,\text{V}$ (la inferior, con el + abajo), y alimentan una estrella de $\mathbf{Z} = 60 - j30\,\Omega$ por rama, sin neutro: una rama desde cada línea, incluida la común.
$W_1$ y $W_2$ miden la corriente de cada línea exterior y su tensión respecto de la común.
Se piden sus lecturas.

*Ecuaciones.*
Como en 12.73, el cruce sin puente une las bobinas de tensión a la línea común.
La tensión entre las líneas exteriores es $\mathbf{V}_t - \mathbf{V}_b = 208\angle 60^\circ\,\text{V}$, así que las tres tensiones de línea valen 208 V y la estrella está balanceada.
Con ramas iguales, el teorema de Millman pone el centro $N$ en el promedio de las tres tensiones, y cada corriente es la ley de Ohm de su rama:

$$
\mathbf{V}_N = \frac{\mathbf{V}_t + 0 + \mathbf{V}_b}{3}, \qquad \mathbf{I}_1 = \frac{\mathbf{V}_t - \mathbf{V}_N}{\mathbf{Z}}, \qquad \mathbf{I}_2 = \frac{\mathbf{V}_b - \mathbf{V}_N}{\mathbf{Z}}, \qquad W_1 = \text{Re}(\mathbf{V}_t\mathbf{I}_1^*), \qquad W_2 = \text{Re}(\mathbf{V}_b\mathbf{I}_2^*)
$$

*Solución.*
$\mathbf{V}_N = 104 - j60.0444 = 120.089\angle -30^\circ\,\text{V}$ y $\mathbf{Z} = 67.082\angle -26.5651^\circ\,\Omega$; cada rama recibe 120.089 V:

$$
\mathbf{I}_1 = \frac{120.089\angle 30^\circ}{67.082\angle -26.5651^\circ} = 1.79018\angle 56.5651^\circ\,\text{A}, \qquad \mathbf{I}_2 = 1.79018\angle -63.4349^\circ\,\text{A}
$$

$$
W_1 = 208 \cdot 1.79018\cos 56.5651^\circ = 205.165\,\text{W}, \qquad W_2 = 208 \cdot 1.79018\cos(-60^\circ + 63.4349^\circ) = 371.688\,\text{W}
$$

*Verificación.*
La suma, 576.853 W, es la potencia de la estrella, $3 \cdot 1.79018^2 \cdot 60 = 3V_p^2R/|\mathbf{Z}|^2 = 576.853\,\text{W}$.
La diferencia da la reactiva: $\sqrt{3}(W_1 - W_2) = -288.427\,\text{var}$, igual a $-3 \cdot 1.79018^2 \cdot 30$ (carga capacitiva).
La corriente de la rama de la línea común, $1.79018\angle 176.565^\circ\,\text{A}$, cierra la LCK en $N$: las tres suman cero.
La netlist de la caja simula las dos fuentes y la estrella.
