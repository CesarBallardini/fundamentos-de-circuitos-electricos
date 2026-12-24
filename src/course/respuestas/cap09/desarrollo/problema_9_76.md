*Planteo.*
Para tres pares de senoides de la misma frecuencia se pide decidir si $v_1$ se adelanta o se atrasa respecto de $v_2$, y en cuántos grados:
a) $v_1 = 10\cos(5t - 20^\circ)$ y $v_2 = 8\operatorname{sen} 5t$; b) $v_1 = 19\cos(2t + 90^\circ)$ y $v_2 = 6\operatorname{sen} 2t$; c) $v_1 = -4\cos 10t$ y $v_2 = 15\operatorname{sen} 10t$.

*Ecuaciones.*
Se lleva cada señal a la forma coseno con amplitud positiva, con $\operatorname{sen}\theta = \cos(\theta - 90^\circ)$ y $-\cos\theta = \cos(\theta + 180^\circ)$.
El adelanto de $v_1$ sobre $v_2$ es la diferencia de fases $\phi_1 - \phi_2$, llevada al intervalo $(-180^\circ, 180^\circ]$; es el ángulo del cociente de fasores $\mathbf{V}_1/\mathbf{V}_2$.

*Solución.*
a) $v_2 = 8\cos(5t - 90^\circ)$, así que $\phi_1 - \phi_2 = -20^\circ + 90^\circ = 70^\circ$: $v_1$ se adelanta $70^\circ$ a $v_2$.

b) $v_2 = 6\cos(2t - 90^\circ)$, así que $\phi_1 - \phi_2 = 90^\circ + 90^\circ = 180^\circ$: las dos señales están en oposición, y es lo mismo decir que $v_1$ se adelanta o se atrasa $180^\circ$.

c) $v_1 = 4\cos(10t + 180^\circ)$ y $v_2 = 15\cos(10t - 90^\circ)$, así que $\phi_1 - \phi_2 = 270^\circ$, que equivale a $-90^\circ$: $v_1$ se atrasa $90^\circ$ de $v_2$.

*Verificación.*
Con los cocientes de fasores: a) $(10\angle -20^\circ)/(8\angle -90^\circ) = 1.25\angle 70^\circ$; b) $(19\angle 90^\circ)/(6\angle -90^\circ) = 3.16667\angle 180^\circ$, real negativo; c) $(-4)/(15\angle -90^\circ) = -j0.266667 = 0.266667\angle -90^\circ$.
En c), en el tiempo: $v_2 = 15\operatorname{sen} 10t$ pasa por su máximo en $10t = 90^\circ$, y $v_1 = -4\cos 10t$ lo hace en $10t = 180^\circ$, un cuarto de período después, como corresponde a un atraso de $90^\circ$.
No hay circuito: la caja de código hace las mismas cuentas en Python y en Octave.
