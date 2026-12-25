*Planteo.*
Dos bobinas con $L_1 = 25\,\text{mH}$, $L_2 = 60\,\text{mH}$ y $k = 0.5$ se conectan a) en serie y b) en paralelo; se pide la mayor inductancia equivalente posible en cada caso.
La mayor es la de la conexión aditiva, la de la figura 13.74: en serie, la corriente entra por los dos puntos; en paralelo, los dos puntos están en el mismo borne.

*Ecuaciones.*
La mutua es $M = k\sqrt{L_1 L_2}$, y con las fórmulas del problema 13.4:

$$
L_\text{serie} = L_1 + L_2 \pm 2M,
\qquad
L_\text{paralelo} = \frac{L_1 L_2 - M^2}{L_1 + L_2 \mp 2M}
$$

con el signo superior en la conexión aditiva.

*Solución.*

$$
M = 0.5\sqrt{25 \cdot 60} = 0.5 \cdot 38.7298 = 19.3649\,\text{mH}
$$

a) $L_\text{serie} = 25 + 60 + 38.7298 = 123.730\,\text{mH}$; la conexión opuesta da sólo $85 - 38.7298 = 46.2702\,\text{mH}$.

b) Con $L_1 L_2 - M^2 = 1500 - 375 = 1125\,\text{mH}^2$:

$$
L_\text{paralelo} = \frac{1125}{85 - 38.7298} = \frac{1125}{46.2702} = 24.3137\,\text{mH}
$$

La conexión opuesta da $1125/123.730 = 9.09239\,\text{mH}$.

*Verificación.*
b) con el equivalente T de las dos bobinas unidas abajo: $L_1 - M = 5.63508\,\text{mH}$ y $L_2 - M = 40.6351\,\text{mH}$ en paralelo dan $4.94881\,\text{mH}$, y con $M$ en serie, $4.94881 + 19.3649 = 24.3137\,\text{mH}$.
Sin acoplamiento ($k \to 0$) las dos conexiones darían 85 mH y 17.6471 mH: el acoplamiento aditivo sube la inductancia en serie y también en paralelo.
La netlist de la caja simula las dos conexiones aditivas con 1 V a $\omega = 1\,\text{rad/s}$ y da las mismas inductancias.
