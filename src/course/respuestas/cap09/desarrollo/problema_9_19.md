*Planteo.*
Se piden, con fasores, las sumas a) $3\cos(20t + 10^\circ) - 5\cos(20t - 30^\circ)$, b) $40\operatorname{sen} 50t + 30\cos(50t - 45^\circ)$ y c) $20\operatorname{sen} 400t + 10\cos(400t + 60^\circ) - 5\operatorname{sen}(400t - 20^\circ)$.
En cada una, todos los términos tienen la misma pulsación.

*Ecuaciones.*
Cada término pasa a su fasor (con $\operatorname{sen} x = \cos(x - 90^\circ)$), los fasores se suman en forma rectangular y la suma vuelve al tiempo con la misma pulsación.

*Solución.*
a) $3\angle 10^\circ - 5\angle -30^\circ = (2.95442 + j0.520945) - (4.33013 - j2.5) = -1.37570 + j3.02094 = 3.31944\angle 114.484^\circ$:

$$
f(t) = 3.319\cos(20t + 114.5^\circ)
$$

b) $40\operatorname{sen} 50t \leftrightarrow -j40$ y $30\angle -45^\circ = 21.2132 - j21.2132$; la suma es $21.2132 - j61.2132 = 64.7847\angle -70.8864^\circ$:

$$
f(t) = 64.78\cos(50t - 70.89^\circ)
$$

c) $20\operatorname{sen} 400t \leftrightarrow -j20$, $10\angle 60^\circ = 5 + j8.66025$ y $-5\operatorname{sen}(400t - 20^\circ) \leftrightarrow -5\angle -110^\circ = 5\angle 70^\circ = 1.71010 + j4.69846$.
La suma es $6.71010 - j6.64128 = 9.44098\angle -44.7047^\circ$:

$$
f(t) = 9.441\cos(400t - 44.7^\circ)
$$

*Verificación.*
Se evalúan la suma original y el resultado en un instante en que ningún término es trivial:
a) en $t = 0.01\,\text{s}$ ($20t = 0.2\,\text{rad}$), $3\cos(0.2 + 10^\circ) - 5\cos(0.2 - 30^\circ) = -1.94845$ y $3.31944\cos(0.2 + 114.484^\circ) = -1.94845$;
b) en $t = 0.01\,\text{s}$ ($50t = 0.5\,\text{rad}$), las dos dan $47.9635$;
c) en $t = 1\,\text{ms}$ ($400t = 0.4\,\text{rad}$), las dos dan $8.76665$.
