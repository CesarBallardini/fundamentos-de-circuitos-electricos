*Planteo.*
Con $v(t) = 20\cos(5t - 30^\circ)\,\text{V}$, se pide $10v + 4\,dv/dt - 2\int_{-\infty}^{t} v\,dt$, con la integral nula en $t = -\infty$ (sin constante).

*Ecuaciones.*
Con $\omega = 5\,\text{rad/s}$, derivar multiplica el fasor por $j\omega$ e integrar lo divide por $j\omega$:

$$
\mathbf{Y} = \mathbf{V}\left(10 + 4j\omega - \frac{2}{j\omega}\right) = \mathbf{V}(10 + j20 + j0.4),
\qquad
\mathbf{V} = 20\angle -30^\circ
$$

*Solución.*
$10 + j20.4 = 22.7192\angle 63.8861^\circ$, así que

$$
\mathbf{Y} = (20\angle -30^\circ)(22.7192\angle 63.8861^\circ) = 454.4\angle 33.89^\circ\,\text{V}
$$

y el resultado es $454.4\cos(5t + 33.89^\circ)\,\text{V}$.

*Verificación.*
En el tiempo, con $x = 5t - 30^\circ$: $10v = 200\cos x$, $4\,dv/dt = -400\operatorname{sen} x$ y $-2\int v\,dt = -2 \cdot 4\operatorname{sen} x = -8\operatorname{sen} x$.
La suma, $200\cos x - 408\operatorname{sen} x$, tiene amplitud $\sqrt{200^2 + 408^2} = 454.383$ y adelanta $\arctan(408/200) = 63.886^\circ$ a $\cos x$: $454.383\cos(5t - 30^\circ + 63.886^\circ)$.
