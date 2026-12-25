*Planteo.*
Se pide el valor eficaz de la suma $i = i_1 + i_2 + i_3$ de una corriente continua $i_1 = 8\,\text{A}$ y dos senoides, $i_2 = 4\operatorname{sen}(t + 10^\circ)\,\text{A}$ e $i_3 = 6\cos(2t + 30^\circ)\,\text{A}$, con amplitudes de pico.

*Ecuaciones.*
Las tres componentes tienen pulsaciones distintas (0, 1 y 2 rad/s), y el producto de dos de ellas promedia cero sobre el período común de $2\pi\,\text{s}$.
El cuadrado medio de la suma es la suma de los cuadrados medios:

$$
I_{rms}^2 = I_1^2 + \frac{I_{m2}^2}{2} + \frac{I_{m3}^2}{2}
$$

Las fases no intervienen.

*Solución.*

$$
I_{rms}^2 = 64 + \frac{16}{2} + \frac{36}{2} = 90\,\text{A}^2,
\qquad
I_{rms} = \sqrt{90} = 9.48683\,\text{A}
$$

*Verificación.*
La integración numérica de $i(t)^2$ sobre $0 < t < 2\pi$ da $90\,\text{A}^2$; los productos cruzados, como $2 \cdot 8 \cdot 4\operatorname{sen}(t + 10^\circ)$ o $2 \cdot 4 \cdot 6\operatorname{sen}(t + 10^\circ)\cos(2t + 30^\circ)$, integran cero.
Un resistor de 1 Ω recorrido por $i$ disiparía 90 W, la suma de los 64 W de la componente continua y los 8 W y 18 W de las alternas.
