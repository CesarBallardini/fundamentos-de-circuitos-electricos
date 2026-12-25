*Planteo.*
En la figura 13.92, la fuente $v_s = 12\cos 10t\,\text{V}$ ($+$ arriba) envía $i_1$ por la bobina de 0.5 H (punto a la izquierda) hasta el nodo $m$, del que baja el capacitor de 25 mF.
De $m$, $i_2$ recorre la bobina de 1 H (punto a la izquierda) y baja por el resistor de 5 Ω; la mutua es $M = 0.2\,\text{H}$.
Se piden $i_1$, $i_2$ y la energía de las bobinas en $t = 15\,\text{ms}$.

*Ecuaciones.*
A $\omega = 10\,\text{rad/s}$: $j\omega L_1 = j5\,\Omega$, $j\omega L_2 = j10\,\Omega$, $j\omega M = j2\,\Omega$ y $1/(j\omega C) = -j4\,\Omega$; la fuente es $12\angle 0^\circ\,\text{V}$ (pico).
$i_1$ e $i_2$ son también las corrientes de malla y las dos entran por los puntos: la mutua suma.
El capacitor lleva $\mathbf{I}_1 - \mathbf{I}_2$:

$$
j5\,\mathbf{I}_1 + j2\,\mathbf{I}_2 - j4(\mathbf{I}_1 - \mathbf{I}_2) = 12,
\qquad
-j4(\mathbf{I}_2 - \mathbf{I}_1) + j10\,\mathbf{I}_2 + j2\,\mathbf{I}_1 + 5\,\mathbf{I}_2 = 0
$$

es decir, $j1\,\mathbf{I}_1 + j6\,\mathbf{I}_2 = 12$ y $j6\,\mathbf{I}_1 + (5 + j6)\,\mathbf{I}_2 = 0$.

*Solución.*

$$
\mathbf{I}_1 = 2.33514 + j2.01081 = 3.08159\angle 40.7321^\circ\,\text{A},
\qquad
\mathbf{I}_2 = -0.389189 - j2.33514 = 2.36735\angle -99.4623^\circ\,\text{A}
$$

$$
i_1 = 3.082\cos(10t + 40.73^\circ)\,\text{A},
\qquad
i_2 = 2.367\cos(10t - 99.46^\circ)\,\text{A}
$$

En $t = 15\,\text{ms}$, $10t = 0.15\,\text{rad} = 8.59437^\circ$: $i_1 = 2.00842\,\text{A}$ e $i_2 = -0.0358608\,\text{A}$, y

$$
w = \tfrac{1}{2}(0.5)\,i_1^2 + \tfrac{1}{2}(1)\,i_2^2 + 0.2\,i_1 i_2 = 1.00844 + 0.000643 - 0.0144047 = 0.994678\,\text{J}
$$

*Verificación.*
Balance de potencia (pico): la fuente entrega $\tfrac{1}{2} \cdot 12\,\mathbf{I}_1^* = 14.0108 - j12.0649\,\text{VA}$, y el resistor disipa $\tfrac{1}{2} \cdot 5 \cdot 2.36735^2 = 14.0108\,\text{W}$.
La energía por el equivalente T con nodo común $m$ (el punto de la bobina de 1 H queda en $m$, así que la T lleva $-M$): $\tfrac{1}{2}(0.7)\,i_1^2 + \tfrac{1}{2}(1.2)\,i_2^2 - \tfrac{1}{2}(0.2)(i_1 - i_2)^2 = 0.994678\,\text{J}$.
La netlist de la caja simula el circuito y da los mismos fasores.
Las respuestas impresas en el apéndice G, $5.068\cos(10t + 52.54^\circ)$ A, $2.719\cos(10t - 100.89^\circ)$ A y 15.02 J, no resultan del circuito, y esas corrientes tampoco dan 15.02 J, sino unos 1.45 J.
