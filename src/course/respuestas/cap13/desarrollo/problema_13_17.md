*Planteo.*
En la figura 13.86, el borne superior llega por el resistor de 10 Ω a la bobina de 12 mH (punto arriba), que baja al borne inferior.
Está acoplada, con $k = 0.6$, con la bobina de 30 mH (punto abajo), que se cierra con el resistor de 60 Ω y la carga $\mathbf{Z}_L$, un inductor de 15 mH de impedancia $j40\,\Omega$.
Se pide $\mathbf{Z}_\text{ent}$.

*Ecuaciones.*
La impedancia de la carga fija la frecuencia: $\omega = 40/0.015 = 2666.67\,\text{rad/s}$.
A esa frecuencia, con $M = 0.6\sqrt{12 \cdot 30} = 11.3842\,\text{mH}$: $\omega L_1 = 32\,\Omega$, $\omega L_2 = 80\,\Omega$ y $\omega M = 30.3579\,\Omega$, así que $\omega^2M^2 = 0.36 \cdot 32 \cdot 80 = 921.6\,\Omega^2$.
El secundario sólo se une al primario por la mutua y refleja $\omega^2M^2/\mathbf{Z}_{22}$, que no depende de los puntos:

$$
\mathbf{Z}_{22} = 60 + j80 + j40 = 60 + j120\,\Omega,
\qquad
\mathbf{Z}_\text{ent} = 10 + j32 + \frac{921.6}{\mathbf{Z}_{22}}
$$

*Solución.*

$$
\frac{921.6}{60 + j120} = \frac{921.6(60 - j120)}{18000} = 3.072 - j6.144\,\Omega
$$

$$
\mathbf{Z}_\text{ent} = 13.072 + j25.856 = 28.9726\angle 63.1802^\circ\,\Omega
$$

*Verificación.*
Con el equivalente T (bornes inferiores unidos; los puntos en extremos opuestos dan $M$ negativa): ramas de $j(32 + 30.3579) = j62.3579\,\Omega$ y $j(80 + 30.3579) = j110.358\,\Omega$, y $-j30.3579\,\Omega$ en la común.
La entrada es $10 + j62.3579 + (-j30.3579) \parallel (60 + j110.358 + j40) = 13.072 + j25.856\,\Omega$, la misma impedancia.
La netlist de la caja simula el circuito a $\omega = 2666.67\,\text{rad/s}$ con una fuente de prueba y da el mismo valor.
