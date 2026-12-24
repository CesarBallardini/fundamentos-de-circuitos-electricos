*Planteo.*
La respuesta de escalón de un circuito *RLC* cumple $\dfrac{d^2 i}{dt^2} + 2\dfrac{di}{dt} + 5i = 10$, con $i(0) = 2\,\text{A}$ y $di(0)/dt = 4\,\text{A/s}$.
Se pide $i(t)$.

*Ecuaciones.*
La respuesta es la forzada más la natural.
La forzada es la constante que cumple la ecuación: $5i = 10$, así que $i(\infty) = 2\,\text{A}$.
La natural se obtiene de la ecuación característica

$$
s^2 + 2s + 5 = 0,
\qquad
\alpha = 1\,\text{s}^{-1},
\qquad
\omega_0 = \sqrt{5} = 2.236068\,\text{rad/s}
$$

con raíces $-1 \pm j2$: subamortiguada, $\omega_d = 2\,\text{rad/s}$.

*Solución.*
Con $i = 2 + e^{-t}(A\cos 2t + B\sin 2t)$:

$$
i(0) = 2 + A = 2
\quad\Rightarrow\quad
A = 0,
\qquad
\frac{di}{dt}(0) = -A + 2B = 4
\quad\Rightarrow\quad
B = 2
$$

$$
i(t) = 2 + 2e^{-t}\sin 2t\,\text{A}
$$

*Verificación.*
Con $n = 2e^{-t}\sin 2t$: $dn/dt = 2e^{-t}(2\cos 2t - \sin 2t)$ y $d^2n/dt^2 = 2e^{-t}(-3\sin 2t - 4\cos 2t)$.
Entonces $d^2n/dt^2 + 2\,dn/dt + 5n = 2e^{-t}\left[(-3 - 2 + 5)\sin 2t + (-4 + 4)\cos 2t\right] = 0$, y la constante aporta $5 \cdot 2 = 10$: se cumple la ecuación.
