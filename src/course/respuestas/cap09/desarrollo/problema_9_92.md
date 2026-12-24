*Planteo.*
Una línea de transmisión tiene una impedancia serie $\mathbf{Z} = 100\angle 75^\circ\,\Omega$ y una admitancia en paralelo $\mathbf{Y} = 450\angle 48^\circ\,\mu\text{S}$.
Se piden a) la impedancia característica $\mathbf{Z}_o = \sqrt{\mathbf{Z}/\mathbf{Y}}$ y b) la constante de propagación $\gamma = \sqrt{\mathbf{Z}\mathbf{Y}}$.

*Ecuaciones.*
En forma polar, la raíz cuadrada de un complejo toma la raíz del módulo y la mitad del ángulo:

$$
\sqrt{A\angle\theta} = \sqrt{A}\,\angle\frac{\theta}{2}
$$

Es la raíz principal; la otra tiene el signo opuesto (difiere en $180^\circ$).

*Solución.*
a) $\mathbf{Z}/\mathbf{Y} = \dfrac{100}{450 \times 10^{-6}}\angle(75^\circ - 48^\circ) = 222\,222\angle 27^\circ\,\Omega^2$, de modo que

$$
\mathbf{Z}_o = \sqrt{222\,222}\,\angle 13.5^\circ = 471.405\angle 13.5^\circ = 458.380 + j110.047\,\Omega
$$

b) $\mathbf{Z}\mathbf{Y} = 100 \cdot 450 \times 10^{-6}\angle(75^\circ + 48^\circ) = 0.045\angle 123^\circ$, de modo que

$$
\gamma = \sqrt{0.045}\,\angle 61.5^\circ = 0.212132\angle 61.5^\circ = 0.101221 + j0.186425
$$

*Verificación.*
El producto y el cociente devuelven los datos: $\mathbf{Z}_o\gamma = 471.405 \cdot 0.212132\angle(13.5^\circ + 61.5^\circ) = 100\angle 75^\circ = \mathbf{Z}$ y $\gamma/\mathbf{Z}_o = (0.212132/471.405)\angle(61.5^\circ - 13.5^\circ) = 450 \times 10^{-6}\angle 48^\circ = \mathbf{Y}$.
En forma rectangular, $(458.380 + j110.047)^2 = 198\,001 + j100\,887 = 222\,222\angle 27^\circ$, el cociente de a).
No hay circuito: es aritmética de complejos, que la caja de código repite en Python y en Octave.
