*Planteo.*
En la figura 8.93, la fuente $12u(t)$ V alimenta, en serie, el paralelo del inductor de 8 mH (corriente $i$, hacia la derecha) con el capacitor de 5 µF, y el resistor de 2 kΩ que vuelve a la fuente.
Se pide $i(t)$ para $t > 0$; antes de $t = 0$ la fuente vale cero y todo está descargado.

*Ecuaciones.*
Sea $v$ la tensión del paralelo *LC*, $v = L\,di/dt$.
La corriente del resistor, $(12 - v)/2000$, se reparte entre el inductor y el capacitor:

$$
\frac{12 - L\,\dfrac{di}{dt}}{R} = i + LC\,\frac{d^2i}{dt^2}
\quad\Rightarrow\quad
\frac{d^2i}{dt^2} + \frac{1}{RC}\,\frac{di}{dt} + \frac{i}{LC} = \frac{12}{RLC}
$$

La fuente con el de 2 kΩ actúa como una fuente de Norton de $12/2000\,\text{A}$ para un *RLC* en paralelo:

$$
\alpha = \frac{1}{2RC} = \frac{1}{2 \cdot 2000 \cdot 5 \times 10^{-6}} = 50\,\text{s}^{-1},
\qquad
\omega_0 = \frac{1}{\sqrt{8 \times 10^{-3} \cdot 5 \times 10^{-6}}} = 5000\,\text{rad/s}
$$

*Solución.*
Valores iniciales: $i(0^+) = 0$ y $di/dt(0^+) = v(0^+)/L = 0$, porque el capacitor descargado no cambia de tensión de golpe.
Valor final: en cd el inductor es un corto, $i(\infty) = 12/2000 = 6\,\text{mA}$.
Con $\alpha < \omega_0$ la respuesta es subamortiguada, con $\omega_d = \sqrt{25 \times 10^6 - 2500} = 4999.75\,\text{rad/s}$:

$$
A = 0 - 6 = -6\,\text{mA},
\qquad
B = \frac{0 + 50 \cdot (-6)}{4999.75} = -0.060003\,\text{mA}
$$

$$
i(t) = 6 - e^{-50t}\left(6\cos 5000t + 0.06\sin 5000t\right)\,\text{mA}, \quad t > 0
$$

*Verificación.*
En $t = 1\,\text{ms}$ la expresión da $i = 4.437138\,\text{mA}$, $di/dt = -27.368101\,\text{A/s}$ y $d^2i/dt^2 = 41\,808.33\,\text{A/s}^2$, y $LC\,d^2i/dt^2 + (L/R)\,di/dt + i = 1.672 \times 10^{-3} - 0.109 \times 10^{-3} + 4.437 \times 10^{-3} = 6.000\,\text{mA} = 12/R$.
La simulación de la netlist de la caja da $i(\infty) = 6\,\text{mA}$.
