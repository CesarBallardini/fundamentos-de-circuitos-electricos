*Planteo.*
En la figura 9.58, la fuente de corriente $i_s$ (flecha hacia arriba) alimenta el resistor de 1 Ω y, en paralelo con él, la rama del capacitor de 0.1 F, el inductor de 0.5 H y el resistor de 2 Ω en serie; $v_o$ es la tensión de ese resistor, con el $+$ arriba.
Se sabe que $v_o = 10\cos 2t\,\text{V}$ y se pide $i_s(t)$.

*Ecuaciones.*
Con $\omega = 2\,\text{rad/s}$, $1/(j\omega C) = 1/(j0.2) = -j5\,\Omega$ y $j\omega L = j1\,\Omega$.
Se recorre el circuito desde la salida hacia la fuente: la rama serie lleva $\mathbf{I}_o = \mathbf{V}_o/2$, la tensión del paralelo es $\mathbf{V}_a = \mathbf{I}_o(2 + j1 - j5)$ y la LCK en el nodo de arriba da la fuente:

$$
\mathbf{I}_s = \frac{\mathbf{V}_a}{1} + \mathbf{I}_o
$$

*Solución.*

$$
\mathbf{I}_o = \frac{10\angle 0^\circ}{2} = 5\,\text{A},
\qquad
\mathbf{V}_a = 5\,(2 - j4) = 10 - j20\,\text{V}
$$

$$
\mathbf{I}_s = 10 - j20 + 5 = 15 - j20 = 25\angle -53.1301^\circ\,\text{A},
\qquad
i_s(t) = 25\cos(2t - 53.13^\circ)\,\text{A}
$$

*Verificación.*
En sentido directo, un divisor de corriente con $\mathbf{I}_s$ conocida devuelve el dato: $\mathbf{I}_o = \mathbf{I}_s\,\dfrac{1}{1 + 2 - j4} = \dfrac{15 - j20}{3 - j4} = 5\,\text{A}$, y $\mathbf{V}_o = 2 \cdot 5 = 10\,\text{V}$.
Balance de potencia media: la fuente entrega $\tfrac{1}{2}\operatorname{Re}(\mathbf{V}_a\,\mathbf{I}_s^*) = \tfrac{1}{2}\operatorname{Re}[(10 - j20)(15 + j20)] = \tfrac{1}{2}(150 + 400) = 275\,\text{W}$, y los resistores absorben $\tfrac{1}{2} \cdot 22.3607^2/1 + \tfrac{1}{2} \cdot 2 \cdot 5^2 = 250 + 25 = 275\,\text{W}$.
La netlist de la caja usa la linealidad: con $i_s$ de 1 A mide $v_o$ por ampere y divide el dato por esa medida; da el mismo fasor $\mathbf{I}_s$.
