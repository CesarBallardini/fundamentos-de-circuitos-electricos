*Planteo.*
En la figura 10.94, el resistor de 5 Ω y la fuente de $8\sin(200t + 30^\circ)\,\text{A}$ (flecha hacia arriba) están en paralelo entre el nodo superior izquierdo $a$ y la referencia.
De $a$ sale el resistor de 3 Ω, por el que circula $i$ hacia la derecha, y bajan en serie el inductor de 5 mH y el capacitor de 1 mF.
Se pide $i$ con una transformación de fuente.

*Ecuaciones.*
Con referencia coseno, $8\sin(200t + 30^\circ) = 8\cos(200t - 60^\circ)$, de fasor $\mathbf{I}_s = 8\angle -60^\circ = 4 - j6.9282\,\text{A}$.
A $\omega = 200\,\text{rad/s}$ las impedancias son $j\omega L = j200 \cdot 0.005 = j1\,\Omega$ y $1/(j\omega C) = 1/(j200 \cdot 0.001) = -j5\,\Omega$.
La fuente de corriente con el resistor de 5 Ω en paralelo equivale a una fuente de tensión $5\,\mathbf{I}_s$ ($+$ arriba) con 5 Ω en serie:

$$
\mathbf{V}_s = 5 \cdot 8\angle -60^\circ = 40\angle -60^\circ = 20 - j34.641\,\text{V}
$$

Queda un solo lazo con la impedancia total $5 + 3 + j1 - j5 = 8 - j4\,\Omega$.

*Solución.*

$$
\mathbf{I} = \frac{40\angle -60^\circ}{8 - j4} = \frac{40\angle -60^\circ}{8.94427\angle -26.5651^\circ} = 3.73205 - j2.4641 = 4.47214\angle -33.4349^\circ\,\text{A}
$$

$$
i(t) = 4.472\cos(200t - 33.43^\circ)\,\text{A}
$$

*Verificación.*
Balance de potencia en el circuito original.
Por el resistor de 5 Ω baja $\mathbf{I}_s - \mathbf{I} = 0.267949 - j4.4641\,\text{A}$, así que $\mathbf{V}_a = 5(\mathbf{I}_s - \mathbf{I}) = 1.33975 - j22.3205\,\text{V}$, y la fuente entrega $\tfrac{1}{2}\mathbf{V}_a\mathbf{I}_s^* = 80 - j40\,\text{VA}$.
Los resistores disipan $\tfrac{1}{2} \cdot 5 \cdot 4.47214^2 + \tfrac{1}{2} \cdot 3 \cdot 4.47214^2 = 80\,\text{W}$ (las dos corrientes tienen el mismo módulo), y la rama $j1 - j5\,\Omega$ absorbe $\tfrac{1}{2} \cdot 4.47214^2 \cdot (-4) = -40\,\text{var}$.
La netlist de la caja simula el circuito y da el mismo fasor.
