*Planteo.*
Se piden las derivadas de a) $u(t-1)\,u(t+1)$, b) $r(t-6)\,u(t-2)$ y c) $\operatorname{sen}(4t)\,u(t-3)$.

*Ecuaciones.*
La derivada del escalón es el impulso, $du(t-a)/dt = \delta(t-a)$, y la de la rampa es el escalón, $dr(t-a)/dt = u(t-a)$.
Para un producto con un escalón vale la regla del producto y $f(t)\,\delta(t-a) = f(a)\,\delta(t-a)$.

*Solución.*
a) El producto vale 1 sólo cuando los dos escalones valen 1, es decir, para $t > 1$: $u(t-1)\,u(t+1) = u(t-1)$, y

$$
\frac{d}{dt}\left[u(t-1)\,u(t+1)\right] = \delta(t-1)
$$

b) La rampa $r(t-6)$ es nula antes de $t = 6$, y desde allí el escalón $u(t-2)$ ya vale 1: el producto es $r(t-6)$, y

$$
\frac{d}{dt}\left[r(t-6)\,u(t-2)\right] = u(t-6)
$$

c) Por la regla del producto, con $\operatorname{sen} 12 = -0.53657$ (en radianes):

$$
\frac{d}{dt}\left[\operatorname{sen}(4t)\,u(t-3)\right]
= 4\cos(4t)\,u(t-3) + \operatorname{sen}(4t)\,\delta(t-3)
= 4\cos(4t)\,u(t-3) - 0.5366\,\delta(t-3)
$$

*Verificación.*
Se integra cada derivada desde un instante anterior al primer cambio.
a) La integral de $\delta(t-1)$ es $u(t-1)$, el producto original.
b) La integral de $u(t-6)$ es $r(t-6)$.
c) Para $t > 3$, $\int_3^t 4\cos 4\lambda\,d\lambda = \operatorname{sen} 4t - \operatorname{sen} 12$, y el impulso suma su área, $\operatorname{sen} 12$: queda $\operatorname{sen} 4t$, que es la función original después de $t = 3$; antes de $t = 3$ todo es 0.
El impulso aparece porque la función salta en $t = 3$ de 0 a $\operatorname{sen} 12$.
