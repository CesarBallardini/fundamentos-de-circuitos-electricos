*Planteo.*
En la figura 8.122, la fuente de 12 V está en el contacto $A$ de la llave; el polo común es el borne superior del capacitor $C$, y el contacto $B$ lleva a la línea superior del inductor $L$ y del resistor $R$, que modela el disparador de la bolsa de aire.
En $t = 0$ la llave pasa de $A$ a $B$; con $R = 3\,\Omega$, $C = 1/30$ F y $L = 60$ mH, se pide el tiempo que tarda la tensión del disparador en llegar a su primer pico.

*Ecuaciones.*
Para $t < 0$ el capacitor se carga a 12 V, y el inductor, sólo con $R$, no lleva corriente: $v(0^-) = 12\,\text{V}$ e $i_L(0^-) = 0$.
Para $t > 0$ el capacitor queda en paralelo con $L$ y $R$, un *RLC* en paralelo sin fuente:

$$
\frac{1}{30}\,\frac{dv}{dt} = -\frac{v}{3} - i_L,
\qquad
\alpha = \frac{1}{2 \cdot 3 \cdot \tfrac{1}{30}} = 5\,\text{s}^{-1},
\qquad
\omega_0 = \frac{1}{\sqrt{0.06/30}} = 22.360680\,\text{rad/s}
$$

*Solución.*
Valores iniciales: $v(0^+) = 12\,\text{V}$ y $dv/dt(0^+) = 30(-12/3 - 0) = -120\,\text{V/s}$; valor final $v(\infty) = 0$.
Con $\alpha < \omega_0$ la respuesta es subamortiguada, con $\omega_d = \sqrt{500 - 25} = 21.794495\,\text{rad/s}$, $A = 12$ y $B = (-120 + 5 \cdot 12)/21.794495 = -2.752989$:

$$
v(t) = e^{-5t}\left(12\cos 21.79t - 2.753\sin 21.79t\right)\,\text{V}, \quad t > 0
$$

La tensión parte de su máximo, 12 V; el primer pico después de la maniobra es el primer cero de $dv/dt$ para $t > 0$:

$$
\frac{dv}{dt} = e^{-5t}\left[(-5A + \omega_dB)\cos\omega_d t + (-5B - \omega_dA)\sin\omega_d t\right] = e^{-5t}\left(-120\cos\omega_d t - 247.768993\sin\omega_d t\right)
$$

Se anula con $\tan\omega_d t = -120/247.768993 = -0.484322$, cuya primera solución positiva es $\omega_d t = \pi - 0.451027 = 2.690566\,\text{rad}$:

$$
t = \frac{2.690566}{21.794495} = 0.123452\,\text{s},
\qquad
v(0.123452\,\text{s}) = -6.473057\,\text{V}
$$

El primer pico es negativo, de 6.473057 V de magnitud, y llega antes de medio período, $\pi/\omega_d = 0.144146\,\text{s}$.

*Verificación.*
En $t = 0.123452\,\text{s}$ la derivada numérica de $v$ es nula y la segunda derivada vale $3236.5\,\text{V/s}^2 > 0$: es un mínimo, el pico negativo.
La simulación de la netlist de la caja da $v(0^+) = 12\,\text{V}$, $\omega_d = 21.7945\,\text{rad/s}$, el pico en $t = 0.123452\,\text{s}$ y $v = -6.47306\,\text{V}$ en él.
