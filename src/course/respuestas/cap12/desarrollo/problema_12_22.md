*Planteo.*
En la figura 12.53, una fuente en delta de 208 V eficaces ($208\angle 0^\circ$ de $b$ a $a$, $208\angle -120^\circ$ de $c$ a $b$ y $208\angle 120^\circ$ de $a$ a $c$, secuencia abc) alimenta por líneas $\mathbf{Z}_l$ dos cargas conectadas a los mismos vértices $A$, $B$, $C$: una delta de $\mathbf{Z}_\Delta = 12 - j15\,\Omega$ por rama y una estrella de $\mathbf{Z}_Y$ por fase.
Se piden las corrientes de línea $\mathbf{I}_a$, $\mathbf{I}_b$ e $\mathbf{I}_c$.
Errata del enunciado: no da ZY, y llama ZL a la impedancia de línea Zl; se toman $\mathbf{Z}_Y = 4 + j6\,\Omega$ y $\mathbf{Z}_l = 2\,\Omega$, los datos de la edición en inglés.

*Ecuaciones.*
La fuente pasa a su estrella equivalente, $\mathbf{V}_{an} = \mathbf{V}_{ab}/(\sqrt{3}\angle 30^\circ)$, y la delta de carga a estrella, $\mathbf{Z}_\Delta/3 = 4 - j5\,\Omega$, en paralelo con $\mathbf{Z}_Y$.
El equivalente por fase es

$$
\mathbf{I}_a = \frac{\mathbf{V}_{an}}{\mathbf{Z}_l + (\mathbf{Z}_\Delta/3) \parallel \mathbf{Z}_Y}
$$

*Solución.*
$\mathbf{V}_{an} = 120.089\angle -30^\circ\,\text{V}$ y $(4 - j5) \parallel (4 + j6) = 5.72308 - j0.215385\,\Omega$, así que la impedancia por fase es $7.72308 - j0.215385 = 7.72608\angle -1.59748^\circ\,\Omega$:

$$
\mathbf{I}_a = \frac{120.089\angle -30^\circ}{7.72608\angle -1.59748^\circ} = 15.5433\angle -28.4025^\circ\,\text{A}
$$

$$
\mathbf{I}_b = 15.543\angle -148.40^\circ\,\text{A}, \qquad \mathbf{I}_c = 15.543\angle 91.60^\circ\,\text{A}
$$

*Verificación.*
Corrientes de cada carga: la tensión de fase en las cargas es $\mathbf{I}_a(5.72308 - j0.215385) = 89.0185\angle -30.5578^\circ\,\text{V}$; la delta, vista como estrella, toma $12.9978 + j4.93283\,\text{A}$ y la estrella $0.674526 - j12.3262\,\text{A}$, que suman $13.6723 - j7.39338\,\text{A}$, la $\mathbf{I}_a$ hallada.
Balance de potencia: la fuente entrega $3\mathbf{V}_{an}\mathbf{I}_a^* = 5597.56 - j156.107\,\text{VA}$; las líneas disipan $3 \cdot 15.5433^2 \cdot 2 = 1449.57\,\text{W}$, la delta absorbe $2319.31 - j2899.13\,\text{VA}$ y la estrella $1828.68 + j2743.03\,\text{VA}$.
La netlist de la caja simula la fuente en delta y las dos cargas.
