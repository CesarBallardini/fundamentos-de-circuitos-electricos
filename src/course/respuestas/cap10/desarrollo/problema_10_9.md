*Planteo.*
En la figura 10.58, la fuente $10\cos 10^3 t\,\text{V}$ ($+$ arriba) llega al nodo $A$ por el resistor de 20 Ω; de $A$ baja otro resistor de 20 Ω, con $i_o$ hacia abajo, y sale el capacitor de 50 µF hasta el nodo $B$.
De $B$ baja la fuente de corriente controlada $4i_o$ (flecha hacia abajo) y sale el inductor de 10 mH hasta el resistor de 30 Ω, que baja a la línea inferior con $v_o$ ($+$ arriba).
Se pide $v_o$ con el análisis nodal.

*Ecuaciones.*
Con $\omega = 10^3\,\text{rad/s}$, el capacitor vale $1/(j10^3 \cdot 50 \times 10^{-6}) = -j20\,\Omega$ y el inductor $j10\,\Omega$; $\mathbf{I}_o = \mathbf{V}_A/20$.
LCK en $A$ y en $B$:

$$
\frac{10 - \mathbf{V}_A}{20} = \frac{\mathbf{V}_A}{20} + \frac{\mathbf{V}_A - \mathbf{V}_B}{-j20},
\qquad
\frac{\mathbf{V}_A - \mathbf{V}_B}{-j20} = 4\,\frac{\mathbf{V}_A}{20} + \frac{\mathbf{V}_B}{30 + j10}
$$

Con $1/(-j20) = j0.05\,\text{S}$ y $1/(30 + j10) = 0.03 - j0.01\,\text{S}$:

$$
\begin{bmatrix} 0.1 + j0.05 & -j0.05 \\ 0.2 - j0.05 & 0.03 + j0.04 \end{bmatrix}
\begin{bmatrix} \mathbf{V}_A \\ \mathbf{V}_B \end{bmatrix}
=
\begin{bmatrix} 0.5 \\ 0 \end{bmatrix}
$$

*Solución.*

$$
\mathbf{V}_A = 1.43564 - j0.643564\,\text{V},
\qquad
\mathbf{V}_B = 0.148515 + j6.48515\,\text{V}
$$

La tensión pedida sale del divisor entre el inductor y el resistor de 30 Ω:

$$
\mathbf{V}_o = \mathbf{V}_B\,\frac{30}{30 + j10} = 2.07921 + j5.79208 = 6.15397\angle 70.2532^\circ\,\text{V},
\qquad
v_o(t) = 6.154\cos(1000t + 70.25^\circ)\,\text{V}
$$

*Verificación.*
Balance de potencia compleja.
La fuente independiente entrega $\tfrac{1}{2} \cdot 10\,\mathbf{I}^* = 2.14109 - j0.160891\,\text{VA}$, con $\mathbf{I} = (10 - \mathbf{V}_A)/20 = 0.428218 + j0.0321782\,\text{A}$; la fuente controlada, con $4\mathbf{I}_o = 0.287129 - j0.128713\,\text{A}$ entrando por su extremo superior, absorbe $\tfrac{1}{2}\mathbf{V}_B(4\mathbf{I}_o)^* = -0.39604 + j0.940594\,\text{VA}$, es decir, entrega $0.39604 - j0.940594\,\text{VA}$.
En total se entregan $2.53713 - j1.10149\,\text{VA}$.
Los tres resistores disipan $2.53713\,\text{W}$; el capacitor absorbe $-j1.31188$ y el inductor $j0.210396\,\text{var}$, que suman $-j1.10149\,\text{var}$.
La netlist de la caja simula el circuito a $10^3\,\text{rad/s}$ y da el mismo fasor.
