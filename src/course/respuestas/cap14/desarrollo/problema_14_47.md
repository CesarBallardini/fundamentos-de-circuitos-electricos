*Planteo.*
En un circuito LR en serie (esquema propio), la fuente $v_i$ alimenta la bobina $L$, en serie por arriba, y la salida $v_o$ se toma sobre el resistor $R$.
Se pide mostrar que es un filtro pasabajas y calcular su frecuencia de esquina $f_c$ con $L = 2\,\text{mH}$ y $R = 10\,\text{k}\Omega$.

*Ecuaciones.*
Divisor de tensión entre $sL$ y $R$:

$$
\mathbf{H}(s) = \frac{R}{R + sL},
\qquad
\mathbf{H}(j\omega) = \frac{1}{1 + j\omega L/R}
$$

*Solución.*
$\mathbf{H}(0) = 1$ y $\mathbf{H} \to 0$ cuando $\omega \to \infty$: deja pasar las frecuencias bajas y atenúa las altas, un pasabajas.
$|\mathbf{H}| = 1/\sqrt{2}$ cuando $\omega L/R = 1$:

$$
\omega_c = \frac{R}{L} = \frac{10^4}{2 \times 10^{-3}} = 5 \times 10^6\,\text{rad/s},
\qquad
f_c = \frac{\omega_c}{2\pi} = 795775\,\text{Hz} = 795.775\,\text{kHz}
$$

*Verificación.*
Casos límite: en cd la bobina es un cortocircuito y $v_o = v_i$; a frecuencia muy alta es un circuito abierto y $v_o = 0$, los límites de la fórmula.
En $\omega_c$, $\mathbf{H} = 1/(1 + j)$: módulo $0.707107$ ($-3.0103\,\text{dB}$) y fase $-45^\circ$, la tensión de la bobina iguala en módulo a la del resistor.
La netlist de la caja barre la frecuencia y halla la misma $f_c$ donde $|v_o| = 1/\sqrt{2}$ V con 1 V de entrada.
