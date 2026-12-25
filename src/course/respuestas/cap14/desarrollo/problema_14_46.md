*Planteo.*
En la figura 14.85, la fuente de corriente $\mathbf{I}$ inyecta hacia arriba en el nodo $a$, del que bajan el resistor de 1 Ω y la bobina de 1 H; de $a$ sale por arriba el resistor de 1 Ω hacia el nodo $b$, del que bajan el capacitor de 1 F y el resistor de 1 Ω, con $\mathbf{V}_o$ ($+$ arriba).
Se piden a) $\mathbf{H}(\omega) = \mathbf{V}_o/\mathbf{I}$ y b) su módulo en $\omega_0 = 1\,\text{rad/s}$.

*Ecuaciones.*
Con la bobina como $s\,\Omega$ y el capacitor como admitancia $s\,\text{S}$, las LCK en $b$ y en $a$ son

$$
\mathbf{V}_a - \mathbf{V}_b = (s + 1)\,\mathbf{V}_b,
\qquad
\mathbf{I} = \left(1 + \frac{1}{s}\right)\mathbf{V}_a + (\mathbf{V}_a - \mathbf{V}_b)
$$

*Solución.*
a) La primera da $\mathbf{V}_a = (s + 2)\,\mathbf{V}_b$; en la segunda:

$$
\mathbf{I} = \mathbf{V}_b\left[(s + 2)\left(2 + \frac{1}{s}\right) - 1\right] = \mathbf{V}_b\,\frac{2s^2 + 4s + 2}{s}
$$

$$
\mathbf{H}(s) = \frac{s}{2(s + 1)^2} = \frac{0.5s}{s^2 + 2s + 1},
\qquad
\mathbf{H}(\omega) = \frac{j\omega}{2(1 + j\omega)^2}
$$

b) En $\omega = 1$, $|1 + j|^2 = 2$ y

$$
|\mathbf{H}(1)| = \frac{1}{2 \cdot 2} = 0.25\,\Omega
$$

*Verificación.*
Con fasores en $\omega = 1$: $\mathbf{V}_a = (2 + j)\,\mathbf{V}_b$ y $\mathbf{I} = \mathbf{V}_b\,[(2 + j)(2 - j) - 1] = 4\,\mathbf{V}_b$, de modo que $\mathbf{H}(1) = 0.25$, real.
Casos límite: en cd la bobina cortocircuita el nodo $a$ y $\mathbf{H}(0) = 0$; a frecuencia muy alta el capacitor cortocircuita la salida y $\mathbf{H} \to 0$: un pasabanda con el máximo en 1 rad/s.
La netlist de la caja simula el circuito en 1 rad/s y da el mismo módulo.
