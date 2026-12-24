*Planteo.*
Se piden, con fasores, a) $v = 50\cos(\omega t + 30^\circ) + 30\cos(\omega t - 90^\circ)\,\text{V}$ y b) $i = 15\cos(\omega t + 45^\circ) - 10\operatorname{sen}(\omega t + 45^\circ)\,\text{A}$.
La pulsación $\omega$ queda genérica.

*Ecuaciones.*
Cada término pasa a su fasor; $\operatorname{sen}(\omega t + 45^\circ) = \cos(\omega t - 45^\circ)$ tiene el fasor $1\angle -45^\circ$.

*Solución.*
a) $50\angle 30^\circ + 30\angle -90^\circ = (43.3013 + j25) - j30 = 43.3013 - j5 = 43.5890\angle -6.58678^\circ$:

$$
v = 43.59\cos(\omega t - 6.587^\circ)\,\text{V}
$$

b) $15\angle 45^\circ - 10\angle -45^\circ = (10.6066 + j10.6066) - (7.07107 - j7.07107) = 3.53553 + j17.6777 = 18.0278\angle 78.6901^\circ$:

$$
i = 18.03\cos(\omega t + 78.69^\circ)\,\text{A}
$$

La respuesta impresa en el apéndice G para a), $43.49\cos(\omega t - 6.59^\circ)\,\text{V}$, tiene un dígito cambiado en la amplitud; el ángulo es correcto.

*Verificación.*
a) Desarrollando, $v = 43.3013\cos\omega t - 25\operatorname{sen}\omega t + 30\operatorname{sen}\omega t = 43.3013\cos\omega t + 5\operatorname{sen}\omega t$, de amplitud $\sqrt{1875 + 25} = \sqrt{1900} = 43.589$ y fase $-\arctan(5/43.3013) = -6.5868^\circ$.
b) Con $x = \omega t + 45^\circ$, $15\cos x - 10\operatorname{sen} x$ tiene amplitud $\sqrt{15^2 + 10^2} = 18.0278$ y adelanta $\arctan(10/15) = 33.690^\circ$ a $\cos x$: la fase es $45^\circ + 33.690^\circ = 78.690^\circ$.
