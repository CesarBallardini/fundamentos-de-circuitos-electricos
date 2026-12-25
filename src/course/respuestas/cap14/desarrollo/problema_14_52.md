*Planteo.*
Un filtro RL pasaaltas (esquema propio) tiene $L = 40\,\text{mH}$ y una frecuencia de corte de 100 kHz; se pide $R$.
Para que sea pasaaltas, el resistor va en serie y la salida se toma sobre la bobina.

*Ecuaciones.*
Divisor de tensión entre $R$ y $j\omega L$:

$$
\mathbf{H}(\omega) = \frac{j\omega L}{R + j\omega L} = \frac{j\omega/\omega_c}{1 + j\omega/\omega_c},
\qquad
\omega_c = \frac{R}{L}
$$

*Solución.*
Con $\omega_c = 2\pi \cdot 10^5 = 628319\,\text{rad/s}$:

$$
R = \omega_c L = 628319 \cdot 0.04 = 25132.7\,\Omega
$$

*Verificación.*
Con el $R$ hallado, $f_c = R/(2\pi L) = 25132.7/0.251327 = 100000\,\text{Hz}$.
La frecuencia de corte es la misma que la del pasabajas con los mismos elementos: con $R$ y $L$ dados, cambiar dónde se toma la salida cambia el tipo de filtro, no la esquina; por eso el problema 14.51, con la misma bobina y una esquina 20 veces menor, da un $R$ 20 veces menor, 1256.64 Ω.
