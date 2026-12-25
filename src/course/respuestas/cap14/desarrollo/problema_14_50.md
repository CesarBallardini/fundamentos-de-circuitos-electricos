*Planteo.*
En la figura 14.87, la fuente $v_i(t)$ ($+$ arriba) alimenta el resistor de 200 Ω, en serie por arriba, y la bobina de 0.1 H, sobre la que se toma $v_o(t)$ ($+$ arriba).
Se pide qué tipo de filtro es y su frecuencia de corte $f_c$.

*Ecuaciones.*
Divisor de tensión entre $R$ y $j\omega L$:

$$
\mathbf{H}(\omega) = \frac{j\omega L}{R + j\omega L} = \frac{j\omega/\omega_c}{1 + j\omega/\omega_c},
\qquad
\omega_c = \frac{R}{L}
$$

*Solución.*
$\mathbf{H}(0) = 0$ y $\mathbf{H} \to 1$ cuando $\omega \to \infty$: es un pasaaltas.

$$
\omega_c = \frac{200}{0.1} = 2000\,\text{rad/s},
\qquad
f_c = \frac{2000}{2\pi} = 318.310\,\text{Hz}
$$

*Verificación.*
Casos límite: en cd la bobina cortocircuita la salida y $v_o = 0$; a frecuencia muy alta es un circuito abierto y $v_o = v_i$.
En $\omega_c$ la reactancia de la bobina vale $2000 \cdot 0.1 = 200\,\Omega$, igual a $R$, y $|\mathbf{H}| = 1/\sqrt{2}$ con fase $+45^\circ$.
La netlist de la caja barre la frecuencia y halla la misma $f_c$ donde $|v_o| = 1/\sqrt{2}$ V con 1 V de entrada.
