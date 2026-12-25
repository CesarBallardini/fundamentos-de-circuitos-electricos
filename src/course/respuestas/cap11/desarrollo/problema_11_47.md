*Planteo.*
Se piden la potencia compleja, la promedio y la reactiva de cuatro cargas: a) $v = 112\cos(\omega t + 10^\circ)\,\text{V}$, $i = 4\cos(\omega t - 50^\circ)\,\text{A}$; b) $v = 160\cos 377t\,\text{V}$, $i = 4\cos(377t + 45^\circ)\,\text{A}$; c) $\mathbf{V} = 80\angle 60^\circ\,\text{V}$ rms con $\mathbf{Z} = 50\angle 30^\circ\,\Omega$; d) $\mathbf{I} = 10\angle 60^\circ\,\text{A}$ rms con $\mathbf{Z} = 100\angle 45^\circ\,\Omega$.
En a) y b) las amplitudes son de pico.

*Ecuaciones.*

$$
\text{a), b)}\ \ \mathbf{S} = \tfrac{1}{2}\mathbf{V}_m\mathbf{I}_m^*,
\qquad
\text{c)}\ \ \mathbf{S} = \frac{V_{rms}^2}{\mathbf{Z}^*},
\qquad
\text{d)}\ \ \mathbf{S} = I_{rms}^2\,\mathbf{Z}
$$

*Solución.*
a) $\mathbf{S} = \tfrac{1}{2} \cdot 112 \cdot 4\angle(10^\circ + 50^\circ) = 224\angle 60^\circ = 112 + j193.99\,\text{VA}$: $P = 112\,\text{W}$, $Q = 193.99\,\text{VAR}$.

b) $\mathbf{S} = \tfrac{1}{2} \cdot 160 \cdot 4\angle(0^\circ - 45^\circ) = 320\angle -45^\circ = 226.274 - j226.274\,\text{VA}$: $P = 226.274\,\text{W}$, $Q = -226.274\,\text{VAR}$ (capacitiva, la corriente adelanta).

c) $\mathbf{S} = 6400/(50\angle -30^\circ) = 128\angle 30^\circ = 110.851 + j64\,\text{VA}$: $P = 110.851\,\text{W}$, $Q = 64\,\text{VAR}$.

d) $\mathbf{S} = 100 \cdot 100\angle 45^\circ = 10000\angle 45^\circ = 7071.07 + j7071.07\,\text{VA}$: $P = 7071.07\,\text{W}$, $Q = 7071.07\,\text{VAR}$.

*Verificación.*
En a), el promedio numérico de $v(t)\,i(t)$ sobre un período da 112 W.
En c), la corriente es $\mathbf{I} = \mathbf{V}/\mathbf{Z} = 1.6\angle 30^\circ\,\text{A}$ y $\mathbf{V}\mathbf{I}^* = 128\angle 30^\circ\,\text{VA}$; en d), la tensión es $\mathbf{V} = \mathbf{I}\mathbf{Z} = 1000\angle 105^\circ\,\text{V}$ y $\mathbf{V}\mathbf{I}^* = 10000\angle 45^\circ\,\text{VA}$.
En los cuatro casos el ángulo de $\mathbf{S}$ es el de la carga, $\theta_v - \theta_i$.
El apéndice G imprime en b) una potencia reactiva de $226.3\,\text{VAR}$: corresponde $-226.3\,\text{VAR}$ (capacitiva), como ya indica la $\mathbf{S}$ que imprime el mismo inciso, $226.3 - j226.3\,\text{VA}$; falta el signo.
