*Planteo.*
Se pide la potencia compleja de cuatro cargas dadas por dos datos cada una: a) $P = 269\,\text{W}$ y $Q = 150\,\text{VAR}$ capacitiva; b) $|Q| = 2000\,\text{VAR}$ con fp 0.9 adelantado; c) $|\mathbf{S}| = 600\,\text{VA}$ y $Q = 450\,\text{VAR}$ inductiva; d) $V_{rms} = 220\,\text{V}$, $P = 1\,\text{kW}$ y $|\mathbf{Z}| = 40\,\Omega$ inductiva.

*Ecuaciones.*
$\mathbf{S} = P + jQ$, con $Q < 0$ si la carga es capacitiva (fp adelantado) y $Q > 0$ si es inductiva (fp atrasado).
Las relaciones del triángulo de potencias completan el dato que falta:

$$
P = \frac{|Q|}{\tan\theta},
\qquad
P = \sqrt{|\mathbf{S}|^2 - Q^2},
\qquad
|\mathbf{S}| = \frac{V_{rms}^2}{|\mathbf{Z}|}
$$

*Solución.*
a) $\mathbf{S} = 269 - j150\,\text{VA}$.

b) $\theta = \cos^{-1}0.9 = 25.8419^\circ$ y $\tan\theta = 0.484322$, así que $P = 2000/0.484322 = 4129.48\,\text{W}$ y $\mathbf{S} = 4129.48 - j2000\,\text{VA}$.

c) $P = \sqrt{600^2 - 450^2} = 396.863\,\text{W}$ y $\mathbf{S} = 396.863 + j450\,\text{VA}$.

d) $|\mathbf{S}| = 220^2/40 = 1210\,\text{VA}$ y $Q = \sqrt{1210^2 - 1000^2} = 681.249\,\text{VAR}$, positiva: $\mathbf{S} = 1000 + j681.249\,\text{VA}$.

*Verificación.*
En b), $|\mathbf{S}| = 2000/\operatorname{sen}\theta = 4588.31\,\text{VA}$ y $P/|\mathbf{S}| = 0.9$; en c), $P/|\mathbf{S}| = 0.661438$.
En d), por otro camino: $I_{rms} = 220/40 = 5.5\,\text{A}$, $R = P/I_{rms}^2 = 33.0579\,\Omega$ y $X = Q/I_{rms}^2 = 22.5206\,\Omega$, con $\sqrt{R^2 + X^2} = 40\,\Omega$, el módulo dado.
