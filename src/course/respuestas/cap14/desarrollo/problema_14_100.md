*Planteo.*
Un filtro pasabajas RC simple (esquema propio), con $R$ en serie y la salida en el capacitor de 0.5 µF, tiene que cortar en 20 kHz; se pide $R$.

*Ecuaciones.*
El divisor de tensión da

$$
\mathbf{H}(s) = \frac{1/(sC)}{R + 1/(sC)} = \frac{1}{1 + sRC},
\qquad
\omega_c = \frac{1}{RC}
$$

*Solución.*

$$
R = \frac{1}{\omega_cC} = \frac{1}{2\pi \cdot 20 \times 10^3 \cdot 0.5 \times 10^{-6}} = 15.9155\,\Omega
$$

*Verificación.*
En 20 kHz la reactancia del capacitor, $1/(2\pi \cdot 20 \times 10^3 \cdot 0.5 \times 10^{-6}) = 15.9155\,\Omega$, iguala a $R$: $|\mathbf{H}| = 1/|1 + j| = 0.707107$, 3 dB por debajo.
Casos límite: en cd el capacitor es un circuito abierto y $\mathbf{H}(0) = 1$; a frecuencia muy alta pone la salida en cortocircuito y $\mathbf{H} \to 0$.
