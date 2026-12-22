*Planteo.*
La tensión de la figura 6.68 se aplica a un reactor de 10 mH con $i(0) = 0$: sube en rampa de 0 a 5 V entre 0 y 1, salta a $-5\,\text{V}$ y vuelve en rampa a 0 en 2.
La figura no da unidades: se toma $t$ en segundos y $v$ en volts.
Se pide $i(t)$.

*Ecuaciones.*
La corriente del reactor es la integral de su tensión:

$$
i(t) = i(t_0) + \frac{1}{L}\int_{t_0}^{t} v\,d\tau,
\qquad
\frac{1}{L} = 100\,\text{H}^{-1}
$$

con $v = 5t$ en $0 < t < 1$, $v = 5t - 10$ en $1 < t < 2$ y $v = 0$ después.

*Solución.*
En $0 < t < 1$:

$$
i = 100\int_0^t 5\tau\,d\tau = 250t^2\,\text{A},
\qquad
i(1) = 250\,\text{A}
$$

En $1 < t < 2$:

$$
i = 250 + 100\int_1^t (5\tau - 10)\,d\tau = 250 + 100\left(2.5t^2 - 10t + 7.5\right) = 250t^2 - 1000t + 1000\,\text{A}
$$

En $t = 2$ la corriente vale $1000 - 2000 + 1000 = 0$, y como $v = 0$ después, $i = 0$ para $t > 2$.

*Verificación.*
Derivando: $L\,di/dt = 0.01 \cdot 500t = 5t$ en el primer tramo y $0.01\,(500t - 1000) = 5t - 10$ en el segundo, las tensiones de la figura.
El área bajo $v$ entre 0 y 2 es $2.5 - 2.5 = 0\,\text{V·s}$, de modo que la corriente vuelve a su valor inicial; en $t = 1$ la corriente es continua (250 A por los dos lados) aunque la tensión salte.
