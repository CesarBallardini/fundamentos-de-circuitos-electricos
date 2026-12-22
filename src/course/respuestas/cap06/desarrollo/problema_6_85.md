*Planteo.*
Un generador produce la onda cuadrada de la figura 6.94a), de $+5\,\text{V}$ y $-5\,\text{V}$ con semiperíodo de 1 ms; se quiere obtener la corriente triangular de la figura 6.94b), que sube de 0 a 4 A en 1 ms y vuelve a 0 en el milisegundo siguiente.
Se pide qué componente hace esa conversión y su valor, si parte descargado.

*Ecuaciones.*
Una corriente que sube en rampa mientras la tensión es constante es la integral de la tensión: es el comportamiento de un reactor,

$$
v = L\,\frac{di}{dt}
\quad\Leftrightarrow\quad
i(t) = i(0) + \frac{1}{L}\int_0^t v\,d\tau
$$

Un resistor daría una corriente cuadrada y un capacitor, $i = C\,dv/dt$, sólo impulsos en los saltos.

*Solución.*
En el primer milisegundo $di/dt = 4\,\text{A}/1\,\text{ms} = 4000\,\text{A/s}$ con $v = 5\,\text{V}$:

$$
L = \frac{v}{di/dt} = \frac{5}{4000} = 1.25 \times 10^{-3}\,\text{H} = 1.25\,\text{mH}
$$

*Verificación.*
Con $-5\,\text{V}$, la pendiente es $-5/1.25\,\text{mH} = -4000\,\text{A/s}$: la corriente baja de 4 A a 0 en 1 ms, como en la figura, y con $i(0) = 0$ el triángulo se repite.
La energía en el pico, $\tfrac{1}{2} \cdot 1.25\,\text{mH} \cdot 4^2 = 10\,\text{mJ}$, es la que entrega el generador en el primer milisegundo: $\int_0^{1\,\text{ms}} 5 \cdot 4000t\,dt = 10\,\text{mJ}$.
