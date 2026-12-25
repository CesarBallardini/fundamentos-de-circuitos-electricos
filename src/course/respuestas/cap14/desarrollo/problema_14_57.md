*Planteo.*
La figura 14.88 tiene dos escaleras alimentadas por $\mathbf{V}_s$: en a), el resistor de 1 Ω en serie, el capacitor de 1 F a tierra (nodo $a$), el capacitor de 1 F en serie y el resistor de 1 Ω de salida (nodo $b$, $\mathbf{V}_o$); en b), la bobina de 1 H en serie, el resistor de 1 Ω a tierra, el resistor de 1 Ω en serie y la bobina de 1 H de salida.
Se piden la frecuencia central y el ancho de banda de cada pasabanda.

*Ecuaciones.*
Nodal en $s$, con $\mathbf{V}_a$ el nodo del medio y $\mathbf{V}_b = \mathbf{V}_o$.
En a):

$$
s(\mathbf{V}_a - \mathbf{V}_b) = \mathbf{V}_b,
\qquad
\mathbf{V}_s - \mathbf{V}_a = s\mathbf{V}_a + s(\mathbf{V}_a - \mathbf{V}_b)
$$

En b):

$$
\mathbf{V}_a - \mathbf{V}_b = \frac{\mathbf{V}_b}{s},
\qquad
\frac{\mathbf{V}_s - \mathbf{V}_a}{s} = \mathbf{V}_a + (\mathbf{V}_a - \mathbf{V}_b)
$$

*Solución.*
En los dos casos la primera ecuación da $\mathbf{V}_a = \mathbf{V}_b(s + 1)/s$, y la segunda (multiplicada por $s$ en b)), $\mathbf{V}_s = \mathbf{V}_a(2s + 1) - s\mathbf{V}_b$.
Por eso las dos escaleras tienen la misma función:

$$
\mathbf{H}(s) = \frac{\mathbf{V}_o}{\mathbf{V}_s} = \frac{s}{(s + 1)(2s + 1) - s^2} = \frac{s}{s^2 + 3s + 1}
$$

Comparada con $ks/(s^2 + Bs + \omega_0^2)$, es un pasabanda con

$$
\omega_0 = 1\,\text{rad/s},
\qquad
B = 3\,\text{rad/s},
\qquad
|\mathbf{H}|_{\max} = \frac{k}{B} = \frac{1}{3}
$$

*Verificación.*
Casos límite: en a), en cd el capacitor en serie es un circuito abierto, y a frecuencia muy alta el capacitor a tierra es un cortocircuito; en b), en cd la bobina de salida es un cortocircuito, y a frecuencia muy alta la bobina en serie es un circuito abierto: $\mathbf{V}_o \to 0$ en los dos extremos, como corresponde a un pasabanda.
En $\omega = 1\,\text{rad/s}$, $\mathbf{H}(j1) = j/(-1 + j3 + 1) = 1/3$, real y máximo.
Las frecuencias de media potencia, $\mp 1.5 + \sqrt{1 + 1.5^2}$, son 0.302776 y 3.30278 rad/s: diferencia 3 y producto 1, y en ellas $|\mathbf{H}| = 0.235702 = (1/3)/\sqrt{2}$.
La netlist de la caja simula las dos escaleras y da los mismos $\omega_0$, $B$ y máximo.
