*Planteo.*
En la figura 13.73, las bobinas de 10 H, 12 H y 8 H están en serie entre los dos bornes; las mutuas son 6 H entre la de 10 H y la de 12 H, 6 H entre la de 12 H y la de 8 H, y 4 H entre la de 10 H y la de 8 H.
Los puntos están en el extremo izquierdo de las bobinas de 10 H y de 12 H y en el derecho de la de 8 H.
Se pide la inductancia de la conexión.

*Ecuaciones.*
Con la corriente $i$ de izquierda a derecha, entra por el punto en las bobinas de 10 H y de 12 H y sale por el punto en la de 8 H.
El par 10–12 suma ($+M$); los pares 12–8 y 10–8 restan ($-M$).
En serie:

$$
L = L_{10} + L_{12} + L_8 + 2(M_{10,12} - M_{12,8} - M_{10,8})
$$

*Solución.*

$$
L = 10 + 12 + 8 + 2(6 - 6 - 4) = 30 - 8 = 22\,\text{H}
$$

*Verificación.*
Bobina por bobina, con la tensión de cada una en el sentido de $i$:
$v_{10} = (10 + 6 - 4)\,di/dt = 12\,di/dt$, $v_{12} = (12 + 6 - 6)\,di/dt = 12\,di/dt$ y $v_8 = (8 - 6 - 4)\,di/dt = -2\,di/dt$.
La LTK da $v = (12 + 12 - 2)\,di/dt = 22\,di/dt$, la misma inductancia; la bobina de 8 H tiene una tensión opuesta a la de su propia inductancia, porque las dos mutuas que restan suman más que ella.
Los coeficientes de acoplamiento, $6/\sqrt{120} = 0.547723$, $6/\sqrt{96} = 0.612372$ y $4/\sqrt{80} = 0.447214$, son menores que 1.
La netlist de la caja aplica 1 V a $\omega = 1\,\text{rad/s}$ y da $\operatorname{Im}\mathbf{Z} = 22\,\Omega$, es decir, 22 H.
