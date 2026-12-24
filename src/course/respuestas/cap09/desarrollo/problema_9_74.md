*Planteo.*
Se pide diseñar un circuito *RL* cuya tensión de salida $v_o$ adelante $90^\circ$ a la de entrada $v_i$.
Es un problema de diseño, con otras respuestas válidas; la frecuencia de trabajo se elige, $\omega = 1000\,\text{rad/s}$.
El esquema muestra el diseño adoptado: dos etapas iguales, cada una con un resistor $R$ en serie y un inductor $L$ en derivación, con la salida sobre el segundo inductor.

*Ecuaciones.*
Una sola etapa da $\mathbf{V}_o/\mathbf{V}_i = j\omega L/(R + j\omega L)$, cuyo adelanto, $90^\circ - \arctan(\omega L/R)$, sólo se acerca a $90^\circ$ cuando $\omega L$ es mucho menor que $R$, con una salida casi nula.
Con dos etapas, llamando $\mathbf{Z} = j\omega L = jX$ y $\mathbf{V}_1$ a la tensión del primer inductor, el divisor de la segunda etapa y la LCK en el nodo intermedio dan

$$
\mathbf{V}_o = \mathbf{V}_1\,\frac{\mathbf{Z}}{R + \mathbf{Z}},
\qquad
\frac{\mathbf{V}_i - \mathbf{V}_1}{R} = \frac{\mathbf{V}_1}{\mathbf{Z}} + \frac{\mathbf{V}_1}{R + \mathbf{Z}}
$$

y, eliminando $\mathbf{V}_1$,

$$
\frac{\mathbf{V}_o}{\mathbf{V}_i} = \frac{\mathbf{Z}^2}{R^2 + 3R\mathbf{Z} + \mathbf{Z}^2} = \frac{-X^2}{R^2 - X^2 + j3RX}
$$

*Solución.*
El cociente es imaginario puro positivo (adelanto de $90^\circ$) cuando el denominador es imaginario puro, es decir, con $R = X = \omega L$:

$$
\frac{\mathbf{V}_o}{\mathbf{V}_i} = \frac{-X^2}{j3X^2} = \frac{j}{3} = \frac{1}{3}\angle 90^\circ
$$

Con $\omega = 1000\,\text{rad/s}$ se eligen $R = 10\,\Omega$ y $L = 10\,\text{mH}$, de modo que $\omega L = 10\,\Omega = R$.
La salida adelanta $90^\circ$ a la entrada y tiene un tercio de su amplitud; cualquier otro par con $R = \omega L$ sirve a la frecuencia elegida.

*Verificación.*
Con $\mathbf{V}_i = 1\,\text{V}$: $\mathbf{V}_o = j/3\,\text{V}$ y $\mathbf{V}_1 = \mathbf{V}_o(R + \mathbf{Z})/\mathbf{Z} = (j/3)(10 + j10)/(j10) = 0.333333 + j0.333333\,\text{V}$.
LCK en el nodo intermedio: por el primer resistor llegan $(1 - \mathbf{V}_1)/10 = 0.0666667 - j0.0333333\,\text{A}$, y salen $\mathbf{V}_1/(j10) = 0.0333333 - j0.0333333\,\text{A}$ por el primer inductor y $\mathbf{V}_1/(10 + j10) = 0.0333333\,\text{A}$ hacia la segunda etapa, y la suma de las que salen iguala a la que llega.
La netlist de la caja simula el diseño a 1000 rad/s con $v_i$ de 1 V y da $\mathbf{V}_o/\mathbf{V}_i = j/3$.
