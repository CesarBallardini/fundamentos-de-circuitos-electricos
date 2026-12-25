*Planteo.*
En la figura 12.73, una fuente balanceada con $\mathbf{V}_{ab} = 208\angle 0^\circ\,\text{V}$, secuencia abc, alimenta una delta desbalanceada: $20\,\Omega$ entre $A$ y $B$, $10 - j10\,\Omega$ entre $B$ y $C$, y $12 + j5\,\Omega$ entre $C$ y $A$.
$W_1$ mide la corriente de la línea a y $W_2$ la de la línea c, con sus bobinas de tensión a la línea b.
Se piden a) la lectura de cada wattímetro y b) la potencia aparente total de la carga.

*Ecuaciones.*
Sin impedancia de línea, cada rama recibe su tensión de línea ($\mathbf{V}_{bc} = 208\angle -120^\circ$, $\mathbf{V}_{ca} = 208\angle 120^\circ\,\text{V}$); la LCK en $A$ y en $C$ da las corrientes que miden los wattímetros:

$$
\mathbf{I}_a = \mathbf{I}_{AB} - \mathbf{I}_{CA}, \qquad \mathbf{I}_c = \mathbf{I}_{CA} - \mathbf{I}_{BC}, \qquad W_1 = \text{Re}(\mathbf{V}_{ab}\mathbf{I}_a^*), \qquad W_2 = \text{Re}(\mathbf{V}_{cb}\mathbf{I}_c^*)
$$

*Solución.*
Las corrientes de fase son $\mathbf{I}_{AB} = 10.4\angle 0^\circ$, $\mathbf{I}_{BC} = 14.7078\angle -75^\circ$ e $\mathbf{I}_{CA} = 16\angle 97.3801^\circ\,\text{A}$, y las de línea, $\mathbf{I}_a = 20.172\angle -51.8697^\circ\,\text{A}$ e $\mathbf{I}_c = 30.6401\angle 101.0295^\circ\,\text{A}$.

a) Con $\mathbf{V}_{cb} = 208\angle 60^\circ\,\text{V}$:

$$
W_1 = 208 \cdot 20.172\cos 51.8697^\circ = 2590.69\,\text{W}, \qquad W_2 = 208 \cdot 30.6401\cos(60^\circ - 101.0295^\circ) = 4807.71\,\text{W}
$$

b) Cada rama absorbe $|\mathbf{I}|^2\mathbf{Z}$: $2163.2\,\text{W}$, $2163.2 - j2163.2\,\text{VA}$ y $3072 + j1280\,\text{VA}$, que suman

$$
\mathbf{S} = 7398.4 - j883.2\,\text{VA}, \qquad |\mathbf{S}| = 7450.93\,\text{VA}
$$

*Verificación.*
La suma de las lecturas, $2590.69 + 4807.71 = 7398.4\,\text{W}$, es la parte real de $\mathbf{S}$: el método de los dos wattímetros mide la potencia activa total aunque la carga esté desbalanceada.
La respuesta impresa en el apéndice G para b), 8335 VA, no es $|\mathbf{S}|$ ni la suma de los $|\mathbf{S}|$ de las ramas (8550.43 VA).
La netlist de la caja simula la delta y las dos lecturas.
