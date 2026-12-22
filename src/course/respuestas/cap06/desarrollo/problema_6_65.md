*Planteo.*
En la figura 6.87, los reactores de 5 H (corriente $i_1$, hacia arriba) y 20 H (corriente $i_2$, hacia arriba) están en paralelo y se conectan a la caja negra en $t = 0$, cuando se abre el interruptor que los cortocircuitaba.
La caja tiene la tensión $v(t) = 50e^{-200t}\,\text{mV}$ ($+$ arriba) y recibe la corriente $i(t) = i_1 + i_2$ por el conductor superior; $i_1(0) = 4\,\text{A}$ e $i_2(0) = -2\,\text{A}$.
Se piden a) la energía inicial de cada reactor, b) la energía que recibe la caja entre 0 e $\infty$, c) $i_1(t)$ e $i_2(t)$ y d) $i(t)$.

*Ecuaciones.*
Las corrientes $i_1$ e $i_2$ salen de cada reactor por su terminal superior, el $+$ de $v$; con la convención pasiva, $v = -L\,di_k/dt$:

$$
i_k(t) = i_k(0) - \frac{1}{L_k}\int_0^t v\,d\tau,
\qquad
w_k = \tfrac{1}{2}L_k i_k^2,
\qquad
w_{caja} = \int_0^\infty v\,i\,dt
$$

*Solución.*
a)

$$
w_5 = \tfrac{1}{2} \cdot 5 \cdot 4^2 = 40\,\text{J},
\qquad
w_{20} = \tfrac{1}{2} \cdot 20 \cdot (-2)^2 = 40\,\text{J}
$$

c) Con $\int_0^t v\,d\tau = \dfrac{0.05}{200}\left(1 - e^{-200t}\right) = 2.5 \times 10^{-4}\left(1 - e^{-200t}\right)\,\text{V·s}$:

$$
i_1 = 4 - 5 \times 10^{-5}\left(1 - e^{-200t}\right) = 3.99995 + 5 \times 10^{-5}e^{-200t}\,\text{A}
$$

$$
i_2 = -2 - 1.25 \times 10^{-5}\left(1 - e^{-200t}\right) = -2.0000125 + 1.25 \times 10^{-5}e^{-200t}\,\text{A}
$$

d)

$$
i = i_1 + i_2 = 1.9999375 + 6.25 \times 10^{-5}e^{-200t}\,\text{A}
$$

b)

$$
w_{caja} = \int_0^\infty 0.05e^{-200t}\left(1.9999375 + 6.25 \times 10^{-5}e^{-200t}\right)dt = \frac{0.05 \cdot 1.9999375}{200} + \frac{0.05 \cdot 6.25 \times 10^{-5}}{400}
$$

$$
w_{caja} = 4.99984375 \times 10^{-4} + 7.8125 \times 10^{-9} = 4.999921875 \times 10^{-4}\,\text{J} = 0.499992\,\text{mJ}
$$

La caja recibe apenas medio milijoule de los 80 J almacenados, porque la tensión es de milivolts.

*Verificación.*
Balance de energía: al final quedan $\tfrac{1}{2} \cdot 5 \cdot 3.99995^2 + \tfrac{1}{2} \cdot 20 \cdot 2.0000125^2 = 79.9995000078\,\text{J}$ en los reactores, y $80 - 79.9995000078 = 4.99992 \times 10^{-4}\,\text{J}$ es lo que recibió la caja.
En $t = 0$ las corrientes valen 4 A y $-2\,\text{A}$, los datos.
La netlist de la caja representa la caja con una fuente de esa tensión e integra $v\,i$ hasta que la exponencial se extingue.
