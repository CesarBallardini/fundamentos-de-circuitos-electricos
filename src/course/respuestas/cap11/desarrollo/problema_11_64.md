*Planteo.*
En la figura 11.83 hay tres elementos en paralelo entre los nodos superior e inferior: la fuente de corriente $\mathbf{I}_s$ (flecha hacia arriba), la carga de 8 Ω en serie con $j12\,\Omega$, y la fuente de $120\angle 0^\circ\,\text{V}$ ($+$ arriba).
La fuente de tensión entrega 2.5 kW y 0.4 kVAR adelantados; se pide $\mathbf{I}_s$.
«Adelantada» se lee como potencia reactiva entregada negativa: $\mathbf{S}_V = 2500 - j400\,\text{VA}$.
El fasor sin rótulo se toma eficaz, como hace el libro desde la sección 11.4.

*Ecuaciones.*
La potencia compleja se conserva: lo que entregan las dos fuentes es lo que absorbe la carga,

$$
\mathbf{S}_{I} + \mathbf{S}_V = \frac{V_{rms}^2}{\mathbf{Z}^*},
\qquad
\mathbf{S}_{I} = \mathbf{V}\mathbf{I}_s^*
\quad\Rightarrow\quad
\mathbf{I}_s = \left(\frac{V_{rms}^2/\mathbf{Z}^* - \mathbf{S}_V}{\mathbf{V}}\right)^*
$$

*Solución.*

$$
\frac{120^2}{8 - j12} = 553.846 + j830.769\,\text{VA},
\qquad
\mathbf{S}_{I} = 553.846 + j830.769 - (2500 - j400) = -1946.15 + j1230.77\,\text{VA}
$$

$$
\mathbf{I}_s = \left(\frac{-1946.15 + j1230.77}{120}\right)^* = -16.2179 - j10.2564 = 19.189\angle -147.69^\circ\,\text{A}\ \text{rms}
$$

La parte activa de $\mathbf{S}_{I}$ es negativa: la fuente de corriente absorbe 1946.15 W, que entrega la de tensión.

*Verificación.*
Por la LCK en el nodo superior: la carga toma $\mathbf{I}_L = 120/(8 + j12) = 4.61538 - j6.92308\,\text{A}$, y la fuente de tensión entrega por su $+$ la corriente $(\mathbf{S}_V/\mathbf{V})^* = 20.8333 + j3.33333\,\text{A}$.
Entonces $\mathbf{I}_s = \mathbf{I}_L - (20.8333 + j3.33333) = -16.2179 - j10.2564\,\text{A}$, el mismo valor.
