*Planteo.*
Una red lineal recibe la corriente $4\cos(\omega t + 20^\circ)\,\text{A}$ y da la tensión $10\cos(\omega t + 110^\circ)\,\text{V}$; se pide la impedancia asociada, $\mathbf{Z} = \mathbf{V}/\mathbf{I}$.
La red no se describe por dentro: sólo se conocen la entrada y la salida.

*Ecuaciones.*
Los fasores son $\mathbf{I} = 4\angle 20^\circ\,\text{A}$ y $\mathbf{V} = 10\angle 110^\circ\,\text{V}$, y

$$
\mathbf{Z} = \frac{\mathbf{V}}{\mathbf{I}} = \frac{10}{4}\angle(110^\circ - 20^\circ)
$$

*Solución.*

$$
\mathbf{Z} = 2.5\angle 90^\circ\,\Omega = j2.5\,\Omega
$$

Es una reactancia inductiva pura: la tensión se adelanta $90^\circ$ a la corriente.

*Verificación.*
$\mathbf{Z}\mathbf{I} = (2.5\angle 90^\circ)(4\angle 20^\circ) = 10\angle 110^\circ\,\text{V}$, la tensión dada.
Para un inductor, $\mathbf{Z} = j\omega L$, y el resultado corresponde a $L = 2.5/\omega$; como $\omega$ no se da, la inductancia queda en función de ella.
