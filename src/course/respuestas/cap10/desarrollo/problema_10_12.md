*Planteo.*
En la figura 10.61, la fuente $20\operatorname{sen} 1000t\,\text{A}$ sube hacia el nodo $A$ de la izquierda, del que baja el resistor de 20 Ω (el cruce de su conexión con el cable del resistor de 10 Ω es una unión).
Entre $A$ y el nodo $B$ de la derecha están el resistor de 10 Ω y, por arriba, la fuente de corriente controlada $2i_o$, con la flecha de $A$ hacia $B$.
De $B$ bajan el capacitor de 50 µF y el inductor de 10 mH, por el que baja $i_o$.
Se pide $i_o$ con el análisis nodal.

*Ecuaciones.*
Con $\omega = 1000\,\text{rad/s}$ y referencia coseno, la fuente es $20\angle -90^\circ = -j20\,\text{A}$; el capacitor vale $1/(j1000 \cdot 50 \times 10^{-6}) = -j20\,\Omega$ y el inductor $j10\,\Omega$, con $\mathbf{I}_o = \mathbf{V}_B/(j10)$.
LCK en $A$ y en $B$:

$$
-j20 = \frac{\mathbf{V}_A}{20} + \frac{\mathbf{V}_A - \mathbf{V}_B}{10} + 2\,\frac{\mathbf{V}_B}{j10},
\qquad
\frac{\mathbf{V}_A - \mathbf{V}_B}{10} + 2\,\frac{\mathbf{V}_B}{j10} = \frac{\mathbf{V}_B}{-j20} + \frac{\mathbf{V}_B}{j10}
$$

$$
\begin{bmatrix} 0.15 & -0.1 - j0.2 \\ 0.1 & -0.1 - j0.15 \end{bmatrix}
\begin{bmatrix} \mathbf{V}_A \\ \mathbf{V}_B \end{bmatrix}
=
\begin{bmatrix} -j20 \\ 0 \end{bmatrix}
$$

*Solución.*

$$
\mathbf{V}_A = 320 - j560\,\text{V},
\qquad
\mathbf{V}_B = -160 - j320\,\text{V}
$$

$$
\mathbf{I}_o = \frac{\mathbf{V}_B}{j10} = -32 + j16 = 35.7771\angle 153.435^\circ\,\text{A},
\qquad
i_o(t) = 35.78\cos(1000t + 153.4^\circ)\,\text{A}
$$

*Verificación.*
LCK en $B$: llegan por el resistor $(\mathbf{V}_A - \mathbf{V}_B)/10 = 48 - j24\,\text{A}$ y por la fuente controlada $2\mathbf{I}_o = -64 + j32\,\text{A}$, en total $-16 + j8\,\text{A}$; bajan por el capacitor $16 - j8\,\text{A}$ y por el inductor $-32 + j16\,\text{A}$, que suman lo mismo.
Balance de potencia compleja: la fuente independiente entrega $\tfrac{1}{2}\mathbf{V}_A(-j20)^* = 5600 + j3200\,\text{VA}$ y la controlada $\tfrac{1}{2}(\mathbf{V}_B - \mathbf{V}_A)(2\mathbf{I}_o)^* = 19\,200\,\text{W}$.
Los resistores disipan $\tfrac{1}{2} \cdot 644.981^2/20 + \tfrac{1}{2} \cdot 53.6656^2 \cdot 10 = 24\,800\,\text{W}$; el capacitor absorbe $-j3200$ y el inductor $j6400\,\text{var}$, que suman $j3200\,\text{var}$.
La netlist de la caja simula el circuito a 1000 rad/s y da el mismo fasor.
