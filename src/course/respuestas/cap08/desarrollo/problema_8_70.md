*Planteo.*
En la figura 8.115, la fuente de 24 V, el resistor de 6 Ω y el inductor de 2 H (corriente $i$, hacia la derecha) llegan al nodo $a$, del que bajan el resistor de 3 Ω y el capacitor de 0.4 F (tensión $v$, $+$ arriba).
Con la tensión del capacitor y la corriente del inductor nulas en $t = 0$, se pide $v(t)$ para $0 < t < 4\,\text{s}$; el libro pide *PSpice*, aquí se usa ngspice, y la respuesta se obtiene también en forma analítica.

*Ecuaciones.*
La LTK de la rama *RL* y la LCK en $a$ dan

$$
2\,\frac{di}{dt} = 24 - 6i - v,
\qquad
0.4\,\frac{dv}{dt} = i - \frac{v}{3}
$$

Despejando $i = 0.4\,dv/dt + v/3$ de la segunda y reemplazando en la primera:

$$
0.8\,\frac{d^2v}{dt^2} + 3.066667\,\frac{dv}{dt} + 3v = 24
\quad\Rightarrow\quad
\frac{d^2v}{dt^2} + 3.833333\,\frac{dv}{dt} + 3.75v = 30
$$

$$
\alpha = 1.916667\,\text{s}^{-1},
\qquad
\omega_0 = \sqrt{3.75} = 1.936492\,\text{rad/s}
$$

*Solución.*
Valores iniciales: $v(0^+) = 0$ y $dv/dt(0^+) = (i - v/3)/0.4 = 0$.
Valor final: en cd, el divisor de 6 Ω y 3 Ω da $v(\infty) = 24 \cdot 3/9 = 8\,\text{V}$.
Con $\alpha < \omega_0$ la respuesta es subamortiguada, con $\omega_d = \sqrt{3.75 - 3.673611} = 0.276385\,\text{rad/s}$:

$$
A = 0 - 8 = -8,
\qquad
B = \frac{0 + 1.916667 \cdot (-8)}{0.276385} = -55.478087
$$

$$
v(t) = 8 - e^{-1.917t}\left(8\cos 0.2764t + 55.48\sin 0.2764t\right)\,\text{V}, \quad t > 0
$$

*Verificación.*
En $t = 1\,\text{s}$ la expresión da $v = 4.641016\,\text{V}$, $dv/dt = 4.356926\,\text{V/s}$ y $d^2v/dt^2 = -4.105358\,\text{V/s}^2$, y $-4.105358 + 3.833333 \cdot 4.356926 + 3.75 \cdot 4.641016 = 30.000$.
La simulación de la netlist de la caja da $v(\infty) = 8\,\text{V}$.
