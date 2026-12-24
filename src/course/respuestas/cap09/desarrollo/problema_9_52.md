*Planteo.*
En la figura 9.59, la fuente de corriente $\mathbf{I}_s$ (flecha hacia arriba) inyecta su corriente en un nodo $a$ del que bajan el resistor de 10 Ω y sale la reactancia de $-j5\,\Omega$ hacia otro nodo, $b$; de $b$ bajan el resistor de 5 Ω y la reactancia de $j5\,\Omega$, cuya tensión es $\mathbf{V}_o$, con el $+$ arriba.
Se sabe que $\mathbf{V}_o = 8\angle 30^\circ\,\text{V}$ y se pide $\mathbf{I}_s$.

*Ecuaciones.*
Se recorre el circuito desde la salida hacia la fuente.
La corriente $\mathbf{I}_b$ que llega a $b$ por la reactancia de $-j5\,\Omega$ es la que bajan juntos el resistor de 5 Ω y la reactancia de $j5\,\Omega$; con ella, la LTK da $\mathbf{V}_a$ y la LCK en $a$ da la fuente:

$$
\mathbf{I}_b = \mathbf{V}_o\left(\frac{1}{5} + \frac{1}{j5}\right),
\qquad
\mathbf{V}_a = \mathbf{V}_o + (-j5)\,\mathbf{I}_b,
\qquad
\mathbf{I}_s = \frac{\mathbf{V}_a}{10} + \mathbf{I}_b
$$

*Solución.*

$$
\mathbf{I}_b = (8\angle 30^\circ)(0.2 - j0.2) = (8\angle 30^\circ)(0.282843\angle -45^\circ) = 2.26274\angle -15^\circ = 2.18564 - j0.585641\,\text{A}
$$

$$
\mathbf{V}_a = 6.9282 + j4 + (-j5)(2.18564 - j0.585641) = 4 - j6.9282 = 8\angle -60^\circ\,\text{V}
$$

$$
\mathbf{I}_s = 0.4 - j0.69282 + 2.18564 - j0.585641 = 2.58564 - j1.27846 = 2.88444\angle -26.3099^\circ\,\text{A}
$$

*Verificación.*
En sentido directo: la impedancia que ve la fuente es $10 \parallel (-j5 + 5 \parallel j5) = 10 \parallel (2.5 - j2.5) = 2.30769 - j1.53846\,\Omega$, y con ella $\mathbf{V}_a = \mathbf{I}_s(2.30769 - j1.53846) = 8\angle -60^\circ\,\text{V}$; el divisor de tensión $\mathbf{V}_a\,\dfrac{2.5 + j2.5}{2.5 - j2.5} = (8\angle -60^\circ)(1\angle 90^\circ) = 8\angle 30^\circ\,\text{V}$ devuelve el dato.
Balance de potencia media: la fuente entrega $\tfrac{1}{2}\operatorname{Re}(\mathbf{V}_a\,\mathbf{I}_s^*) = 9.6\,\text{W}$ y los resistores absorben $\tfrac{1}{2} \cdot 8^2/10 + \tfrac{1}{2} \cdot 8^2/5 = 3.2 + 6.4 = 9.6\,\text{W}$.
La netlist de la caja usa la linealidad: con $\mathbf{I}_s$ de 1 A mide $\mathbf{V}_o$ por ampere y divide el dato por esa medida; da el mismo fasor $\mathbf{I}_s$.
