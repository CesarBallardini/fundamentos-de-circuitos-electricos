*Planteo.*
En la figura 10.50, la fuente $2\cos 10t\,\text{V}$ ($+$ arriba) entrega $i$ por el resistor de 1 Ω hasta el nodo superior $b$, del que bajan en paralelo el capacitor de 1 F, el inductor de 1 H y otro resistor de 1 Ω.
Se pide $i$ en estado estable senoidal.

*Ecuaciones.*
Con $\omega = 10\,\text{rad/s}$, la fuente es el fasor $2\angle 0^\circ\,\text{V}$, el capacitor vale $1/(j10 \cdot 1) = -j0.1\,\Omega$ y el inductor $j10 \cdot 1 = j10\,\Omega$.
La LCK en $b$, con la línea inferior como referencia, es

$$
\frac{2 - \mathbf{V}_b}{1} = \mathbf{V}_b\left(j10 + \frac{1}{j10} + 1\right),
\qquad
\mathbf{I} = \frac{2 - \mathbf{V}_b}{1}
$$

*Solución.*
La admitancia de las tres ramas en paralelo es $1 + j10 - j0.1 = 1 + j9.9\,\text{S}$, de modo que

$$
\mathbf{V}_b = \frac{2}{1 + (1 + j9.9)} = \frac{2}{2 + j9.9} = 0.0392118 - j0.194099 = 0.19802\angle -78.5788^\circ\,\text{V}
$$

$$
\mathbf{I} = 2 - \mathbf{V}_b = 1.96079 + j0.194099 = 1.97037\angle 5.6533^\circ\,\text{A},
\qquad
i(t) = 1.97\cos(10t + 5.653^\circ)\,\text{A}
$$

El capacitor, casi un corto a esta frecuencia, deja a $b$ cerca de la referencia: la corriente es casi la de la fuente sobre el resistor de 1 Ω.

*Verificación.*
Otro método: la impedancia que ve la fuente es $1 + 1/(1 + j9.9) = 1.0101 - j0.0999899\,\Omega$, y $2/(1.0101 - j0.0999899) = 1.97037\angle 5.6533^\circ\,\text{A}$.
Balance de potencia media: la fuente entrega $\tfrac{1}{2} \cdot 2 \operatorname{Re}\mathbf{I} = 1.96079\,\text{W}$, y los resistores absorben $\tfrac{1}{2} \cdot 1.97037^2 = 1.94118\,\text{W}$ y $\tfrac{1}{2} \cdot 0.19802^2 = 0.0196059\,\text{W}$, que suman 1.96079 W.
La netlist de la caja simula el circuito a 10 rad/s y da el mismo fasor.
