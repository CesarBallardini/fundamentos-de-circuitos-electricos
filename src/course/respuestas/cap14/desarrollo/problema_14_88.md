*Planteo.*
En la figura 14.105, la fuente de $1\angle 0^\circ\,\text{V}$ alimenta en serie el resistor de 1 Ω y la bobina de 2 H hasta el nodo $a$, del que bajan el capacitor de 1 F y la bobina de 1 H; el capacitor de 2 F va de $a$ al nodo $b$, con el resistor de 1 Ω de la salida $\mathbf{V}_o$ a tierra.
Se piden los diagramas de Bode de magnitud y de fase de $\mathbf{V}_o$, es decir de $\mathbf{H} = \mathbf{V}_o/\mathbf{V}_s$, que la caja obtiene con un barrido de ca.

*Ecuaciones.*
LCK en $b$ y en $a$, con la rama de entrada de impedancia $1 + 2s$:

$$
2s(\mathbf{V}_a - \mathbf{V}_b) = \mathbf{V}_b,
\qquad
\frac{\mathbf{V}_s - \mathbf{V}_a}{1 + 2s} = s\mathbf{V}_a + \frac{\mathbf{V}_a}{s} + 2s(\mathbf{V}_a - \mathbf{V}_b)
$$

*Solución.*
La primera da $\mathbf{V}_a = \mathbf{V}_b(1 + 2s)/(2s)$; la segunda, multiplicada por $1 + 2s$, queda $\mathbf{V}_s = \mathbf{V}_a(6s^2 + 3s + 3 + 1/s) - 2s(1 + 2s)\mathbf{V}_b$, y al reemplazar,

$$
\mathbf{V}_s = \mathbf{V}_b\,\frac{(1 + 2s)(2s^3 + 3s^2 + 3s + 1)}{2s^2} = \mathbf{V}_b\,\frac{(1 + 2s)^2(s^2 + s + 1)}{2s^2}
$$

$$
\mathbf{H}(s) = \frac{2s^2}{(1 + 2s)^2(1 + s + s^2)} = \frac{0.5s^2}{s^4 + 2s^3 + 2.25s^2 + 1.25s + 0.25}
$$

En la forma de Bode, $\mathbf{H}(j\omega) = 2(j\omega)^2/\{(1 + j\omega/0.5)^2[1 + j\omega + (j\omega)^2]\}$: un cero doble en el origen, un polo doble en 0.5 rad/s y un par complejo con $\omega_n = 1\,\text{rad/s}$ y $\zeta = 0.5$.
La asíntota del módulo sube 40 dB/década hasta 0.5 rad/s, queda plana hasta 1 rad/s (en $20\log_{10}(2 \cdot 0.25) = -6.02\,\text{dB}$) y baja 40 dB/década después; la fase va de 180° a $-180^\circ$.
Es un pasabanda; su máximo, hallado numéricamente, está en $\omega = 0.874279\,\text{rad/s}$ (0.139146 Hz) y vale $-7.61602\,\text{dB}$.

*Verificación.*
Casos límite: en cd la bobina de 1 H pone $a$ a tierra y el capacitor de 2 F está abierto, y a frecuencia muy alta la bobina de 2 H está abierta: $\mathbf{V}_o \to 0$ en los dos extremos.
En $\omega = 1\,\text{rad/s}$, las dos ecuaciones de nodo resueltas numéricamente dan $0.32 - j0.24$, igual que la fórmula, de módulo 0.4 ($-7.9588\,\text{dB}$), apenas por debajo del máximo.
La netlist de la caja barre la frecuencia y da el mismo máximo en dB.
