*Planteo.*
Se pide diseñar un circuito que, con una entrada $v_i = \operatorname{sen}\omega t$, dé una salida cosenoidal.
Como $\cos\omega t = \operatorname{sen}(\omega t + 90^\circ)$, el circuito tiene que adelantar la salida $90^\circ$.
Es un problema de diseño, con otras respuestas válidas; se elige $\omega = 1000\,\text{rad/s}$ y el desfasador *RC* del esquema: dos etapas iguales, cada una con un capacitor $C$ en serie y un resistor $R$ en derivación, con la salida sobre el segundo resistor.

*Ecuaciones.*
Para una escalera de dos etapas con $\mathbf{Z}_s$ en serie y $R$ en derivación, la LCK en el nodo intermedio y el divisor de la segunda etapa dan, como en el problema 9.74 con los papeles cambiados,

$$
\frac{\mathbf{V}_o}{\mathbf{V}_i} = \frac{R^2}{\mathbf{Z}_s^2 + 3\mathbf{Z}_sR + R^2},
\qquad
\mathbf{Z}_s = \frac{1}{j\omega C} = -jX_C
$$

es decir,

$$
\frac{\mathbf{V}_o}{\mathbf{V}_i} = \frac{R^2}{R^2 - X_C^2 - j3RX_C}
$$

*Solución.*
Con $X_C = R$ el denominador queda en $-j3R^2$ y

$$
\frac{\mathbf{V}_o}{\mathbf{V}_i} = \frac{1}{-j3} = \frac{j}{3} = \frac{1}{3}\angle 90^\circ
$$

A $\omega = 1000\,\text{rad/s}$ se eligen $R = 1\,\text{k}\Omega$ y $C = 1\,\mu\text{F}$, que dan $1/(\omega C) = 1\,\text{k}\Omega = R$.
La entrada $\operatorname{sen} 1000t$ tiene fasor $1\angle -90^\circ$, de modo que

$$
\mathbf{V}_o = \frac{j}{3}\,(1\angle -90^\circ) = \frac{1}{3}\angle 0^\circ,
\qquad
v_o(t) = \tfrac{1}{3}\cos(1000t)
$$

La salida es un coseno de un tercio de la amplitud; un amplificador de ganancia 3 la llevaría a la amplitud de la entrada.

*Verificación.*
Con $\mathbf{V}_i = 1\,\text{V}$ y la salida $j/3\,\text{V}$, la tensión del nodo intermedio es $\mathbf{V}_1 = \mathbf{V}_o(R + \mathbf{Z}_s)/R = (j/3)(1 - j) = 0.333333 + j0.333333\,\text{V}$.
LCK en ese nodo, en mA: por el primer capacitor llegan $(1 - \mathbf{V}_1)/(-j1) = 0.333333 + j0.666667$, y salen $\mathbf{V}_1/1 = 0.333333 + j0.333333$ por el primer resistor y $\mathbf{V}_1/(1 - j1) = j0.333333$ hacia la segunda etapa (impedancias en kΩ), y la suma de las que salen iguala a la que llega.
La netlist de la caja simula el diseño a 1000 rad/s con $v_i$ de 1 V y da $\mathbf{V}_o/\mathbf{V}_i = j/3$.
