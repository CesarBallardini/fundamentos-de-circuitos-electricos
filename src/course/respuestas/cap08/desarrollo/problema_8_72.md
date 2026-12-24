*Planteo.*
En la figura 8.117, la fuente de 10 V y el resistor de 4 kΩ llegan al contacto 1 de la llave; el polo común es el borne superior del capacitor de 100 µF.
El contacto 2 lleva a un nodo del que bajan el resistor de 2 kΩ (corriente $i$, hacia abajo) y la rama del resistor de 1 kΩ con el inductor de 100 mH.
La llave, mucho tiempo en 1, pasa a 2 en $t = 0$; se pide $i(t)$ para $0 < t < 0.2\,\text{s}$; el libro pide *PSpice*, aquí se usa ngspice, y la respuesta se obtiene también en forma analítica.

*Ecuaciones.*
Para $t < 0$, en cd, el capacitor se carga a 10 V, y la rama *RL* con el de 2 kΩ, sin fuente, no lleva corriente: $v(0^-) = 10\,\text{V}$ e $i_L(0^-) = 0$.
Para $t > 0$ el capacitor alimenta el de 2 kΩ y la rama *RL*, e $i = v/2000$:

$$
10^{-4}\,\frac{dv}{dt} = -\frac{v}{2000} - i_L,
\qquad
0.1\,\frac{di_L}{dt} = v - 1000i_L
$$

La ecuación característica es $s^2 + (5 + 10\,000)s + 10^5 \cdot 1.5 = s^2 + 10\,005s + 150\,000 = 0$:

$$
\alpha = 5002.5\,\text{s}^{-1},
\qquad
\omega_0 = \sqrt{150\,000} = 387.298335\,\text{rad/s}
$$

*Solución.*
Valores iniciales: $i(0^+) = 10/2000 = 5\,\text{mA}$ y, con $dv/dt(0^+) = (-5 \times 10^{-3} - 0)/10^{-4} = -50\,\text{V/s}$, $di/dt(0^+) = -50/2000 = -25\,\text{mA/s}$.
Valor final: sin fuente, $i(\infty) = 0$.
Con $\alpha > \omega_0$ la respuesta es sobreamortiguada, con raíces $s_1 = -15.015038$ y $s_2 = -9989.984962\,\text{s}^{-1}$:

$$
A + B = 5,
\qquad
s_1A + s_2B = -25
\quad\Rightarrow\quad
A = 5.005020,
\quad
B = -0.005020\ (\text{mA})
$$

$$
i(t) = 5.005e^{-15.02t} - 0.00502e^{-9990t}\,\text{mA}, \quad t > 0
$$

Al final del intervalo, $i(0.2\,\text{s}) = 0.248437\,\text{mA}$.

*Verificación.*
Balance de energía: el capacitor guarda al principio $\tfrac{1}{2} \cdot 10^{-4} \cdot 10^2 = 5\,\text{mJ}$, y la integración numérica de la potencia del de 2 kΩ y del de 1 kΩ da 5.000 mJ.
La simulación de la netlist de la caja da $i(0^+) = 5.000\,\text{mA}$, $i(\infty) = 0$ e $i(0.2\,\text{s}) = 0.248436\,\text{mA}$.
