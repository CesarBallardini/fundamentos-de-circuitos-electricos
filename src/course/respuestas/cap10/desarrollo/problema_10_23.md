*Planteo.*
En la figura 10.72, la fuente $\mathbf{V}_s$ alimenta, a través de $R$, un nodo del que bajan dos ramas: la serie de $j\omega L$ con $1/(j\omega C)$, y otro capacitor $1/(j\omega C)$, sobre el que se mide $\mathbf{V}$ ($+$ arriba).
Se pide $\mathbf{V}$ con el análisis nodal.

*Ecuaciones.*
La LCK en el nodo superior, con la línea inferior como referencia:

$$
\frac{\mathbf{V}_s - \mathbf{V}}{R} = j\omega C\,\mathbf{V} + \frac{\mathbf{V}}{j\omega L + 1/(j\omega C)}
$$

La admitancia de la rama serie es

$$
\frac{1}{j\omega L + 1/(j\omega C)} = \frac{j\omega C}{1 - \omega^2 LC}
$$

*Solución.*
Al multiplicar la LCK por $R$:

$$
\mathbf{V}_s = \mathbf{V}\left(1 + j\omega RC + \frac{j\omega RC}{1 - \omega^2 LC}\right)
$$

y al multiplicar por $1 - \omega^2 LC$ y despejar,

$$
\mathbf{V} = \frac{(1 - \omega^2 LC)\,\mathbf{V}_s}{1 - \omega^2 LC + j\omega RC(2 - \omega^2 LC)}
$$

*Verificación.*
Casos límite: con $\omega = 0$ los dos capacitores son circuitos abiertos y $\mathbf{V} = \mathbf{V}_s$; en $\omega^2 = 1/LC$ la rama serie es un cortocircuito y $\mathbf{V} = 0$, como da el numerador; con $\omega \to \infty$ el cociente se comporta como $1/(j\omega RC) \to 0$, porque el capacitor de la salida es un corto.
Con datos supuestos $R = 1\,\Omega$, $L = 1\,\text{H}$, $C = 0.5\,\text{F}$, $\omega = 1\,\text{rad/s}$ y $\mathbf{V}_s = 1\,\text{V}$: las ramas valen $j1 - j2 = -j1\,\Omega$ y $-j2\,\Omega$, su paralelo $-j0.666667\,\Omega$, y el divisor da $0.307692 - j0.461538\,\text{V}$, lo mismo que la fórmula, $0.5/(0.5 + j0.75)$.
