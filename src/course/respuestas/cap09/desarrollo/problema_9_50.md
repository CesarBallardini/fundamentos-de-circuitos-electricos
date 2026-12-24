*Planteo.*
En la figura 9.57, la fuente de corriente $i_s = 5\cos(100t + 40^\circ)\,\text{A}$ (flecha hacia arriba) alimenta dos ramas en paralelo: el capacitor de 1 mF y la rama del inductor de 0.1 H en serie con el resistor de 20 Ω.
$v_x$ es la tensión de ese resistor, con el $+$ arriba (la «ñ» impresa debajo de $v_x$ es el signo menos de la polaridad).
Se pide $v_x(t)$.

*Ecuaciones.*
Con $\omega = 100\,\text{rad/s}$, $1/(j\omega C) = 1/(j0.1) = -j10\,\Omega$ y $j\omega L = j10\,\Omega$; el fasor de la fuente es $\mathbf{I}_s = 5\angle 40^\circ\,\text{A}$.
Un divisor de corriente da la corriente de la rama del resistor, y la ley de Ohm su tensión:

$$
\mathbf{I}_2 = \mathbf{I}_s\,\frac{-j10}{-j10 + j10 + 20},
\qquad
\mathbf{V}_x = 20\,\mathbf{I}_2
$$

*Solución.*
Las reactancias de la malla se cancelan y el denominador queda en 20 Ω:

$$
\mathbf{I}_2 = (5\angle 40^\circ)\,\frac{-j10}{20} = (5\angle 40^\circ)(0.5\angle -90^\circ) = 2.5\angle -50^\circ\,\text{A}
$$

$$
\mathbf{V}_x = 20 \cdot 2.5\angle -50^\circ = 50\angle -50^\circ\,\text{V},
\qquad
v_x(t) = 50\cos(100t - 50^\circ)\,\text{V}
$$

*Verificación.*
LCK en el nodo de arriba: la tensión del paralelo es $\mathbf{V} = \mathbf{I}_2(20 + j10) = 51.2905 - j22.2325\,\text{V}$, el capacitor lleva $\mathbf{V}/(-j10) = 2.22325 + j5.12905\,\text{A}$ y la rama del resistor $\mathbf{I}_2 = 1.60697 - j1.91511\,\text{A}$; su suma es $3.83022 + j3.21394 = 5\angle 40^\circ\,\text{A}$, la corriente de la fuente.
Balance de potencia media: la fuente entrega $\tfrac{1}{2}\operatorname{Re}(\mathbf{V}\,\mathbf{I}_s^*) = 62.5\,\text{W}$ y el resistor absorbe $\tfrac{1}{2} \cdot 20 \cdot 2.5^2 = 62.5\,\text{W}$.
La netlist de la caja simula el circuito a 100 rad/s y da el mismo fasor $\mathbf{V}_x$.
