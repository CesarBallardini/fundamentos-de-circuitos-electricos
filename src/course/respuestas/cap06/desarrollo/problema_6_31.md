*Planteo.*
En la figura 6.63, la fuente de corriente $i_s$ (flecha hacia arriba) alimenta los capacitores de 6 µF y 4 µF en paralelo, recorridos hacia abajo por $i_1$ e $i_2$; $v$ es la tensión común, con el $+$ arriba, y $v(0) = 0$.
La corriente sube de 0 a 20 mA entre 0 y 1 s, se mantiene en 20 mA hasta 3 s, salta a $-20\,\text{mA}$ y vuelve en rampa a 0 en 5 s; después es nula.
Se piden $v(t)$, $i_1(t)$ e $i_2(t)$.

*Ecuaciones.*
Los capacitores en paralelo equivalen a $C_{eq} = 6 + 4 = 10\,\mu\text{F}$, y la corriente se reparte en proporción a cada capacitancia (divisor del problema 6.25):

$$
v(t) = \frac{1}{C_{eq}}\int_0^t i_s(\tau)\,d\tau,
\qquad
i_1 = \frac{6}{10}\,i_s,
\qquad
i_2 = \frac{4}{10}\,i_s
$$

*Solución.*
Para $0 < t < 1\,\text{s}$, $i_s = 20t\,\text{mA}$, la carga es $10t^2\,\text{mC}$ y $v = 10^{-2}t^2/10^{-5} = t^2\,\text{kV}$.

Para $1 < t < 3\,\text{s}$, $i_s = 20\,\text{mA}$ y $v = 1 + 2(t - 1) = 2t - 1\,\text{kV}$; en $t = 3\,\text{s}$, $v = 5\,\text{kV}$.

Para $3 < t < 5\,\text{s}$, $i_s = 10t - 50\,\text{mA}$, y la carga agregada desde $t = 3$ es $\int_3^t (10\tau - 50)\,d\tau = 5t^2 - 50t + 105\,\text{mC}$:

$$
v = 5 + \frac{5t^2 - 50t + 105}{10} = 0.5t^2 - 5t + 15.5\,\text{kV}
$$

Para $t > 5\,\text{s}$, $v = 12.5 - 25 + 15.5 = 3\,\text{kV}$, constante.

Las corrientes son $0.6\,i_s$ y $0.4\,i_s$:

$$
i_1 = 12t,\ 12,\ 6t - 30\,\text{mA},
\qquad
i_2 = 8t,\ 8,\ 4t - 20\,\text{mA}
$$

en los tramos $0 < t < 1$, $1 < t < 3$ y $3 < t < 5\,\text{s}$, y nulas después.

*Verificación.*
La carga total es $10 + 40 - 20 = 30\,\text{mC}$ (el triángulo inicial, el rectángulo y el triángulo negativo), y $30\,\text{mC}/10\,\mu\text{F} = 3\,\text{kV}$, el valor final.
Derivando, $4\,\mu\text{F} \cdot d(1000t^2)/dt = 8t\,\text{mA}$, igual a $i_2$ en el primer tramo; y $i_1 + i_2 = i_s$ en cada tramo.
