*Planteo.*
En el esquema, un sistema estrella-estrella de cuatro hilos tiene $\mathbf{V}_{an} = 120\angle 120^\circ$, $\mathbf{V}_{bn} = 120\angle 0^\circ$ y $\mathbf{V}_{cn} = 120\angle -120^\circ\,\text{V}$ eficaces, y una carga desbalanceada $\mathbf{Z}_{AN} = 20\angle 60^\circ$, $\mathbf{Z}_{BN} = 30\angle 0^\circ$ y $\mathbf{Z}_{CN} = 40\angle 30^\circ\,\Omega$.
Se pide la corriente en el neutro, $\mathbf{I}_n$, contada de $N$ hacia $n$.

*Ecuaciones.*
El neutro sin impedancia une $N$ con $n$, así que cada impedancia recibe la tensión de su fase y las fases se resuelven por separado; la LCK en $N$ da la corriente del neutro:

$$
\mathbf{I}_a = \frac{\mathbf{V}_{an}}{\mathbf{Z}_{AN}}, \quad \mathbf{I}_b = \frac{\mathbf{V}_{bn}}{\mathbf{Z}_{BN}}, \quad \mathbf{I}_c = \frac{\mathbf{V}_{cn}}{\mathbf{Z}_{CN}}, \qquad \mathbf{I}_n = \mathbf{I}_a + \mathbf{I}_b + \mathbf{I}_c
$$

*Solución.*

$$
\mathbf{I}_a = 6\angle 60^\circ = 3 + j5.19615\,\text{A}, \qquad \mathbf{I}_b = 4\angle 0^\circ\,\text{A}, \qquad \mathbf{I}_c = 3\angle -150^\circ = -2.59808 - j1.5\,\text{A}
$$

$$
\mathbf{I}_n = 4.40192 + j3.69615 = 5.74791\angle 40.0191^\circ\,\text{A}
$$

*Verificación.*
El módulo, por la identidad $|\mathbf{I}_n|^2 = \sum |\mathbf{I}_k|^2 + 2\,\text{Re}(\mathbf{I}_a\mathbf{I}_b^* + \mathbf{I}_b\mathbf{I}_c^* + \mathbf{I}_c\mathbf{I}_a^*)$, es $\sqrt{33.0385} = 5.74791\,\text{A}$.
Balance de potencia activa: las fuentes entregan $\sum V_pI_k\cos\theta_k = 120(6\cos 60^\circ + 4 + 3\cos 30^\circ) = 1151.77\,\text{W}$, lo mismo que $\sum |\mathbf{I}_k|^2R_k = 36 \cdot 10 + 16 \cdot 30 + 9 \cdot 34.641 = 1151.77\,\text{W}$.
La netlist de la caja simula el sistema de cuatro hilos.
