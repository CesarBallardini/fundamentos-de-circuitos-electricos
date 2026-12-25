*Planteo.*
Un filtro pasaaltas RC simple (esquema propio), con el capacitor de 10 µF en serie y la salida en $R$, bloquea la componente de cd y tiene que cortar en 15 Hz; se pide $R$.

*Ecuaciones.*
El divisor de tensión da

$$
\mathbf{H}(s) = \frac{R}{R + 1/(sC)} = \frac{sRC}{1 + sRC},
\qquad
\omega_c = \frac{1}{RC}
$$

*Solución.*

$$
R = \frac{1}{\omega_cC} = \frac{1}{2\pi \cdot 15 \cdot 10 \times 10^{-6}} = 1061.03\,\Omega
$$

*Verificación.*
En 15 Hz la reactancia del capacitor, $1/(2\pi \cdot 15 \cdot 10^{-5}) = 1061.03\,\Omega$, iguala a $R$: $|\mathbf{H}| = |j/(1 + j)| = 0.707107$, 3 dB por debajo.
Casos límite: en cd el capacitor es un circuito abierto y $\mathbf{H}(0) = 0$, que es el bloqueo pedido; a frecuencia muy alta es un cortocircuito y $\mathbf{H} \to 1$.
