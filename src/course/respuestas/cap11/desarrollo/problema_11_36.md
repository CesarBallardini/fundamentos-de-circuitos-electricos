*Planteo.*
Se piden los valores eficaces de cuatro funciones: a) $i = 10\,\text{A}$; b) $v = 4 + 3\cos 5t\,\text{V}$; c) $i = 8 - 6\operatorname{sen} 2t\,\text{A}$; d) $v = 5\operatorname{sen} t + 4\cos t\,\text{V}$.
Las amplitudes de las senoides son de pico.

*Ecuaciones.*
Para una suma de una constante $X_0$ y una senoide de amplitud $X_m$, el producto cruzado promedia cero sobre un período, y

$$
X_{rms}^2 = X_0^2 + \frac{X_m^2}{2}
$$

En d) las dos senoides tienen la misma pulsación y no son ortogonales en general: primero se suman en una sola senoide con fasores, $5\operatorname{sen} t + 4\cos t = \operatorname{Re}\{(4 - j5)e^{jt}\}$, de amplitud $|4 - j5| = \sqrt{41}$.

*Solución.*
a) Una constante es su propio valor eficaz: $I_{rms} = 10\,\text{A}$.

b) $V_{rms} = \sqrt{4^2 + 3^2/2} = \sqrt{20.5} = 4.52769\,\text{V}$.

c) El signo y el seno no cambian el cuadrado medio: $I_{rms} = \sqrt{8^2 + 6^2/2} = \sqrt{82} = 9.05539\,\text{A}$.

d) $V_{rms} = \sqrt{41}/\sqrt{2} = \sqrt{20.5} = 4.52769\,\text{V}$.

*Verificación.*
En d), seno y coseno de la misma pulsación sí son ortogonales entre sí (su producto, $\tfrac{1}{2}\operatorname{sen} 2t$, promedia cero), así que también vale sumar en cuadratura: $\sqrt{5^2/2 + 4^2/2} = \sqrt{20.5}\,\text{V}$, el mismo valor.
En c), el promedio directo de $(8 - 6\operatorname{sen} 2t)^2 = 64 - 96\operatorname{sen} 2t + 36\operatorname{sen}^2 2t$ sobre un período es $64 + 0 + 18 = 82\,\text{A}^2$.
