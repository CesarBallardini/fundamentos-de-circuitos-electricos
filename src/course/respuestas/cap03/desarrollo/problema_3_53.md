*Planteo.*
El circuito tiene cinco ventanas, con las corrientes de lazo horarias de la figura:

- $I_1$, abajo a la izquierda: la fuente de 12 V (terminal $+$ arriba), el resistor de 1 kΩ y el de 3 kΩ;
- $I_2$, abajo a la derecha: el resistor de 3 kΩ, el de 4 kΩ y el lateral derecho;
- $I_3$, en el medio a la izquierda: el resistor de 1 kΩ, el de 6 kΩ y el de 8 kΩ vertical;
- $I_4$, en el medio a la derecha: el resistor de 8 kΩ vertical, el de 8 kΩ horizontal, la fuente de 3 mA del borde derecho, que apunta hacia arriba, y el de 4 kΩ;
- $I_5$, arriba: el resistor de 2 kΩ y, por debajo, los de 6 kΩ y 8 kΩ horizontales.

*Ecuaciones.*
La fuente de 3 mA sólo está en el lazo 4, que la recorre hacia abajo, en contra de su flecha: $I_4 = -3\,\text{mA}$.
LTK en los otros cuatro lazos, en kΩ y mA, con las caídas en el sentido del lazo:

$$
\begin{aligned}
\text{lazo 1:}\quad & -12 + 1 \cdot (I_1 - I_3) + 3 (I_1 - I_2) = 0 \\
\text{lazo 2:}\quad & 3 (I_2 - I_1) + 4 (I_2 - I_4) = 0 \\
\text{lazo 3:}\quad & 6 (I_3 - I_5) + 8 (I_3 - I_4) + 1 \cdot (I_3 - I_1) = 0 \\
\text{lazo 5:}\quad & 2 I_5 + 8 (I_5 - I_4) + 6 (I_5 - I_3) = 0
\end{aligned}
$$

Con $I_4 = -3$:

$$
\begin{bmatrix} 4 & -3 & -1 & 0 \\ -3 & 7 & 0 & 0 \\ -1 & 0 & 15 & -6 \\ 0 & 0 & -6 & 16 \end{bmatrix}
\begin{bmatrix} I_1 \\ I_2 \\ I_3 \\ I_5 \end{bmatrix}
=
\begin{bmatrix} 12 \\ -12 \\ -24 \\ -24 \end{bmatrix}
$$

*Solución.*
Los lazos 2 y 5 dan $I_2 = (3 I_1 - 12)/7$ e $I_5 = (3 I_3 - 12)/8$.
Al reemplazarlos, el lazo 1 queda $19 I_1 - 7 I_3 = 48$ y el lazo 3, $-I_1 + 12.75\,I_3 = -33$, es decir $I_1 = 12.75\,I_3 + 33$.
Entonces $242.25\,I_3 + 627 - 7 I_3 = 48$, de donde $235.25\,I_3 = -579$:

$$
I_3 = -\frac{2316}{941} = -2.461\,\text{mA},
\qquad
I_1 = \frac{1524}{941} = 1.620\,\text{mA}
$$

$$
I_2 = -\frac{960}{941} = -1.020\,\text{mA},
\qquad
I_4 = -3\,\text{mA},
\qquad
I_5 = -\frac{2280}{941} = -2.423\,\text{mA}
$$

El apéndice G del libro da $I_4 = 3\,\text{mA}$; con la fuente hacia arriba y el lazo horario, el valor es $-3\,\text{mA}$, y las otras cuatro corrientes impresas son las que resultan con ese signo.

*Verificación.*
Por análisis nodal, con la línea inferior como referencia: el lateral izquierdo está a 12 V y el lateral derecho inferior, unido a la línea inferior, a 0 V.
Las incógnitas son $v_P$ (unión de los resistores de 1 kΩ, 3 kΩ, 4 kΩ y 8 kΩ vertical), $v_Q$ (unión de los de 6 kΩ y los dos de 8 kΩ) y $v_R$ (el lateral derecho superior, con el resistor de 2 kΩ y la fuente de 3 mA, que le entrega corriente):

$$
\begin{aligned}
& \frac{v_P - 12}{1} + \frac{v_P}{3} + \frac{v_P}{4} + \frac{v_P - v_Q}{8} = 0 \\
& \frac{v_Q - 12}{6} + \frac{v_Q - v_P}{8} + \frac{v_Q - v_R}{8} = 0 \\
& \frac{v_R - 12}{2} + \frac{v_R - v_Q}{8} = 3
\end{aligned}
$$

La solución es $v_P = 7.9192\,\text{V}$, $v_Q = 12.2295\,\text{V}$ y $v_R = 16.8459\,\text{V}$.
Las corrientes de rama coinciden con las de lazo: por el resistor de 2 kΩ, $(12 - 16.8459)/2 = -2.423\,\text{mA} = I_5$; por el de 3 kΩ, $7.9192/3 = 2.6397\,\text{mA} = I_1 - I_2$; por el de 1 kΩ, $12 - 7.9192 = 4.0808\,\text{mA} = I_1 - I_3$.
