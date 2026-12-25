*Planteo.*
Dos bobinas acopladas, $L_1$ y $L_2$ con $L_1 = 3L_2$, se conectan en serie de dos maneras (esquema propio): a) con polaridad aditiva, la corriente entra por el punto de las dos, y la inductancia total es 250 mH; b) con polaridad opuesta, entra por el punto de una y sale por el de la otra, y la total es 150 mH.
Se piden $L_1$, $L_2$, $M$ y el coeficiente de acoplamiento $k$.

*Ecuaciones.*
En la conexión aditiva las dos mutuas suman y en la opuesta restan:

$$
L_1 + L_2 + 2M = 250\,\text{mH},
\qquad
L_1 + L_2 - 2M = 150\,\text{mH},
\qquad
k = \frac{M}{\sqrt{L_1 L_2}}
$$

*Solución.*
La diferencia de las dos ecuaciones da $4M = 100\,\text{mH}$, y la suma, $2(L_1 + L_2) = 400\,\text{mH}$:

$$
M = 25\,\text{mH},
\qquad
L_1 + L_2 = 200\,\text{mH}
$$

Con $L_1 = 3L_2$, $4L_2 = 200\,\text{mH}$:

$$
L_2 = 50\,\text{mH},
\qquad
L_1 = 150\,\text{mH},
\qquad
k = \frac{25}{\sqrt{150 \cdot 50}} = \frac{25}{86.6025} = 0.288675
$$

*Verificación.*
Con los valores hallados, la conexión aditiva da $150 + 50 + 2 \cdot 25 = 250\,\text{mH}$ y la opuesta, $150 + 50 - 50 = 150\,\text{mH}$, los dos datos.
Además $k < 1$ y $L_1 L_2 - M^2 = 7500 - 625 = 6875\,\text{mH}^2 > 0$: la energía almacenada es positiva para cualquier par de corrientes.
