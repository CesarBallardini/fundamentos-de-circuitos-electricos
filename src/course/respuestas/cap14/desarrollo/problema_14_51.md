*Planteo.*
Se pide diseñar un filtro RL pasabajas (esquema propio) con una bobina de 40 mH y una frecuencia de corte de 5 kHz.
Para que sea pasabajas, la bobina va en serie y la salida se toma sobre $R$.

*Ecuaciones.*
Divisor de tensión entre $j\omega L$ y $R$:

$$
\mathbf{H}(\omega) = \frac{R}{R + j\omega L} = \frac{1}{1 + j\omega/\omega_c},
\qquad
\omega_c = \frac{R}{L}
$$

*Solución.*
Con $\omega_c = 2\pi \cdot 5000 = 31415.9\,\text{rad/s}$:

$$
R = \omega_c L = 31415.9 \cdot 0.04 = 1256.64\,\Omega
$$

*Verificación.*
Con el $R$ hallado, $f_c = R/(2\pi L) = 1256.64/0.251327 = 5000\,\text{Hz}$.
En 5 kHz la reactancia de la bobina, $\omega_c L = 1256.64\,\Omega$, iguala a $R$, y $|\mathbf{H}| = 1/\sqrt{2}$; en cd $\mathbf{H} = 1$ y a frecuencia muy alta $\mathbf{H} \to 0$, como corresponde a un pasabajas.
