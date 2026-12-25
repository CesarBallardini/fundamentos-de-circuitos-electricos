*Planteo.*
En la figura 11.99, la fuente $\mathbf{V}_s = 240\angle 0^\circ\,\text{V}$ rms alimenta la carga de 100 Ω en serie con $j20\,\Omega$ a través de dos conductores de línea, cada uno de $0.1\,\Omega$ en serie con $j1\,\Omega$ (el de ida y el de vuelta).
Se pide la potencia promedio que absorbe la carga.

*Ecuaciones.*
Todo está en serie, así que

$$
\mathbf{I} = \frac{\mathbf{V}_s}{2(0.1 + j1) + 100 + j20},
\qquad
P = I_{rms}^2 \cdot 100
$$

*Solución.*

$$
\mathbf{I} = \frac{240}{100.2 + j22} = 2.33948\angle -12.3834^\circ\,\text{A}
$$

$$
P = 2.33948^2 \cdot 100 = 547.318\,\text{W}
$$

*Verificación.*
Conservación de la potencia compleja: la fuente entrega $240\,\mathbf{I}^* = 548.413 + j120.41\,\text{VA}$.
La carga absorbe $2.33948^2(100 + j20) = 547.318 + j109.464\,\text{VA}$, y los dos conductores, $2.33948^2(0.2 + j2) = 1.09464 + j10.9464\,\text{VA}$; la suma es lo que entrega la fuente.
La tensión en la carga es $\mathbf{I}(100 + j20) = 238.581\angle -1.07349^\circ\,\text{V}$: la línea hace caer 1.42 V.
La netlist de la caja simula el sistema y da la misma potencia.
