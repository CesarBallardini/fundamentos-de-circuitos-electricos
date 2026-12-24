*Planteo.*
En la figura 10.59, la fuente $36\operatorname{sen}\omega t\,\text{A}$ sube hacia el nodo $A$, del que bajan el resistor de 2 kΩ y el inductor de 50 mH, con $v_x$ ($+$ arriba).
De $A$ sale el capacitor de 2 µF hasta el nodo $B$, del que bajan la fuente de corriente controlada $0.1v_x$ (flecha hacia abajo) y el resistor de 4 kΩ, con $v_o$ ($+$ arriba).
Se pide $v_o$ para $\omega = 2\,\text{krad/s}$.

*Ecuaciones.*
Con referencia coseno, la fuente es $36\angle -90^\circ = -j36\,\text{A}$; el inductor vale $j2000 \cdot 0.05 = j100\,\Omega$ y el capacitor $1/(j2000 \cdot 2 \times 10^{-6}) = -j250\,\Omega$; $\mathbf{V}_x = \mathbf{V}_A$ y $\mathbf{V}_o = \mathbf{V}_B$.
LCK en $A$ y en $B$:

$$
-j36 = \frac{\mathbf{V}_A}{2000} + \frac{\mathbf{V}_A}{j100} + \frac{\mathbf{V}_A - \mathbf{V}_B}{-j250},
\qquad
\frac{\mathbf{V}_A - \mathbf{V}_B}{-j250} = 0.1\mathbf{V}_A + \frac{\mathbf{V}_B}{4000}
$$

$$
\begin{bmatrix} 0.0005 - j0.006 & -j0.004 \\ 0.1 - j0.004 & 0.00025 + j0.004 \end{bmatrix}
\begin{bmatrix} \mathbf{V}_A \\ \mathbf{V}_B \end{bmatrix}
=
\begin{bmatrix} -j36 \\ 0 \end{bmatrix}
$$

*Solución.*

$$
\mathbf{V}_A = 13.4158 - j358.206\,\text{V},
\qquad
\mathbf{V}_o = \mathbf{V}_B = 8935.1 + j535.633 = 8951.14\angle 3.43061^\circ\,\text{V}
$$

$$
v_o(t) = 8951\cos(2000t + 3.431^\circ)\,\text{V}
$$

El valor grande de $v_o$ se debe a la fuente controlada: su transconductancia de 0.1 S sobre los 4 kΩ da una ganancia de tensión de 400.

*Verificación.*
LCK en $B$ con los valores: por el capacitor llega $(\mathbf{V}_A - \mathbf{V}_B)/(-j250) = 3.57536 - j35.6867\,\text{A}$, y bajan $0.1\mathbf{V}_A = 1.34158 - j35.8206\,\text{A}$ y $\mathbf{V}_B/4000 = 2.23378 + j0.133908\,\text{A}$, que suman lo mismo.
Balance de potencia compleja: la fuente independiente entrega $\tfrac{1}{2}\mathbf{V}_A(-j36)^* = 6447.72 + j241.485\,\text{VA}$ y la controlada entrega $-\tfrac{1}{2}\mathbf{V}_B(0.1\mathbf{V}_A)^* = 3599.77 - j160\,390\,\text{VA}$.
Los resistores disipan $\tfrac{1}{2} \cdot 358.458^2/2000 + \tfrac{1}{2} \cdot 8951.14^2/4000 = 10\,047.5\,\text{W}$, la suma de las partes reales; el inductor absorbe $j642.459$ y el capacitor $-j160\,791\,\text{var}$, cuya suma, $-j160\,148\,\text{var}$, es la de las partes imaginarias.
La netlist de la caja simula el circuito a 2000 rad/s y da el mismo fasor.
