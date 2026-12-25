*Planteo.*
Se pide la impedancia de tres cargas a partir de sus potencias: a) $P = 1\,\text{kW}$ con fp 0.8 adelantado a $220\,\text{V}$ rms; b) $P = 1.5\,\text{kW}$ y $Q = 2\,\text{kVAR}$ inductiva con $12\,\text{A}$ rms; c) $\mathbf{S} = 4500\angle 60^\circ\,\text{VA}$ con $\mathbf{V} = 120\angle 45^\circ\,\text{V}$.
Como en toda la sección, las tensiones y corrientes son eficaces (en c) la tensión también se toma eficaz).

*Ecuaciones.*
De $\mathbf{S} = \mathbf{V}\mathbf{I}^*$ e $\mathbf{I} = \mathbf{V}/\mathbf{Z}$ salen las dos formas

$$
\mathbf{S} = \frac{V_{rms}^2}{\mathbf{Z}^*}\ \Rightarrow\ \mathbf{Z} = \frac{V_{rms}^2}{\mathbf{S}^*},
\qquad
\mathbf{S} = I_{rms}^2\,\mathbf{Z}\ \Rightarrow\ \mathbf{Z} = \frac{\mathbf{S}}{I_{rms}^2}
$$

La primera sirve cuando se conoce la tensión (a y c); la segunda, cuando se conoce la corriente (b).

*Solución.*
a) Con fp 0.8 adelantado, $Q = -P\tan(\cos^{-1}0.8) = -750\,\text{VAR}$ y $\mathbf{S} = 1000 - j750 = 1250\angle -36.8699^\circ\,\text{VA}$:

$$
\mathbf{Z} = \frac{220^2}{1000 + j750} = \frac{48400}{1250\angle 36.8699^\circ} = 38.72\angle -36.8699^\circ = 30.976 - j23.232\,\Omega
$$

b) $\mathbf{S} = 1500 + j2000\,\text{VA}$:

$$
\mathbf{Z} = \frac{1500 + j2000}{12^2} = 10.4167 + j13.8889 = 17.3611\angle 53.1301^\circ\,\Omega
$$

c)

$$
\mathbf{Z} = \frac{120^2}{4500\angle -60^\circ} = 3.2\angle 60^\circ = 1.6 + j2.77128\,\Omega
$$

La fase de la tensión no interviene: sólo cuenta $V_{rms}^2$.

*Verificación.*
En a), la corriente es $1250/220 = 5.68182\,\text{A}$ y $I_{rms}^2\mathbf{Z} = 5.68182^2 \cdot 38.72\angle -36.8699^\circ = 1250\angle -36.8699^\circ\,\text{VA}$, la potencia dada; la parte reactiva negativa confirma la carga capacitiva.
En b), la tensión es $12 \cdot 17.3611 = 208.333\,\text{V}$ y $V_{rms}^2/\mathbf{Z}^* = 1500 + j2000\,\text{VA}$.
En c), la corriente es $\mathbf{I} = (\mathbf{S}/\mathbf{V})^* = 37.5\angle -15^\circ\,\text{A}$ y $\mathbf{V}/\mathbf{I} = 3.2\angle 60^\circ\,\Omega$; en los tres casos el ángulo de $\mathbf{Z}$ es el de $\mathbf{S}$.
