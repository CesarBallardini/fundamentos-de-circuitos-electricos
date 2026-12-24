*Planteo.*
En la figura 10.123, la fuente $v_s = 4\cos(1000t - 60^\circ)\,\text{V}$ ($+$ arriba) llega por el capacitor de 0.1 µF a la entrada inversora del primer amplificador, que tiene 20 kΩ de realimentación hasta su salida $v_{o1}$.
$v_{o1}$ llega por el resistor de 10 kΩ a la entrada inversora del segundo, que tiene el capacitor de 0.2 µF de realimentación hasta la salida $v_o$; el resistor de 50 kΩ lleva $v_o$ de vuelta a la entrada inversora del primero.
Las entradas no inversoras están en la referencia.
Se pide $v_o(t)$.

*Ecuaciones.*
A 1000 rad/s: $1/(j1000 \cdot 0.1 \times 10^{-6}) = -j10\,\text{k}\Omega$ y $1/(j1000 \cdot 0.2 \times 10^{-6}) = -j5\,\text{k}\Omega$; $\mathbf{V}_s = 4\angle -60^\circ = 2 - j3.4641\,\text{V}$.
Cada entrada inversora es una tierra virtual que no toma corriente; la LCK en la del segundo y en la del primero (en milisiemens, con kΩ):

$$
\frac{\mathbf{V}_{o1}}{10} + \frac{\mathbf{V}_o}{-j5} = 0,
\qquad
\frac{\mathbf{V}_s}{-j10} + \frac{\mathbf{V}_{o1}}{20} + \frac{\mathbf{V}_o}{50} = 0
$$

*Solución.*
La primera da $\mathbf{V}_{o1} = -j2\,\mathbf{V}_o$; en la segunda, $j0.1\,\mathbf{V}_s - j0.1\,\mathbf{V}_o + 0.02\,\mathbf{V}_o = 0$:

$$
\mathbf{V}_o = \frac{-j0.1}{0.02 - j0.1}\,\mathbf{V}_s = (0.961538 - j0.192308)(2 - j3.4641) = 1.2569 - j3.71548 = 3.92232\angle -71.3099^\circ\,\text{V}
$$

$$
v_o(t) = 3.922\cos(1000t - 71.31^\circ)\,\text{V}
$$

*Verificación.*
Con $\mathbf{V}_o$ hallado, $\mathbf{V}_{o1} = -j2\,\mathbf{V}_o = -7.43096 - j2.51381\,\text{V}$, y las dos LCK se cumplen: $j0.1\,\mathbf{V}_s + \mathbf{V}_{o1}/20 + \mathbf{V}_o/50 = 0$ y $\mathbf{V}_{o1}/10 + j0.2\,\mathbf{V}_o = 0$.
El módulo de la ganancia, $0.980581 = 0.1/\sqrt{0.02^2 + 0.1^2}$, y su fase, $-90^\circ + 78.6901^\circ = -11.3099^\circ$, dan $3.92232\angle -71.3099^\circ\,\text{V}$ con la entrada de $4\angle -60^\circ$.
La netlist de la caja simula los dos amplificadores como fuentes controladas.
