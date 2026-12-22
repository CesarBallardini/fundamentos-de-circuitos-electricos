*Planteo.*
La figura 6.55 es una escalera entre $a$ y $b$: el capacitor de 5 µF en serie, el de 2 µF hacia la línea inferior, el de 6 µF en serie, el de 3 µF hacia la línea inferior y, al final, el de 4 µF en serie con el de 12 µF.
Se pide la capacitancia equivalente en $a$-$b$.

*Ecuaciones.*
Se reduce desde el extremo derecho, alternando serie ($C_1C_2/(C_1 + C_2)$) y paralelo (suma).

*Solución.*

$$
\frac{4 \cdot 12}{16} = 3, \quad 3 + 3 = 6, \quad \frac{6 \cdot 6}{12} = 3, \quad 3 + 2 = 5, \quad \frac{5 \cdot 5}{10} = 2.5
$$

$$
C_{eq} = 2.5\,\mu\text{F}
$$

*Verificación.*
Con 10 V en $a$-$b$, la carga de entrada es 25 µC: el de 5 µF toma 5 V y el nodo siguiente queda a 5 V.
El de 2 µF lleva 10 µC y el resto, 15 µC, pasa por el de 6 µF (2.5 V), con lo que el nodo del de 3 µF queda a 2.5 V; el de 3 µF lleva 7.5 µC y los 7.5 µC restantes cargan el de 4 µF (1.875 V) y el de 12 µF (0.625 V), que suman 2.5 V.
