*Planteo.*
En la figura 12.43, tres fuentes de 220 V eficaces en estrella ($220\angle 0^\circ$ con el $+$ arriba, $220\angle -120^\circ$ en el medio y $220\angle 120^\circ$ con el $+$ abajo, secuencia abc) tienen su neutro $n$ unido por un conductor sin impedancia al neutro $N$ de una carga desbalanceada.
Cada fase lleva una línea de 2 Ω: la fase a alimenta $25 - j10\,\Omega$, la b, 20 Ω, y la c, $10 + j5\,\Omega$, todas hasta $N$.
Se pide la corriente del neutro.

*Ecuaciones.*
El neutro ideal fija $\mathbf{V}_{Nn} = 0$, así que cada fase es un lazo independiente, aunque la carga esté desbalanceada:

$$
\mathbf{I}_a = \frac{220\angle 0^\circ}{27 - j10}, \qquad \mathbf{I}_b = \frac{220\angle -120^\circ}{22}, \qquad \mathbf{I}_c = \frac{220\angle 120^\circ}{12 + j5}
$$

Por la LCK en $N$, la corriente que vuelve por el neutro, de $N$ a $n$, es $\mathbf{I}_n = \mathbf{I}_a + \mathbf{I}_b + \mathbf{I}_c$.

*Solución.*
Con $27 - j10 = 28.7924\angle -20.3231^\circ\,\Omega$ y $12 + j5 = 13\angle 22.6199^\circ\,\Omega$:

$$
\mathbf{I}_a = 7.64092\angle 20.3231^\circ = 7.16526 + j2.65380\,\text{A}, \qquad
\mathbf{I}_b = 10\angle -120^\circ = -5 - j8.66025\,\text{A}
$$

$$
\mathbf{I}_c = 16.9231\angle 97.3801^\circ = -2.17380 + j16.7829\,\text{A}
$$

$$
\mathbf{I}_n = -0.0085398 + j10.7764 = 10.7764\angle 90.0454^\circ\,\text{A}
$$

*Verificación.*
Balance de potencia: las fuentes entregan $\sum \mathbf{V}_p\mathbf{I}^* = 7213.04 + j848.117\,\text{VA}$.
Las resistencias de cada fase (línea más carga) disipan $7.64092^2 \cdot 27 + 10^2 \cdot 22 + 16.9231^2 \cdot 12 = 1576.36 + 2200 + 3436.69 = 7213.04\,\text{W}$, y las reactancias absorben $-7.64092^2 \cdot 10 + 16.9231^2 \cdot 5 = 848.117\,\text{var}$.
La netlist de la caja mide la corriente del neutro con una fuente de 0 V entre $N$ y $n$.
