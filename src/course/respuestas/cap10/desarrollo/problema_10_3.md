*Planteo.*
En la figura 10.52, la fuente $16\operatorname{sen} 4t\,\text{V}$ ($+$ arriba) llega al nodo superior $A$ a través del resistor de 4 Ω y el capacitor de $\tfrac{1}{12}\,\text{F}$ en serie.
De $A$ bajan a la línea inferior el resistor de 1 Ω, con $v_o$ ($+$ arriba), y la fuente $2\cos 4t\,\text{A}$, cuya flecha sube hacia $A$; de $A$ sale también la rama del inductor de 2 H y el resistor de 6 Ω, hasta la línea inferior.
Se pide $v_o$.

*Ecuaciones.*
Con $\omega = 4\,\text{rad/s}$ y referencia coseno, $16\operatorname{sen} 4t$ es el fasor $16\angle -90^\circ = -j16\,\text{V}$ y la fuente de corriente es $2\angle 0^\circ\,\text{A}$.
El capacitor vale $1/(j4/12) = -j3\,\Omega$ y el inductor $j4 \cdot 2 = j8\,\Omega$: la rama de la izquierda es $\mathbf{Z}_1 = 4 - j3\,\Omega$ y la de la derecha $\mathbf{Z}_2 = 6 + j8\,\Omega$.
La LCK en $A$, con $\mathbf{V}_A = \mathbf{V}_o$:

$$
\frac{-j16 - \mathbf{V}_o}{4 - j3} + 2 = \frac{\mathbf{V}_o}{1} + \frac{\mathbf{V}_o}{6 + j8}
$$

*Solución.*
$1/(4 - j3) = 0.16 + j0.12\,\text{S}$, $1/(6 + j8) = 0.06 - j0.08\,\text{S}$ y $-j16/(4 - j3) = 1.92 - j2.56\,\text{A}$, así que

$$
\mathbf{V}_o\,(0.16 + j0.12 + 1 + 0.06 - j0.08) = 1.92 - j2.56 + 2
\quad\Rightarrow\quad
\mathbf{V}_o = \frac{3.92 - j2.56}{1.22 + j0.04}
$$

$$
\mathbf{V}_o = 3.14094 - j2.20134 = 3.83555\angle -35.0249^\circ\,\text{V},
\qquad
v_o(t) = 3.836\cos(4t - 35.02^\circ)\,\text{V}
$$

*Verificación.*
Superposición.
Sólo la fuente de tensión (la de corriente abierta): $1 \parallel \mathbf{Z}_2 = 0.938053 + j0.0707965\,\Omega$ y el divisor da $\mathbf{V}_o' = -j16 \cdot (1 \parallel \mathbf{Z}_2)/(\mathbf{Z}_1 + 1 \parallel \mathbf{Z}_2) = 1.50336 - j2.14765\,\text{V}$.
Sólo la fuente de corriente (la de tensión en corto): $\mathbf{Z}_1 \parallel 1 \parallel \mathbf{Z}_2 = 0.818792 - j0.0268456\,\Omega$ y $\mathbf{V}_o'' = 2 \cdot (0.818792 - j0.0268456) = 1.63758 - j0.0536913\,\text{V}$.
La suma, $3.14094 - j2.20134\,\text{V}$, es el resultado.
La netlist de la caja simula el circuito a 4 rad/s y da el mismo fasor.
