*Planteo.*
El circuito es el del problema 10.7 (figura 10.56): la fuente de $120\angle -15^\circ\,\text{V}$ ($+$ arriba) llega al nodo $\mathbf{V}$ por el resistor de 40 Ω y la reactancia de $j20\,\Omega$ en serie; de ese nodo bajan la fuente de $6\angle 30^\circ\,\text{A}$ (flecha hacia abajo), la reactancia de $-j30\,\Omega$ y el resistor de 50 Ω.
Se pide $\mathbf{V}$ con transformaciones de fuente.

*Ecuaciones.*
La fuente de tensión con $40 + j20\,\Omega$ en serie pasa a una fuente de corriente hacia el nodo, en paralelo con $40 + j20\,\Omega$:

$$
\mathbf{I}_s = \frac{120\angle -15^\circ}{40 + j20} = 2.00764 - j1.78028\,\text{A}
$$

Las dos fuentes de corriente quedan en paralelo: la neta que entra al nodo es $\mathbf{I}_s - 6\angle 30^\circ$, y las tres impedancias también quedan en paralelo:

$$
\mathbf{V} = (\mathbf{I}_s - 6\angle 30^\circ)\,\big[(40 + j20) \parallel (-j30) \parallel 50\big]
$$

*Solución.*
$6\angle 30^\circ = 5.19615 + j3\,\text{A}$, así que la corriente neta es $-3.18851 - j4.78028\,\text{A}$.
La admitancia del paralelo es $(0.02 - j0.01) + j0.0333333 + 0.02 = 0.04 + j0.0233333\,\text{S}$, es decir, una impedancia de $18.6528 - j10.8808\,\Omega$, y

$$
\mathbf{V} = (-3.18851 - j4.78028)(18.6528 - j10.8808) = -111.488 - j54.4721 = 124.084\angle -153.96^\circ\,\text{V}
$$

*Verificación.*
Otra secuencia de transformaciones: la fuente de 6 A con $\mathbf{Z}_q = -j30 \parallel 50 = 13.2353 - j22.0588\,\Omega$ pasa a una fuente de tensión $-6\angle 30^\circ\,\mathbf{Z}_q = -134.949 + j74.9151\,\text{V}$ en serie con $\mathbf{Z}_q$.
Queda un lazo con dos fuentes de tensión, y $\mathbf{V} = [120\angle -15^\circ\,\mathbf{Z}_q + (-134.949 + j74.9151)(40 + j20)]/(40 + j20 + \mathbf{Z}_q) = -111.488 - j54.4721\,\text{V}$.
El problema 10.7 obtiene el mismo fasor con el análisis nodal, y la netlist de la caja lo simula.
