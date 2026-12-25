*Planteo.*
Se usa el circuito de la figura 12.48, el del problema 12.15: fuente balanceada de 210 V eficaces de línea, líneas de $\mathbf{Z}_l = 1 + j1\,\Omega$ y, en paralelo sobre los mismos puntos, una delta de $\mathbf{Z}_\Delta = 24 - j30\,\Omega$ y una estrella de $\mathbf{Z}_Y = 12 + j5\,\Omega$.
Se pide la potencia compleja que absorben las dos cargas juntas, sin la de las líneas.

*Ecuaciones.*
Del equivalente por fase del problema 12.15, la corriente de línea es $\mathbf{I}_a = 13.6632\angle 6.7764^\circ\,\text{A}$ y la impedancia por fase de las dos cargas en paralelo, $(\mathbf{Z}_\Delta/3) \parallel \mathbf{Z}_Y = 7.81176 - j2.04706\,\Omega$:

$$
\mathbf{S}_\text{cargas} = 3\,I_L^2\,\left[(\mathbf{Z}_\Delta/3) \parallel \mathbf{Z}_Y\right]
$$

*Solución.*

$$
\mathbf{S}_\text{cargas} = 3 \cdot 13.6632^2\,(7.81176 - j2.04706) = 4374.95 - j1146.45 = 4522.67\angle -14.6841^\circ\,\text{VA}
$$

El conjunto es capacitivo: la delta aporta más reactiva negativa que la positiva que absorbe la estrella.

*Verificación.*
Carga por carga: con $\mathbf{V}_{AN} = 110.337\angle -7.90768^\circ\,\text{V}$ en la estrella y $V_{AB} = 191.110\,\text{V}$ en cada rama de la delta, la estrella absorbe $3V_{AN}^2/\mathbf{Z}_Y^* = 2593.34 + j1080.56\,\text{VA}$ y la delta $3V_{AB}^2/\mathbf{Z}_\Delta^* = 1781.61 - j2227.01\,\text{VA}$, que suman $4374.95 - j1146.45\,\text{VA}$.
Con la fuente: entrega $4934.99 - j586.401\,\text{VA}$, y al restar lo de las líneas, $3 \cdot 13.6632^2(1 + j1) = 560.046 + j560.046\,\text{VA}$, queda lo mismo.
La netlist de la caja simula el circuito con las dos cargas.
