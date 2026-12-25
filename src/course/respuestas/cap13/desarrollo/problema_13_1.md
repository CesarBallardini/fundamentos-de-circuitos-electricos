*Planteo.*
En la figura 13.72, las bobinas de 6 H, 8 H y 10 H están en serie entre los dos bornes; las mutuas son 4 H entre la de 6 H y la de 8 H, 5 H entre la de 8 H y la de 10 H, y 2 H entre la de 6 H y la de 10 H.
Los puntos están en el extremo izquierdo de la bobina de 6 H, en el derecho de la de 8 H y en el izquierdo de la de 10 H.
Se pide la inductancia total vista desde los bornes.

*Ecuaciones.*
Con la corriente $i$ de izquierda a derecha, entra por el punto en las bobinas de 6 H y de 10 H y sale por el punto en la de 8 H.
Una mutua suma ($+M$) cuando la corriente entra (o sale) por el punto en las dos bobinas del par, y resta ($-M$) en otro caso: el par 6–8 y el par 8–10 restan, el par 6–10 suma.
En serie, cada mutua aparece dos veces (la tensión que cada bobina induce en la otra):

$$
L = L_6 + L_8 + L_{10} + 2(-M_{6,8} - M_{8,10} + M_{6,10})
$$

*Solución.*

$$
L = 6 + 8 + 10 + 2(-4 - 5 + 2) = 24 - 14 = 10\,\text{H}
$$

*Verificación.*
Bobina por bobina, con la tensión de cada una en el sentido de $i$:
$v_6 = (6 - 4 + 2)\,di/dt = 4\,di/dt$, $v_8 = (8 - 4 - 5)\,di/dt = -1\,di/dt$ y $v_{10} = (10 - 5 + 2)\,di/dt = 7\,di/dt$.
La LTK da $v = (4 - 1 + 7)\,di/dt = 10\,di/dt$, la misma inductancia.
Los tres coeficientes de acoplamiento, $4/\sqrt{48} = 0.57735$, $5/\sqrt{80} = 0.559017$ y $2/\sqrt{60} = 0.258199$, son menores que 1, así que los datos son físicamente posibles.
La netlist de la caja aplica 1 V a $\omega = 1\,\text{rad/s}$, con un elemento K por par, y da $\operatorname{Im}\mathbf{Z} = 10\,\Omega$, es decir, 10 H.
