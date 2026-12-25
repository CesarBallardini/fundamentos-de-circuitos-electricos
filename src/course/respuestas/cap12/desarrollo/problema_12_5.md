*Planteo.*
En los bornes de una carga en estrella se conocen las tres tensiones línea-neutro, de 150 V de pico: $v_{AN}$ con fase $32^\circ$, $v_{BN}$ con $-88^\circ$ y $v_{CN}$ con $152^\circ$.
Se piden las tensiones de línea $v_{AB}$, $v_{BC}$ y $v_{CA}$ como funciones del tiempo.
Se trabaja con fasores de pico, porque las respuestas son funciones del tiempo con su amplitud.

*Ecuaciones.*
Cada tensión de línea es la diferencia de dos tensiones de fase:

$$
\mathbf{V}_{AB} = \mathbf{V}_{AN} - \mathbf{V}_{BN}, \qquad \mathbf{V}_{BC} = \mathbf{V}_{BN} - \mathbf{V}_{CN}, \qquad \mathbf{V}_{CA} = \mathbf{V}_{CN} - \mathbf{V}_{AN}
$$

Como $-88^\circ = 32^\circ - 120^\circ$ y $152^\circ = 32^\circ + 120^\circ$, la terna es balanceada y de secuencia abc, y entonces $\mathbf{V}_{AB} = \sqrt{3}\,\mathbf{V}_{AN}\angle 30^\circ$.

*Solución.*
$\sqrt{3} \cdot 150 = 259.808\,\text{V}$, así que $\mathbf{V}_{AB} = 259.808\angle 62^\circ\,\text{V}$ y las otras dos se giran $-120^\circ$ y $+120^\circ$:

$$
v_{AB} = 259.8\cos(\omega t + 62^\circ)\,\text{V}, \quad v_{BC} = 259.8\cos(\omega t - 58^\circ)\,\text{V}, \quad v_{CA} = 259.8\cos(\omega t - 178^\circ)\,\text{V}
$$

*Verificación.*
Resta directa en forma rectangular: $\mathbf{V}_{AN} = 127.207 + j79.4879\,\text{V}$ y $\mathbf{V}_{BN} = 5.23492 - j149.909\,\text{V}$, así que $\mathbf{V}_{AB} = 121.972 + j229.397 = 259.808\angle 62^\circ\,\text{V}$; con $\mathbf{V}_{CN} = -132.442 + j70.4207\,\text{V}$, $\mathbf{V}_{CA} = -259.649 - j9.06716 = 259.808\angle -178^\circ\,\text{V}$.
Las tres tensiones de línea suman cero, como toda terna de tensiones de línea.
