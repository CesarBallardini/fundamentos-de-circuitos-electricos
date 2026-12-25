*Planteo.*
Una red RLC en serie (esquema propio) tiene $R = 2\,\text{k}\Omega$, $L = 40\,\text{mH}$ y $C = 1\,\mu\text{F}$.
Se pide su impedancia $\mathbf{Z}$, vista desde los bornes, en la frecuencia de resonancia $\omega_0$ y en $\omega_0/4$, $\omega_0/2$, $2\omega_0$ y $4\omega_0$.

*Ecuaciones.*
Las impedancias de los tres elementos se suman:

$$
\mathbf{Z}(\omega) = R + j\left(\omega L - \frac{1}{\omega C}\right),
\qquad
\omega_0 = \frac{1}{\sqrt{LC}}
$$

*Solución.*

$$
\omega_0 = \frac{1}{\sqrt{0.04 \cdot 10^{-6}}} = 5000\,\text{rad/s}
$$

En $\omega_0$ las dos reactancias valen $\omega_0 L = 1/(\omega_0 C) = 200\,\Omega$; en $k\omega_0$, la inductiva es $200k$ y la capacitiva $200/k\,\Omega$:

| $\omega$ | $\omega L$ (Ω) | $1/(\omega C)$ (Ω) | $\mathbf{Z}$ (Ω) |
|:--|--:|--:|:--|
| $\omega_0/4 = 1250$ rad/s | 50 | 800 | $2000 - j750 = 2136.00\angle -20.5560^\circ$ |
| $\omega_0/2 = 2500$ rad/s | 100 | 400 | $2000 - j300 = 2022.37\angle -8.53077^\circ$ |
| $\omega_0 = 5000$ rad/s | 200 | 200 | $2000$ |
| $2\omega_0 = 10000$ rad/s | 400 | 100 | $2000 + j300 = 2022.37\angle 8.53077^\circ$ |
| $4\omega_0 = 20000$ rad/s | 800 | 50 | $2000 + j750 = 2136.00\angle 20.5560^\circ$ |

*Verificación.*
Con $Q = \omega_0 L/R = 0.1$, la reactancia es $X = RQ\,(\omega/\omega_0 - \omega_0/\omega)$: en $4\omega_0$, $200\,(4 - 0.25) = 750\,\Omega$, y en $\omega_0/4$ el mismo valor con el signo cambiado, porque la expresión cambia de signo al invertir $\omega/\omega_0$; por eso la tabla es simétrica.
Casos límite: con $\omega \to 0$ domina el capacitor ($|\mathbf{Z}| \to \infty$, capacitiva) y con $\omega \to \infty$ la bobina (inductiva), como indica el signo de la parte imaginaria a cada lado de $\omega_0$.
La netlist de la caja barre la frecuencia y halla $\omega_0$ donde la corriente queda en fase con la fuente.
