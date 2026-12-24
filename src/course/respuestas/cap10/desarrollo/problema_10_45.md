*Planteo.*
En la figura 10.90, un solo lazo contiene la fuente $16\cos(10t + 30^\circ)\,\text{V}$ de la izquierda ($+$ arriba), el resistor de 20 Ω, por el que $i$ circula hacia la derecha, la fuente $6\operatorname{sen} 4t\,\text{V}$ de la derecha ($+$ arriba) y el inductor de 300 mH abajo.
Se pide $i(t)$ por superposición.
Errata del enunciado: un rótulo «−j1 Ω» sin elemento dibujado; se ignora (una reactancia fija tampoco tendría sentido con dos frecuencias distintas).

*Ecuaciones.*
Las fuentes tienen pulsaciones distintas (10 y 4 rad/s), así que cada una se resuelve con su fasor y su reactancia, y las respuestas se suman en el tiempo.
En sentido horario, $i$ sale por el $+$ de la fuente izquierda y entra por el $+$ de la derecha:

$$
\mathbf{I} = \frac{\mathbf{V}_1 - \mathbf{V}_2}{20 + j\omega L}
$$

$\omega = 10\,\text{rad/s}$ (sólo la fuente izquierda): $\mathbf{V}_1 = 16\angle 30^\circ\,\text{V}$ y $j\omega L = j3\,\Omega$.
$\omega = 4\,\text{rad/s}$ (sólo la derecha): $\mathbf{V}_2 = 6\angle -90^\circ\,\text{V}$ y $j\omega L = j1.2\,\Omega$.

*Solución.*

$$
\mathbf{I}' = \frac{16\angle 30^\circ}{20 + j3} = 0.736255 + j0.289562 = 0.791149\angle 21.4692^\circ\,\text{A}
$$

$$
\mathbf{I}'' = \frac{-6\angle -90^\circ}{20 + j1.2} = 0.0179354 + j0.298924 = 0.299461\angle 86.5664^\circ\,\text{A}
$$

$$
i(t) = 0.7911\cos(10t + 21.47^\circ) + 0.2995\cos(4t + 86.57^\circ)\,\text{A}
$$

*Verificación.*
Balance de potencia media por pulsación: a 10 rad/s la fuente izquierda entrega $\tfrac{1}{2}\operatorname{Re}(\mathbf{V}_1\mathbf{I}'^*) = 6.25917\,\text{W}$ y el resistor disipa $\tfrac{1}{2} \cdot 20 \cdot 0.791149^2 = 6.25917\,\text{W}$; a 4 rad/s la fuente derecha, recorrida de $-$ a $+$ por $-\mathbf{I}''$, entrega $\tfrac{1}{2}\operatorname{Re}(-\mathbf{V}_2\mathbf{I}''^*) = 0.896772\,\text{W}$, lo mismo que disipa el resistor, $\tfrac{1}{2} \cdot 20 \cdot 0.299461^2$.
La netlist de la caja simula una copia del lazo por pulsación y da los dos fasores.
