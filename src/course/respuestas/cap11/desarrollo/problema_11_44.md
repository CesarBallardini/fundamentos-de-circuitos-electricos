*Planteo.*
En la figura 11.69, la fuente $v_s = 100\cos 2000t\,\text{V}$ ($+$ arriba) alimenta, por el resistor de 30 Ω y el capacitor de 40 µF en serie, el nodo $c$, del que baja el inductor de 60 mH con $i_x$ hacia abajo.
De $c$, el resistor de 20 Ω lleva a la fuente de tensión controlada $4i_x$ ($+$ arriba), que baja a la referencia.
Se pide la potencia compleja que entrega $v_s$; como en el libro desde la sección 11.4, se usan fasores eficaces: $\mathbf{V}_s = 100/\sqrt{2} = 70.7107\angle 0^\circ\,\text{V}$.

*Ecuaciones.*
A $\omega = 2000\,\text{rad/s}$: $1/(j\omega C) = -j12.5\,\Omega$ y $j\omega L = j120\,\Omega$.
Con $\mathbf{I}_x = \mathbf{V}_c/(j120)$, la corriente del resistor de 20 Ω es $(\mathbf{V}_c - 4\mathbf{I}_x)/20 = \mathbf{V}_c(1 + j0.0333333)/20$, y la LCK en $c$ es

$$
\frac{\mathbf{V}_s - \mathbf{V}_c}{30 - j12.5} = \frac{\mathbf{V}_c}{j120} + \frac{\mathbf{V}_c(1 + j0.0333333)}{20}
\quad\Rightarrow\quad
\mathbf{V}_c(0.0784024 + j0.00516765) = 2.00835 + j0.836813
$$

*Solución.*

$$
\mathbf{V}_c = 26.2056 + j8.94605\,\text{V},
\qquad
\mathbf{I} = \frac{\mathbf{V}_s - \mathbf{V}_c}{30 - j12.5} = 1.36992 + j0.272598 = 1.39678\angle 11.2542^\circ\,\text{A}
$$

$$
\mathbf{S} = \mathbf{V}_s\mathbf{I}^* = 70.7107 \cdot 1.39678\angle -11.2542^\circ = 96.868 - j19.2756\,\text{VA}
$$

*Verificación.*
Conservación de la potencia compleja, con $\mathbf{I}_x = 0.230754\angle -71.1512^\circ\,\text{A}$ e $\mathbf{I}_{20} = 1.3853\angle 20.758^\circ\,\text{A}$.
Los resistores absorben $1.39678^2 \cdot 30 + 1.3853^2 \cdot 20 = 58.5297 + 38.3808\,\text{W}$; el capacitor, $-1.39678^2 \cdot 12.5 = -24.3874\,\text{VAR}$, y el inductor, $0.230754^2 \cdot 120 = 6.38971\,\text{VAR}$; la fuente controlada, recorrida por $\mathbf{I}_{20}$ de $+$ a $-$, absorbe $4\mathbf{I}_x\mathbf{I}_{20}^* = -0.0425981 - j1.27794\,\text{VA}$.
La suma, $96.868 - j19.2756\,\text{VA}$, es lo que entrega $v_s$.
La netlist de la caja simula el circuito y da la misma potencia compleja.
