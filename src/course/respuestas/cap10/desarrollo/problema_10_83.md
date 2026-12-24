*Planteo.*
En la figura 10.125, la fuente $i_s = 2\cos(10^3 t)\,\text{A}$ (flecha hacia arriba) inyecta su corriente en el nodo $T$, del que bajan el resistor de 4 Ω y salen el de 2 Ω (por arriba) hasta el nodo $R$ y el de 6 Ω hasta el nodo $B$.
De $B$ baja el inductor de 10 mH y sale el resistor de 8 Ω hasta $R$; de $R$ baja el capacitor de 4 µF, con $v_o$ ($+$ arriba).
Se pide $v_o(t)$ con el simulador.

*Ecuaciones.*
A $\omega = 1000\,\text{rad/s}$ ($f = 159.155\,\text{Hz}$ en el análisis `.ac`): $j1000 \cdot 0.01 = j10\,\Omega$ y $1/(j1000 \cdot 4 \times 10^{-6}) = -j250\,\Omega$; la fuente es $2\angle 0^\circ\,\text{A}$.
Las ecuaciones nodales que resuelve el simulador, en $T$, $B$ y $R$:

$$
\begin{bmatrix} 0.916667 & -0.166667 & -0.5 \\ -0.166667 & 0.291667 - j0.1 & -0.125 \\ -0.5 & -0.125 & 0.625 + j0.004 \end{bmatrix}
\begin{bmatrix} \mathbf{V}_T \\ \mathbf{V}_B \\ \mathbf{V}_R \end{bmatrix}
=
\begin{bmatrix} 2 \\ 0 \\ 0 \end{bmatrix}
$$

*Solución.*
$\mathbf{V}_T = 6.5082 + j1.93315\,\text{V}$, $\mathbf{V}_B = 5.08238 + j3.82033\,\text{V}$ y

$$
\mathbf{V}_o = \mathbf{V}_R = 6.23757 + j2.27067 = 6.63801\angle 20.0031^\circ\,\text{V}
$$

$$
v_o(t) = 6.638\cos(1000t + 20^\circ)\,\text{V}
$$

*Verificación.*
Balance de potencia compleja: la fuente entrega $\tfrac{1}{2}\mathbf{V}_T \cdot 2 = 6.5082 + j1.93315\,\text{VA}$.
Los cuatro resistores disipan $\tfrac{1}{2}(|\mathbf{V}_T - \mathbf{V}_R|^2/2 + |\mathbf{V}_T|^2/4 + |\mathbf{V}_T - \mathbf{V}_B|^2/6 + |\mathbf{V}_B - \mathbf{V}_R|^2/8) = 6.5082\,\text{W}$, y el inductor y el capacitor absorben $\tfrac{1}{2}(|\mathbf{V}_B|^2/10 - |\mathbf{V}_R|^2/250) = 1.93315\,\text{var}$.
La respuesta impresa en el apéndice G, $6.611\cos(1000t - 159.2^\circ)\,\text{V}$, no cumple estas ecuaciones; ninguna variante simple de signos da lo impreso.
La netlist de la caja da el mismo fasor.
