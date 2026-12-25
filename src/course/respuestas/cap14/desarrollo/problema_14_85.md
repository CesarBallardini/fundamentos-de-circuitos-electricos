*Planteo.*
En la figura 14.102, la fuente $\mathbf{I}_s$ alimenta el nodo $a$, que tiene el resistor de 200 Ω a tierra; el capacitor de 10 nF va de $a$ al nodo $b$, del que bajan en paralelo la bobina de 30 mH y el resistor de 100 Ω de la salida $\mathbf{V}_o$.
Se piden los diagramas de magnitud y de fase de $\mathbf{H} = \mathbf{V}_o/\mathbf{I}_s$, que la caja obtiene con un barrido de ca.

*Ecuaciones.*
LCK en los nodos $a$ y $b$, con $C = 10\,\text{nF}$ y $L = 30\,\text{mH}$:

$$
\mathbf{I}_s = \frac{\mathbf{V}_a}{200} + sC(\mathbf{V}_a - \mathbf{V}_b),
\qquad
sC(\mathbf{V}_a - \mathbf{V}_b) = \frac{\mathbf{V}_b}{sL} + \frac{\mathbf{V}_b}{100}
$$

*Solución.*
De la segunda, $\mathbf{V}_a = \mathbf{V}_b(s^2LC + 0.01sL + 1)/(s^2LC)$; en la primera, el término en $s^3$ se cancela y queda

$$
\mathbf{H}(s) = \frac{s^2LC}{4.5 \times 10^{-12}s^2 + 1.51 \times 10^{-6}s + 0.005} = \frac{66.67s^2}{s^2 + 3.356 \times 10^5 s + 1.111 \times 10^9}\,\Omega
$$

Los polos son reales, en $-3344.59$ y $-332211\,\text{rad/s}$; en la forma de Bode,

$$
\mathbf{H}(j\omega) = \frac{6 \times 10^{-8}(j\omega)^2}{(1 + j\omega/3344.59)(1 + j\omega/332211)}
$$

La asíntota del módulo sube 40 dB/década hasta 3344.59 rad/s, 20 dB/década hasta 332211 rad/s y queda plana en $\mathbf{H}(\infty) = 66.6667\,\Omega$ (36.48 dB); la fase va de 180° en cd a 0° a frecuencia muy alta.
Es un pasaaltas de segundo orden, con su caída de 3 dB en $\omega_c = 332245\,\text{rad/s}$, donde $|\mathbf{H}| = 66.6667/\sqrt{2}$.

*Verificación.*
Casos límite: en cd la bobina pone $b$ a tierra y $\mathbf{H}(0) = 0$; a frecuencia muy alta la bobina es un circuito abierto y el capacitor un cortocircuito, y la fuente ve $200 \parallel 100 = 66.6667\,\Omega$.
En $\omega = 10^4\,\text{rad/s}$, las dos ecuaciones de nodo resueltas numéricamente dan $-0.548826 + j1.82138\,\Omega$, el valor de la fórmula.
El corte de 3 dB queda apenas sobre el polo alto, 332211 rad/s, porque el polo bajo está dos décadas por debajo.
La netlist de la caja barre la frecuencia y da el mismo $\omega_c$.
