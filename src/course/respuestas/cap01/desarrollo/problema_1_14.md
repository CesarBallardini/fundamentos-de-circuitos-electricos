*Planteo.*
Un dispositivo tiene la tensión $v(t) = 5 \cos 2t$ V y la corriente $i(t) = 10(1 - e^{-0.5t})$ A.
Se pide la carga en $t = 1\,\text{s}$, que se toma como la carga que pasó por el dispositivo entre 0 y 1 s, y la potencia que consume en ese instante.
Se supone la convención pasiva: la corriente entra por el terminal $+$ de $v$, así que $v\,i$ es la potencia absorbida.
No hay circuito: un solo dispositivo con sus funciones de tensión y corriente.

*Ecuaciones.*

$$
q = \int_0^1 i(t)\,dt, \qquad p(1) = v(1)\,i(1)
$$

*Solución.*
a) La primitiva de $1 - e^{-0.5t}$ es $t + 2e^{-0.5t}$:

$$
q = 10\left[t + 2e^{-0.5t}\right]_0^1 = 10\,(1 + 2 \cdot 0.606531 - 2) = 2.131\,\text{C}
$$

b) Con $\cos 2 = -0.416147$ y $i(1) = 10\,(1 - 0.606531) = 3.93469\,\text{A}$:

$$
p(1) = 5 \cdot (-0.416147) \cdot 3.93469 = -8.187\,\text{W}
$$

La potencia absorbida es negativa: en ese instante el dispositivo entrega potencia.

*Verificación.*
a) Por la regla de Simpson con los puntos 0, 0.5 y 1 s, donde $i$ vale 0, 2.21199 y 3.93469 A:

$$
q \approx \frac{1}{6}\left(0 + 4 \cdot 2.21199 + 3.93469\right) = 2.1304\,\text{C}
$$

que difiere de la integral exacta en menos de 0.01 %.
b) El signo es el esperado: 2 rad está entre $\pi/2$ y $\pi$, donde el coseno es negativo, mientras que la corriente es positiva para todo $t > 0$.
