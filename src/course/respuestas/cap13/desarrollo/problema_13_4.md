*Planteo.*
En la figura 13.74 a), la corriente $i$ entra por el borne superior, recorre $L_1$ entrando por su punto y baja por $L_2$ entrando también por su punto: es una serie aditiva.
En la figura 13.74 b), $L_1$ y $L_2$ están en paralelo, con los dos puntos en el borne superior; las corrientes $i_1$ e $i_2$ bajan por ellas y entran por los puntos, e $i = i_1 + i_2$.
Se pide demostrar las dos fórmulas de $L_\text{eq}$.

*Ecuaciones.*
a) Cada bobina tiene su tensión propia y la mutua, que suma porque la corriente entra por los dos puntos; la LTK da

$$
v = \left(L_1\frac{di}{dt} + M\frac{di}{dt}\right) + \left(L_2\frac{di}{dt} + M\frac{di}{dt}\right)
$$

b) Las dos bobinas tienen la misma tensión $v$, y cada una recibe la mutua de la otra con signo $+$:

$$
v = L_1\frac{di_1}{dt} + M\frac{di_2}{dt},
\qquad
v = M\frac{di_1}{dt} + L_2\frac{di_2}{dt}
$$

*Solución.*
a) $v = (L_1 + L_2 + 2M)\,di/dt$, así que $L_\text{eq} = L_1 + L_2 + 2M$.

b) Por la regla de Cramer, con el determinante $L_1 L_2 - M^2$:

$$
\frac{di_1}{dt} = \frac{(L_2 - M)\,v}{L_1 L_2 - M^2},
\qquad
\frac{di_2}{dt} = \frac{(L_1 - M)\,v}{L_1 L_2 - M^2}
$$

La suma es $di/dt = (L_1 + L_2 - 2M)\,v/(L_1 L_2 - M^2)$, y $v = L_\text{eq}\,di/dt$ da

$$
L_\text{eq} = \frac{L_1 L_2 - M^2}{L_1 + L_2 - 2M}
$$

*Verificación.*
b) con el equivalente T: como los bornes inferiores de las dos bobinas están unidos, el par se reemplaza por $L_1 - M$ y $L_2 - M$ desde cada borne superior hasta un nodo central y $M$ desde ese nodo hasta abajo.
Al unir los dos bornes superiores, $(L_1 - M) \parallel (L_2 - M) + M = [(L_1 - M)(L_2 - M) + M(L_1 + L_2 - 2M)]/(L_1 + L_2 - 2M)$, cuyo numerador se reduce a $L_1 L_2 - M^2$: la misma fórmula.
Casos límite: con $M = 0$, a) da $L_1 + L_2$ y b) da $L_1 L_2/(L_1 + L_2)$, la serie y el paralelo de dos bobinas sin acoplar.
Con datos supuestos $L_1 = 25\,\text{mH}$, $L_2 = 60\,\text{mH}$ y $M = 19.3649\,\text{mH}$ (los del problema 13.5), b) da $1125/46.2702 = 24.3137\,\text{mH}$, el valor que el problema 13.5 comprueba con ngspice.
