*Planteo.*
En la figura 11.38, la fuente $i_s = 6\cos 10^3 t\,\text{A}$, con la flecha hacia arriba, inyecta su corriente en el nodo superior izquierdo $a$.
De $a$ baja la rama del resistor de 50 Ω y el capacitor de 40 µF, recorrida por $i_x$ hacia abajo; de $a$ sale también, hacia la derecha, la fuente de tensión controlada $20i_x$ ($+$ del lado de $a$), que llega al nodo $b$, del que bajan en serie el inductor de 20 mH y el resistor de 10 Ω.
Se pide la potencia promedio del resistor de 50 Ω; el fasor de la fuente es de pico, $\mathbf{I}_s = 6\angle 0^\circ\,\text{A}$.

*Ecuaciones.*
A $\omega = 10^3\,\text{rad/s}$: $1/(j\omega C) = -j25\,\Omega$ y $j\omega L = j20\,\Omega$, así que las ramas valen $\mathbf{Z}_1 = 50 - j25\,\Omega$ y $\mathbf{Z}_2 = 10 + j20\,\Omega$.
Con $\mathbf{V}_a = \mathbf{Z}_1\mathbf{I}_x$, la fuente controlada fija $\mathbf{V}_b = \mathbf{V}_a - 20\mathbf{I}_x = (\mathbf{Z}_1 - 20)\,\mathbf{I}_x$, y la LCK en $a$ es

$$
6 = \mathbf{I}_x + \frac{\mathbf{V}_b}{\mathbf{Z}_2} = \mathbf{I}_x\left(1 + \frac{30 - j25}{10 + j20}\right) = \mathbf{I}_x\,(0.6 - j1.7)
$$

*Solución.*

$$
\mathbf{I}_x = \frac{6}{0.6 - j1.7} = 1.10769 + j3.13846 = 3.3282\angle 70.56^\circ\,\text{A}
$$

$$
P_{50\,\Omega} = \tfrac{1}{2}\,|\mathbf{I}_x|^2 \cdot 50 = \tfrac{1}{2} \cdot 3.3282^2 \cdot 50 = 276.923\,\text{W}
$$

*Verificación.*
Balance de potencia compleja.
Con $\mathbf{V}_a = 133.846 + j129.231\,\text{V}$, $\mathbf{V}_b = 111.692 + j66.4615\,\text{V}$ e $\mathbf{I}_2 = \mathbf{V}_b/\mathbf{Z}_2 = 4.89231 - j3.13846\,\text{A}$, la fuente de corriente entrega $\tfrac{1}{2}\mathbf{V}_a \cdot 6 = 401.538 + j387.692\,\text{VA}$ y la controlada, recorrida por $\mathbf{I}_2$ de $+$ a $-$, absorbe $\tfrac{1}{2}(20\mathbf{I}_x)\mathbf{I}_2^* = -44.3077 + j188.308\,\text{VA}$.
Lo que queda, $445.846 + j199.385\,\text{VA}$, es lo que toman las impedancias: los resistores, $276.923 + \tfrac{1}{2} \cdot 5.81245^2 \cdot 10 = 276.923 + 168.923\,\text{W}$, y las reactancias, $\tfrac{1}{2} \cdot 5.81245^2 \cdot 20 - \tfrac{1}{2} \cdot 3.3282^2 \cdot 25 = 337.846 - 138.462\,\text{VAR}$.
La netlist de la caja simula el circuito y da la misma potencia.
