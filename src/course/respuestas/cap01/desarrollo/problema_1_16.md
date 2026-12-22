*Planteo.*
La figura 1.27 da la corriente y la tensión de un dispositivo: la corriente sube en línea recta de 0 a 60 mA entre 0 y 2 s y baja en línea recta a 0 en 4 s; la tensión vale 5 V entre 0 y 2 s y $-5$ V entre 2 y 4 s.
Se pide la gráfica de la potencia suministrada al dispositivo para $t > 0$ y la energía total que absorbe entre 0 y 4 s.
Se supone la convención pasiva (la corriente entra por el terminal $+$), así que $p = v\,i$ es la potencia absorbida.
No hay circuito: un solo dispositivo con sus gráficas de tensión y corriente.

*Ecuaciones.*
En cada tramo:

$$
p(t) = v(t)\,i(t), \qquad W = \int_0^4 p\,dt
$$

con $i = 30t$ mA entre 0 y 2 s e $i = 120 - 30t$ mA entre 2 y 4 s.

*Solución.*
a) La potencia por tramos:

$$
p(t) =
\begin{cases}
5 \cdot 30t = 150t\,\text{mW}, & 0 < t < 2\,\text{s} \\
-5\,(120 - 30t) = 150t - 600\,\text{mW}, & 2 < t < 4\,\text{s} \\
0, & t > 4\,\text{s}
\end{cases}
$$

La gráfica sube en línea recta de 0 a 300 mW, salta a $-300$ mW en $t = 2\,\text{s}$ y vuelve en línea recta a 0 en 4 s.

b) La energía de cada tramo:

$$
\begin{aligned}
W_{0\text{–}2} &= \int_0^2 150t\,dt = 75 \cdot 2^2 = 300\,\text{mJ} \\
W_{2\text{–}4} &= \int_2^4 (150t - 600)\,dt = 75\,(4^2 - 2^2) - 600 \cdot 2 = 900 - 1200 = -300\,\text{mJ}
\end{aligned}
$$

En total, $W = 300 - 300 = 0$: lo que el dispositivo absorbe en los primeros 2 s lo devuelve en los 2 s siguientes.

*Verificación.*
Por áreas: cada tramo de $p(t)$ es un triángulo de base 2 s y altura 300 mW, el primero positivo y el segundo negativo, de área $\tfrac{1}{2} \cdot 2 \cdot 300 = 300\,\text{mJ}$ cada uno.
Por simetría: la corriente es simétrica respecto de $t = 2\,\text{s}$ y la tensión cambia de signo allí, así que $p(2 + \tau) = -p(2 - \tau)$ y las dos áreas se cancelan.
