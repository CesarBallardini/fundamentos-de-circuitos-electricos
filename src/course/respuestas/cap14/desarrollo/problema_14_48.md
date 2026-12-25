*Planteo.*
En la figura 14.86, la fuente $v_s$ ($+$ arriba) alimenta por la bobina de 1 H, en serie por arriba, dos ramas en paralelo: el resistor de 0.25 Ω y el capacitor de 1 F, sobre el que se toma $v_o$ ($+$ arriba).
Se pide $\mathbf{V}_o/\mathbf{V}_s$ y mostrar que es un pasabajas.

*Ecuaciones.*
Divisor de tensión entre $s$ y el paralelo de la salida:

$$
\mathbf{Z} = 0.25 \parallel \frac{1}{s} = \frac{0.25}{1 + 0.25s},
\qquad
\mathbf{H} = \frac{\mathbf{Z}}{s + \mathbf{Z}}
$$

*Solución.*
Al multiplicar por $1 + 0.25s$:

$$
\mathbf{H}(s) = \frac{0.25}{s(1 + 0.25s) + 0.25} = \frac{1}{s^2 + 4s + 1}
$$

$\mathbf{H}(0) = 1$ y $\mathbf{H}(\infty) = 0$: un pasabajas de segundo orden, con polos reales en $s = -2 \pm \sqrt{3}$, es decir $-0.267949$ y $-3.73205$.
Su frecuencia de corte, donde $|\mathbf{H}|^2 = 1/\big((1 - \omega^2)^2 + 16\omega^2\big) = 1/2$, sale de $\omega^4 + 14\omega^2 - 1 = 0$:

$$
\omega_c^2 = -7 + \sqrt{50} = 0.0710678,
\qquad
\omega_c = 0.266585\,\text{rad/s}
$$

*Verificación.*
Casos límite: en cd la bobina es un cortocircuito y el capacitor un circuito abierto, $v_o = v_s$; a frecuencia muy alta el capacitor cortocircuita la salida.
Con $\omega_c^2 = 0.0710678$, $(1 - \omega_c^2)^2 + 16\omega_c^2 = 0.862915 + 1.137085 = 2$.
El corte queda casi sobre el polo más lento, 0.267949 rad/s, porque el otro está más de una década más arriba.
La netlist de la caja barre la frecuencia y da la misma $\omega_c$.
