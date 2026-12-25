*Planteo.*
Una carga tiene la tensión $v(t) = 20 + 60\cos 100t\,\text{V}$ y la corriente $i(t) = 1 - 0.5\operatorname{sen} 100t\,\text{A}$, con amplitudes de pico.
Se piden los valores eficaces de las dos y la potencia promedio de la carga.

*Ecuaciones.*
Cada señal es una componente continua más una senoide; sus valores eficaces se suman en cuadratura:

$$
X_{rms}^2 = X_0^2 + \frac{X_m^2}{2}
$$

En el producto $v\,i$, sólo aportan al promedio el producto de las componentes continuas y el de las senoides de la misma pulsación:

$$
P = V_0 I_0 + \tfrac{1}{2}V_m I_m\cos(\theta_v - \theta_i)
$$

con $-0.5\operatorname{sen} 100t = 0.5\cos(100t + 90^\circ)$, o sea $\theta_v = 0^\circ$ y $\theta_i = 90^\circ$.

*Solución.*
a)

$$
V_{rms} = \sqrt{20^2 + \frac{60^2}{2}} = \sqrt{2200} = 46.9042\,\text{V},
\qquad
I_{rms} = \sqrt{1^2 + \frac{0.5^2}{2}} = \sqrt{1.125} = 1.06066\,\text{A}
$$

b)

$$
P = 20 \cdot 1 + \tfrac{1}{2} \cdot 60 \cdot 0.5\cos(-90^\circ) = 20 + 0 = 20\,\text{W}
$$

Las componentes alternas están en cuadratura y no entregan potencia promedio.

*Verificación.*
La integración numérica sobre un período, $2\pi/100\,\text{s}$, da $\sqrt{\overline{v^2}} = 46.9042\,\text{V}$, $\sqrt{\overline{i^2}} = 1.06066\,\text{A}$ y $\overline{v\,i} = 20\,\text{W}$.
La potencia promedio es menor que $V_{rms}I_{rms} = 49.7494\,\text{VA}$, como corresponde a una carga que no es un resistor.
