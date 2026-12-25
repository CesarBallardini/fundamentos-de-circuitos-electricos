*Planteo.*
En la figura 12.66, un sistema monofásico de tres hilos tiene dos fuentes de $220\angle 0^\circ\,\text{V}$ en serie con el punto medio a tierra; cada hilo (superior, neutro e inferior) tiene $4\,\Omega$.
En el extremo de la carga, $\mathbf{Z}_1 = 15 - j10\,\Omega$ va del hilo superior al neutro, $\mathbf{Z}_2 = 30 + j20\,\Omega$ del neutro al hilo inferior y $\mathbf{Z}_3 = 12 + j5\,\Omega$ entre los hilos extremos.
Se pide la corriente $\mathbf{I}_o$ que baja por $\mathbf{Z}_3$.

*Ecuaciones.*
Con la tierra como referencia, el borne superior de las fuentes está a $+220\,\text{V}$ y el inferior a $-220\,\text{V}$.
Las incógnitas son las tensiones de los tres nodos de la carga: $V_1$ (hilo superior), $V_2$ (neutro) y $V_3$ (hilo inferior).
La LCK en cada uno, con $g = 1/4\,\text{S}$ de cada hilo:

$$
\begin{aligned}
g(V_1 - 220) + \frac{V_1 - V_2}{\mathbf{Z}_1} + \frac{V_1 - V_3}{\mathbf{Z}_3} &= 0 \\
gV_2 + \frac{V_2 - V_1}{\mathbf{Z}_1} + \frac{V_2 - V_3}{\mathbf{Z}_2} &= 0 \\
g(V_3 + 220) + \frac{V_3 - V_2}{\mathbf{Z}_2} + \frac{V_3 - V_1}{\mathbf{Z}_3} &= 0
\end{aligned}
$$

e $\mathbf{I}_o = (V_1 - V_3)/\mathbf{Z}_3$.

*Solución.*
El sistema da $V_1 = 122.257 + j7.94719\,\text{V}$, $V_2 = 7.17052 + j17.0199\,\text{V}$ y $V_3 = -129.428 - j24.9671\,\text{V}$, así que

$$
\mathbf{I}_o = \frac{251.685 + j32.9143}{12 + j5} = 18.8449 - j5.10918 = 19.5252\angle -15.1692^\circ\,\text{A}
$$

*Verificación.*
Corrientes de los hilos: el superior lleva $(220 - V_1)/4 = 24.4357 - j1.9868\,\text{A}$ hacia la carga, el neutro $-V_2/4 = -1.79263 - j4.25497\,\text{A}$ hacia la carga y el inferior $(V_3 + 220)/4 = 22.6431 - j6.24176\,\text{A}$ de vuelta a la fuente; lo que entra por los dos primeros sale por el tercero.
En el nodo superior, la corriente del hilo se reparte en $\mathbf{Z}_1$, $5.59085 + j3.12239\,\text{A}$, y en $\mathbf{Z}_3$, la $\mathbf{I}_o$ hallada.
Balance de potencia: las fuentes entregan $10357.3 + j1810.28\,\text{VA}$; los hilos disipan 4696.16 W y las tres cargas absorben $5661.18 + j1810.28\,\text{VA}$.
La netlist de la caja simula el sistema.
