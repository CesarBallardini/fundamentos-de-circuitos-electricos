*Planteo.*
Por un inductor de 12 mH circula $i = 4\sin 100t\,\text{A}$; se piden la tensión en $0 < t < \pi/200\,\text{s}$ y la energía almacenada en $t = \pi/200\,\text{s}$, con la convención pasiva.

*Ecuaciones.*

$$
v = L\,\frac{di}{dt}, \qquad w = \frac{1}{2}Li^2
$$

*Solución.*

$$
v(t) = 0.012 \cdot 4 \cdot 100\cos 100t = 4.8\cos 100t\,\text{V}
$$

En $t = \pi/200\,\text{s}$, $100t = \pi/2$ y la corriente alcanza su máximo, 4 A:

$$
w = \tfrac{1}{2} \cdot 0.012 \cdot 4^2 = 0.096\,\text{J}
$$

*Verificación.*
La energía también es la integral de la potencia desde $t = 0$, donde la corriente es nula:

$$
\int_0^{\pi/200} 4.8\cos 100t \cdot 4\sin 100t\,dt = 9.6\int_0^{\pi/200}\sin 200t\,dt = 9.6 \cdot \frac{1 - \cos\pi}{200} = 0.096\,\text{J}
$$
