*Planteo.*
En la figura 10.57, la fuente $i_s = 6\cos(200t + 15^\circ)\,\text{A}$ sube hacia el nodo $A$, del que bajan el resistor de 20 Ω y el capacitor de 50 µF, con $v_o$ ($+$ arriba).
De $A$ sale el resistor de 40 Ω, con $i_o$ hacia la derecha, hasta el nodo $B$, del que baja el inductor de 100 mH; por arriba, la fuente de corriente controlada $0.1v_o$ lleva su corriente de $B$ hacia $A$.
Se pide $i_o$ con el análisis nodal.

*Ecuaciones.*
Con $\omega = 200\,\text{rad/s}$: $\mathbf{I}_s = 6\angle 15^\circ = 5.79555 + j1.55291\,\text{A}$, el capacitor vale $1/(j200 \cdot 50 \times 10^{-6}) = -j100\,\Omega$ y el inductor $j200 \cdot 0.1 = j20\,\Omega$; $\mathbf{V}_o = \mathbf{V}_A$.
LCK en $A$ (la fuente controlada entrega $0.1\mathbf{V}_A$) y en $B$ (la toma):

$$
\mathbf{I}_s + 0.1\mathbf{V}_A = \frac{\mathbf{V}_A}{20} + \frac{\mathbf{V}_A}{-j100} + \frac{\mathbf{V}_A - \mathbf{V}_B}{40},
\qquad
\frac{\mathbf{V}_A - \mathbf{V}_B}{40} = \frac{\mathbf{V}_B}{j20} + 0.1\mathbf{V}_A
$$

En forma matricial,

$$
\begin{bmatrix} -0.025 + j0.01 & -0.025 \\ 0.075 & 0.025 - j0.05 \end{bmatrix}
\begin{bmatrix} \mathbf{V}_A \\ \mathbf{V}_B \end{bmatrix}
=
\begin{bmatrix} 5.79555 + j1.55291 \\ 0 \end{bmatrix}
$$

La matriz no es simétrica por la fuente controlada.

*Solución.*

$$
\mathbf{V}_A = 2.44766 - j145.501\,\text{V},
\qquad
\mathbf{V}_B = -176.07 + j84.3633\,\text{V}
$$

$$
\mathbf{I}_o = \frac{\mathbf{V}_A - \mathbf{V}_B}{40} = 4.46293 - j5.7466 = 7.27607\angle -52.1663^\circ\,\text{A},
\qquad
i_o(t) = 7.276\cos(200t - 52.17^\circ)\,\text{A}
$$

*Verificación.*
LCK en $B$ con los valores: el inductor lleva $\mathbf{V}_B/(j20) = 4.21816 + j8.80348\,\text{A}$ y la fuente controlada $0.1\mathbf{V}_A = 0.244766 - j14.5501\,\text{A}$; la suma es $\mathbf{I}_o$.
Balance de potencia compleja: la fuente independiente entrega $\tfrac{1}{2}\mathbf{V}_A\mathbf{I}_s^* = -105.882 - j423.529\,\text{VA}$ y la controlada, cuya corriente sale por $A$, $\tfrac{1}{2}(\mathbf{V}_A - \mathbf{V}_B)(0.1\mathbf{V}_A)^* = 1694.12 + j1270.59\,\text{VA}$; en total, $1588.24 + j847.059\,\text{VA}$.
Los resistores disipan $\tfrac{1}{2} \cdot 145.521^2/20 + \tfrac{1}{2} \cdot 40 \cdot 7.27607^2 = 1588.24\,\text{W}$; el capacitor absorbe $-j105.882$ y el inductor $j952.941\,\text{var}$, que suman $j847.059\,\text{var}$.
La netlist de la caja simula el circuito a 200 rad/s y da el mismo fasor.
