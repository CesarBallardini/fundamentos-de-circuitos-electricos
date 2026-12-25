*Planteo.*
En la figura 12.48, una fuente trifásica balanceada de 210 V eficaces de línea alimenta, por líneas de $\mathbf{Z}_l = 1 + j1\,\Omega$, dos cargas en paralelo sobre los mismos puntos: una delta de $\mathbf{Z}_\Delta = 24 - j30\,\Omega$ por rama y una estrella de $\mathbf{Z}_Y = 12 + j5\,\Omega$ por fase.
Se pide el módulo de la corriente de línea; se toma $\mathbf{V}_{an} = 121.244\angle 0^\circ\,\text{V}$ como referencia (secuencia abc).

*Ecuaciones.*
La delta pasa a estrella, $\mathbf{Z}_\Delta/3 = 8 - j10\,\Omega$, y queda en paralelo con $\mathbf{Z}_Y$ entre cada línea y el neutro equivalente; el equivalente por fase es

$$
\mathbf{Z} = \mathbf{Z}_l + \frac{(\mathbf{Z}_\Delta/3)\,\mathbf{Z}_Y}{\mathbf{Z}_\Delta/3 + \mathbf{Z}_Y}, \qquad \mathbf{I}_a = \frac{\mathbf{V}_{an}}{\mathbf{Z}}, \qquad V_p = \frac{210}{\sqrt{3}} = 121.244\,\text{V}
$$

*Solución.*
$(8 - j10) \parallel (12 + j5) = 7.81176 - j2.04706\,\Omega$, así que $\mathbf{Z} = 8.81176 - j1.04706 = 8.87376\angle -6.7764^\circ\,\Omega$ y

$$
\mathbf{I}_a = \frac{121.244\angle 0^\circ}{8.87376\angle -6.7764^\circ} = 13.6632\angle 6.7764^\circ\,\text{A}, \qquad I_L = 13.663\,\text{A}
$$

*Verificación.*
Corrientes de cada carga: la tensión de fase en las cargas es $\mathbf{V}_{AN} = \mathbf{I}_a(7.81176 - j2.04706) = 110.337\angle -7.90768^\circ\,\text{V}$; la estrella toma $\mathbf{V}_{AN}/\mathbf{Z}_Y = 7.31099 - j4.31124\,\text{A}$ y la delta, vista como estrella, $\mathbf{V}_{AN}/(8 - j10) = 6.25673 + j5.92342\,\text{A}$, que suman $13.5677 + j1.61218\,\text{A}$, la $\mathbf{I}_a$ hallada.
Balance de potencia: la fuente entrega $3V_p\mathbf{I}_a^* = 4934.99 - j586.401\,\text{VA}$; las líneas absorben $560.046 + j560.046\,\text{VA}$, la estrella $2593.34 + j1080.56\,\text{VA}$ y la delta, con $V_{AB} = 191.110\,\text{V}$ en cada rama, $1781.61 - j2227.01\,\text{VA}$.
El problema 12.43 pide la potencia de las dos cargas de este mismo circuito.
