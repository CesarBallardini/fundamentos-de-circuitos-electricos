*Planteo.*
Errata del enunciado: en a), la condición inicial es «a(0) = 1 C»; se toma $q(0) = 1\,\text{C}$.
Se conoce la corriente $i(t)$ que atraviesa un dispositivo y la carga inicial $q(0)$ en cuatro casos, y se pide la carga $q(t)$.
La carga es la integral de la corriente más lo que había en $t = 0$.
No hay circuito: sólo la relación entre corriente y carga.

*Ecuaciones.*

$$
q(t) = q(0) + \int_0^t i(\tau)\,d\tau
$$

Para d) se usa la primitiva

$$
\int e^{a\tau} \sin b\tau\,d\tau = \frac{e^{a\tau}\,(a \sin b\tau - b \cos b\tau)}{a^2 + b^2}
$$

*Solución.*
a) Con $i = 3\,\text{A}$ y $q(0) = 1\,\text{C}$: $q = 3t + 1\,\text{C}$.

b) Con $i = 2t + 5\,\text{mA}$ y $q(0) = 0$: $q = t^2 + 5t\,\text{mC}$.

c) Con $i = 20 \cos(10t + \pi/6)\,\text{μA}$ y $q(0) = 2\,\text{μC}$:

$$
q = 2 + \frac{20}{10}\left[\sin(10t + \pi/6) - \sin(\pi/6)\right] = 2 + 2\sin(10t + \pi/6) - 1 = 2\sin(10t + \pi/6) + 1\,\text{μC}
$$

d) Con $i = 10 e^{-30t} \sin 40t\,\text{A}$ y $q(0) = 0$, la primitiva con $a = -30$ y $b = 40$ ($a^2 + b^2 = 2500$) da

$$
q = \frac{10}{2500}\left[e^{-30\tau}(-30 \sin 40\tau - 40 \cos 40\tau)\right]_0^t
= 0.16 - e^{-30t}\,(0.16 \cos 40t + 0.12 \sin 40t)\,\text{C}
$$

*Verificación.*
Cada resultado vale $q(0)$ en $t = 0$: a) 1 C, b) 0, c) $2 \cdot 0.5 + 1 = 2\,\text{μC}$ y d) $0.16 - 0.16 = 0$.
Al derivar d) se recupera la corriente:

$$
\frac{dq}{dt} = e^{-30t}\left[30(0.16 \cos 40t + 0.12 \sin 40t) + 6.4 \sin 40t - 4.8 \cos 40t\right] = 10 e^{-30t} \sin 40t
$$

Caso límite de d): la carga final, $0.16\,\text{C}$, es la integral completa $10 \int_0^\infty e^{-30\tau} \sin 40\tau\,d\tau = 10 \cdot 40/(30^2 + 40^2) = 0.16\,\text{C}$.
