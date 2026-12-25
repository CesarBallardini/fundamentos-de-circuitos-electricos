*Planteo.*
En la figura 11.86, la fuente $0.6\operatorname{sen}(2t + 20^\circ)\,\text{V}$ ($+$ arriba) alimenta, por el resistor de 8 Ω y el inductor de 3 H en serie, la entrada inversora de un amplificador operacional cuya entrada no inversora va a la referencia.
La realimentación es el resistor de 10 Ω en paralelo con el capacitor de 0.1 F, y la salida alimenta el resistor de 12 Ω.
Se piden la potencia compleja que entrega la fuente y la potencia promedio en el resistor de 12 Ω.
Se usan fasores eficaces: $0.6\operatorname{sen}(2t + 20^\circ) = 0.6\cos(2t - 70^\circ)$, así que $\mathbf{V}_s = (0.6/\sqrt{2})\angle -70^\circ = 0.424264\angle -70^\circ\,\text{V}$.

*Ecuaciones.*
A $\omega = 2\,\text{rad/s}$: $j\omega L = j6\,\Omega$ y $1/(j\omega C) = -j5\,\Omega$.
La entrada inversora es tierra virtual, así que la fuente ve sólo la rama de entrada:

$$
\mathbf{Z}_i = 8 + j6\,\Omega,
\qquad
\mathbf{Z}_f = 10 \parallel (-j5) = 2 - j4\,\Omega,
\qquad
\mathbf{I} = \frac{\mathbf{V}_s}{\mathbf{Z}_i},
\qquad
\mathbf{V}_o = -\mathbf{I}\,\mathbf{Z}_f
$$

*Solución.*
a)

$$
\mathbf{S} = \mathbf{V}_s\mathbf{I}^* = \frac{V_{s,rms}^2}{\mathbf{Z}_i^*} = \frac{0.18}{8 - j6} = 0.0144 + j0.0108\,\text{VA}
$$

b) $|\mathbf{I}| = 0.424264/10 = 0.0424264\,\text{A}$ y $|\mathbf{V}_o| = 0.0424264 \cdot 4.47214 = 0.189737\,\text{V}$ rms:

$$
P = \frac{0.189737^2}{12} = 3\,\text{mW}
$$

*Verificación.*
Conservación en la rama de entrada: el resistor de 8 Ω absorbe $0.0424264^2 \cdot 8 = 0.0144\,\text{W}$ y el inductor $0.0424264^2 \cdot 6 = 0.0108\,\text{VAR}$, toda la potencia de la fuente; la potencia del resistor de 12 Ω la entrega el amplificador.
Con amplitudes de pico: $|\mathbf{V}_o| = 0.268328\,\text{V}$ de pico y $P = \tfrac{1}{2} \cdot 0.268328^2/12 = 3\,\text{mW}$, el mismo valor.
La netlist de la caja simula el circuito y da las mismas potencias.
El apéndice G imprime 2.904 mW en b); con $\mathbf{Z}_i = 8 + j6\,\Omega$ y $\mathbf{Z}_f = 2 - j4\,\Omega$ corresponden 3.000 mW.
