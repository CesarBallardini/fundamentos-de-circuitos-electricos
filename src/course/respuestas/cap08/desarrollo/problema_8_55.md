*Planteo.*
En la figura 8.101, del nodo $a$ bajan a la línea inferior el capacitor de 0.1 F (tensión $v$, $+$ arriba) y la fuente dependiente $i/4$, con la flecha hacia $a$; el resistor de 2 Ω une $a$ con el nodo $b$, del que baja el capacitor de 0.5 F, recorrido hacia arriba por la corriente $i$.
Con $v(0^+) = 4\,\text{V}$ e $i(0^+) = 2\,\text{A}$, se pide $v(t)$ para $t > 0$.

*Ecuaciones.*
La corriente $i$ sube por el capacitor de 0.5 F y pasa de $b$ a $a$ por el de 2 Ω, así que $v_b = v + 2i$ e $i = -0.5\,dv_b/dt$.
La LCK en $a$ es

$$
0.1\,\frac{dv}{dt} = \frac{i}{4} + i = 1.25i
\quad\Rightarrow\quad
\frac{dv}{dt} = 12.5i
$$

$$
i = -0.5\left(\frac{dv}{dt} + 2\,\frac{di}{dt}\right) = -6.25i - \frac{di}{dt}
\quad\Rightarrow\quad
\frac{di}{dt} = -7.25i
$$

Derivando la primera, $d^2v/dt^2 = 12.5\,di/dt = -7.25\,dv/dt$: la ecuación característica es $s^2 + 7.25s = 0$, con raíces $0$ y $-7.25\,\text{s}^{-1}$.

*Solución.*
Valores iniciales: $v(0^+) = 4\,\text{V}$ y $dv/dt(0^+) = 12.5 \cdot 2 = 25\,\text{V/s}$.
La raíz nula da un término constante: $i = 2e^{-7.25t}\,\text{A}$ y

$$
v = 4 + 12.5\int_0^t 2e^{-7.25\tau}\,d\tau = 4 + \frac{25}{7.25}\left(1 - e^{-7.25t}\right)
$$

$$
v(t) = 7.448 - 3.448e^{-7.25t}\,\text{V}, \quad t > 0
$$

El valor final es $v(\infty) = 4 + 3.448276 = 7.448276\,\text{V}$, no cero: el circuito no tiene resistencia que descargue los capacitores hacia la referencia.

*Verificación.*
Una cantidad se conserva: $\frac{d}{dt}(0.1v) = 1.25i$ y $\frac{d}{dt}(0.5v_b) = -i$, así que $Q = 0.1v + 1.25 \cdot 0.5v_b$ es constante.
Al principio $v_b = 4 + 2 \cdot 2 = 8\,\text{V}$ y $Q = 0.4 + 5 = 5.4$; al final $i = 0$, $v_b = v$ y $0.725v = 5.4$, es decir, $v(\infty) = 7.448276\,\text{V}$.
La simulación de la netlist de la caja da $v(\infty) = 7.44828\,\text{V}$.
