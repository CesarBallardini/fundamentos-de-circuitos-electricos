*Planteo.*
En la figura 14.69, la fuente alimenta en serie el resistor de 10 Ω (arriba), el de 2 Ω y el capacitor de 1/8 F (a la derecha, de arriba abajo); $\mathbf{V}_o$ es la tensión del resistor de 2 Ω solo, con el $+$ arriba, como marcan sus signos.
Errata del enunciado: la fuente se rotula $\mathbf{V}_o$; la fuente es la entrada $\mathbf{V}_i$.
Se pide $\mathbf{H}(s) = \mathbf{V}_o/\mathbf{V}_i$.

*Ecuaciones.*
Los tres elementos están en serie; con el capacitor como $1/(sC) = 8/s\,\Omega$, la corriente y la salida son

$$
\mathbf{I} = \frac{\mathbf{V}_i}{10 + 2 + 8/s},
\qquad
\mathbf{V}_o = 2\,\mathbf{I}
$$

*Solución.*

$$
\mathbf{H}(s) = \frac{2}{12 + 8/s} = \frac{2s}{12s + 8} = \frac{0.166667\,s}{s + 0.666667}
$$

Tiene un cero en el origen y un polo en $s = -2/3$: un pasaaltas cuya ganancia de alta frecuencia es $2/12 = 1/6$.

*Verificación.*
Casos límite: en cd el capacitor es un circuito abierto, no hay corriente y $\mathbf{H}(0) = 0$; a frecuencia muy alta es un cortocircuito y queda el divisor resistivo $2/(10 + 2) = 0.166667$, el valor de la fórmula cuando $s \to \infty$.
En $\omega = 2/3\,\text{rad/s}$, el polo, $|\mathbf{H}| = (1/6)/\sqrt{2} = 0.117851$: la reactancia del capacitor, $1/(\omega C) = 12\,\Omega$, iguala la resistencia en serie.
La netlist de la caja simula el circuito a 1 THz y da $\mathbf{H}(\infty) = 1/6$.
