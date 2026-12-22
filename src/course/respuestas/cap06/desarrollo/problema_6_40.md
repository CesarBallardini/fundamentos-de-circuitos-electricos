*Planteo.*
La corriente de un inductor de 5 mH es el trapecio de la figura 6.66: sube de 0 a 10 A entre 0 y 2 ms, se mantiene hasta 4 ms y baja a 0 en 6 ms.
Se pide la tensión en $t = 1$, 3 y 5 ms, con la convención pasiva.

*Ecuaciones.*
En cada tramo recto, $v = L\,\Delta i/\Delta t$.

*Solución.*
Los instantes pedidos caen uno en cada tramo:

$$
t = 1\,\text{ms}: \quad \frac{10}{2 \times 10^{-3}} = 5000\,\text{A/s}, \quad v = 5 \times 10^{-3} \cdot 5000 = 25\,\text{V}
$$

$$
t = 3\,\text{ms}: \quad \frac{di}{dt} = 0, \quad v = 0
$$

$$
t = 5\,\text{ms}: \quad \frac{-10}{2 \times 10^{-3}} = -5000\,\text{A/s}, \quad v = -25\,\text{V}
$$

*Verificación.*
El área de tensión del primer tramo, $25\,\text{V} \cdot 2\,\text{ms} = 0.05\,\text{V}\cdot\text{s}$, es $L\,\Delta i = 5 \times 10^{-3} \cdot 10$; la del último tramo, $-0.05\,\text{V}\cdot\text{s}$, devuelve la corriente a 0.
La netlist de la caja mide las tres tensiones.
