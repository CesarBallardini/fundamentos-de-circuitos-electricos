*Planteo.*
Se piden tres integrales: a) la del escalón $u(\lambda)$ desde 1 hasta $t$; b) la de la rampa $r(t-1)$ entre 0 y 4; c) la de $(t-6)^2\,\delta(t-2)$ entre 1 y 5.

*Ecuaciones.*
El escalón vale 1 para $\lambda > 0$ y 0 antes; la rampa $r(t-1)$ vale $t - 1$ para $t > 1$ y 0 antes.
Para el impulso, la integral vale el resto del integrando en el instante del impulso si ese instante está dentro del intervalo, y 0 si no.

*Solución.*
a) Para $t > 0$, todo el intervalo entre 1 y $t$ está en $\lambda > 0$, donde el escalón vale 1, y la integral es $t - 1$ (negativa si $0 < t < 1$, porque el límite superior queda debajo del inferior).
Para $t < 0$, $\int_1^t u\,d\lambda = -\int_t^1 u\,d\lambda = -1$.
Las dos expresiones se juntan en

$$
\int_1^t u(\lambda)\,d\lambda = r(t) - 1
$$

b) Sólo cuenta el tramo de 1 a 4, donde la rampa vale $t - 1$:

$$
\int_1^4 (t - 1)\,dt = \frac{(4 - 1)^2}{2} = 4.5
$$

c) El impulso está en $t = 2$, dentro de $[1, 5]$:

$$
(2 - 6)^2 = 16
$$

*Verificación.*
a) La derivada de $r(t) - 1$ es $u(t)$, el integrando, y en $t = 1$ vale $1 - 1 = 0$, como toda integral con los dos límites iguales.
b) Es el área de un triángulo de base 3 y altura 3: $3 \cdot 3/2 = 4.5$.
c) Si el intervalo fuera $[3, 5]$, el impulso quedaría afuera y la integral valdría 0; con $[1, 5]$ lo contiene.
