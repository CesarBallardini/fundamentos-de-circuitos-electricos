*Planteo.*
Se pide la potencia compleja de cuatro cargas: a) $P = 4\,\text{kW}$ con fp 0.86 atrasado; b) $|\mathbf{S}| = 2\,\text{kVA}$ y $P = 1.6\,\text{kW}$, capacitiva; c) $\mathbf{V} = 208\angle 20^\circ\,\text{V}$ e $\mathbf{I} = 6.5\angle -50^\circ\,\text{A}$; d) $\mathbf{V} = 120\angle 30^\circ\,\text{V}$ sobre $\mathbf{Z} = 40 + j60\,\Omega$.
Todos los fasores son eficaces, así que $\mathbf{S} = \mathbf{V}\mathbf{I}^*$, sin el factor $\tfrac{1}{2}$; una carga atrasada (inductiva) tiene $Q > 0$ y una capacitiva, $Q < 0$.

*Ecuaciones.*

$$
\text{a)}\ \ Q = P\tan\theta,
\qquad
\text{b)}\ \ Q = -\sqrt{|\mathbf{S}|^2 - P^2},
\qquad
\text{c)}\ \ \mathbf{S} = \mathbf{V}\mathbf{I}^*,
\qquad
\text{d)}\ \ \mathbf{S} = \frac{V_{rms}^2}{\mathbf{Z}^*}
$$

con $\theta = \cos^{-1}0.86$ en a).

*Solución.*
a) $\tan\theta = 0.593365$, así que $Q = 4000 \cdot 0.593365 = 2373.46\,\text{VAR}$ y $\mathbf{S} = 4000 + j2373.46\,\text{VA}$, de módulo $4000/0.86 = 4651.16\,\text{VA}$.

b) $Q = -\sqrt{2000^2 - 1600^2} = -1200\,\text{VAR}$ y $\mathbf{S} = 1600 - j1200\,\text{VA}$.

c) $\mathbf{S} = 208\angle 20^\circ \cdot 6.5\angle 50^\circ = 1352\angle 70^\circ = 462.411 + j1270.46\,\text{VA}$.

d)

$$
\mathbf{S} = \frac{120^2}{40 - j60} = \frac{14400\,(40 + j60)}{5200} = 110.769 + j166.154\,\text{VA}
$$

*Verificación.*
En a), $|\mathbf{S}|\operatorname{sen}\theta = 4651.16 \cdot 0.510294 = 2373.46\,\text{VAR}$, la misma $Q$.
En c), la impedancia de la carga es $\mathbf{V}/\mathbf{I} = 32\angle 70^\circ\,\Omega$, inductiva, y su fp es $\cos 70^\circ = 0.34202$ atrasado, el de $\mathbf{S}$.
En d), la corriente es $\mathbf{I} = \mathbf{V}/\mathbf{Z} = 1.6641\angle -26.3099^\circ\,\text{A}$, y $I_{rms}^2\mathbf{Z} = 1.6641^2(40 + j60) = 110.769 + j166.154\,\text{VA}$; el ángulo de $\mathbf{S}$, $56.3099^\circ$, es el de $\mathbf{Z}$.
