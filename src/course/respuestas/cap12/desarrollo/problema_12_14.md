*Planteo.*
En la figura 12.47, tres fuentes en estrella de 100 V eficaces ($100\angle 0^\circ$, $100\angle -120^\circ$ y $100\angle 120^\circ\,\text{V}$) alimentan por líneas de $1 + j2\,\Omega$ una delta con $\mathbf{Z}_L = 12 + j2\,\Omega$ en cada rama.
Se piden las corrientes de línea, de la fuente a la carga.
Errata del enunciado: la fuente de la fase b tiene la polaridad invertida y la línea b cruza un conductor sin puente; se dan las corrientes del circuito balanceado y las de la figura tal como está.

*Ecuaciones.*
Circuito previsto (estrella-delta balanceado, secuencia abc): la delta pasa a estrella, $\mathbf{Z}_L/3 = 4 + j0.666667\,\Omega$, en serie con la línea:

$$
\mathbf{I}_a = \frac{\mathbf{V}_{an}}{\mathbf{Z}_l + \mathbf{Z}_L/3}, \qquad \mathbf{Z}_l + \mathbf{Z}_L/3 = 5 + j2.66667 = 5.66667\angle 28.0725^\circ\,\Omega
$$

Lectura literal: el $+$ de la fuente b está del lado de $n$, así que su borne de línea queda a $-100\angle -120^\circ = 100\angle 60^\circ\,\text{V}$ respecto de $n$; y el cruce sin puente es una unión, de modo que ese borne queda unido al vértice $C$ y su $1 + j2\,\Omega$ va de $C$ a $B$.
Ese circuito, ya desbalanceado, se resuelve por nodos con $n$ como referencia: $\mathbf{V}_a = 100\angle 0^\circ$, $\mathbf{V}_c = 100\angle 120^\circ$, $\mathbf{V}_C = 100\angle 60^\circ\,\text{V}$ (fijado por la fuente b), y las LCK en $A$ y en $B$.

*Solución.*
Circuito previsto:

$$
\mathbf{I}_a = \frac{100\angle 0^\circ}{5.66667\angle 28.0725^\circ} = 17.6471\angle -28.0725^\circ\,\text{A}, \quad
\mathbf{I}_b = 17.647\angle -148.07^\circ\,\text{A}, \quad \mathbf{I}_c = 17.647\angle 91.93^\circ\,\text{A}
$$

Lectura literal: las LCK dan $\mathbf{V}_A = 74.7734\angle 7.81498^\circ\,\text{V}$ y $\mathbf{V}_B = 100.224\angle 53.2642^\circ\,\text{V}$, y de ahí las corrientes que salen de cada fuente hacia la carga:

$$
\mathbf{I}_a = 12.4521\angle -84.8521^\circ\,\text{A}, \quad \mathbf{I}_b = 33.4397\angle -55.6200^\circ\,\text{A}, \quad \mathbf{I}_c = 44.7214\angle 116.565^\circ\,\text{A}
$$

*Verificación.*
Circuito previsto: las fuentes entregan $3 \cdot 100 \cdot 17.6471\cos 28.0725^\circ = 4671.28\,\text{W}$, lo que disipan las partes resistivas de línea y carga, $3 \cdot 17.6471^2 \cdot (1 + 4) = 4671.28\,\text{W}$; la corriente de fase de la delta es $\mathbf{I}_a/(\sqrt{3}\angle -30^\circ) = 10.1885\angle 1.9275^\circ\,\text{A}$.
Lectura literal: sin neutro, las tres corrientes de las fuentes suman cero ($1.11729 - j12.4019$, $18.8827 - j27.5981$ y $-20 + j40\,\text{A}$), y las fuentes entregan $3129.90 + j4523.33\,\text{VA}$, lo mismo que absorben las seis impedancias (tres de línea y las tres ramas).
La netlist de la caja simula las dos lecturas en copias separadas.
