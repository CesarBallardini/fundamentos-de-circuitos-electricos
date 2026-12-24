*Planteo.*
En la figura 10.107, la fuente de $3\angle 60^\circ\,\text{A}$ (flecha hacia arriba) alimenta el nodo superior $T$, del que bajan dos ramas hasta el nodo inferior $O$: a la izquierda, el resistor de 60 Ω y la reactancia de $j80\,\Omega$, con el terminal $a$ entre ambos; a la derecha, el resistor de 40 Ω y la reactancia de $-j30\,\Omega$, con el terminal $b$ entre ambos.
Se pide el equivalente de Norton en $a$-$b$.

*Impedancia de Norton.*
Con la fuente abierta, entre $a$ y $b$ hay dos caminos: por arriba, $60 + 40 = 100\,\Omega$; por abajo, $j80 - j30 = j50\,\Omega$:

$$
\mathbf{Z}_N = 100 \parallel j50 = \frac{j5000}{100 + j50} = 20 + j40 = 44.7214\angle 63.4349^\circ\,\Omega
$$

*Tensión de circuito abierto.*
La corriente de la fuente se reparte entre las dos ramas, de $60 + j80$ y $40 - j30\,\Omega$ (suma $100 + j50\,\Omega$):

$$
\mathbf{I}_{iz} = 3\angle 60^\circ\,\frac{40 - j30}{100 + j50} = 1.33923 - j0.0803848\,\text{A},
\qquad
\mathbf{I}_{de} = 3\angle 60^\circ\,\frac{60 + j80}{100 + j50} = 0.16077 + j2.67846\,\text{A}
$$

Medidas desde $O$, $\mathbf{V}_a = j80\,\mathbf{I}_{iz} = 6.43078 + j107.138\,\text{V}$ y $\mathbf{V}_b = -j30\,\mathbf{I}_{de} = 80.3538 - j4.82309\,\text{V}$, así que $\mathbf{V}_{Th} = \mathbf{V}_a - \mathbf{V}_b = -73.923 + j111.962\,\text{V}$.

*Solución.*

$$
\mathbf{I}_N = \frac{\mathbf{V}_{Th}}{\mathbf{Z}_N} = \frac{-73.923 + j111.962}{20 + j40} = 1.5 + j2.59808 = 3\angle 60^\circ\,\text{A}
$$

*Verificación.*
Corriente de cortocircuito directa: con $a$ unido a $b$ (nodo $n$), la fuente ve $60 \parallel 40 = 24\,\Omega$ en serie con $j80 \parallel (-j30) = -j48\,\Omega$; $\mathbf{V}_n = 3\angle 60^\circ(-j48) = 124.708 - j72\,\text{V}$ y $\mathbf{V}_T = 3\angle 60^\circ(24 - j48) = 160.708 - j9.64617\,\text{V}$.
Por el corto, de $a$ hacia $b$, pasa la corriente de los 60 Ω menos la de $j80\,\Omega$: $(\mathbf{V}_T - \mathbf{V}_n)/60 - \mathbf{V}_n/(j80) = (0.6 + j1.03923) - (-0.9 - j1.55885) = 1.5 + j2.59808\,\text{A}$, igual a $\mathbf{I}_N$.
La netlist de la caja simula el circuito.
