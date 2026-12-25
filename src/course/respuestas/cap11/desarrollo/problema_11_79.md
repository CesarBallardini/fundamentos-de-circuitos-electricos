*Planteo.*
En la figura 11.94, la fuente $10\cos 100t\,\text{V}$ ($+$ arriba) alimenta, por el resistor de 40 Ω, la bobina de corriente del wattímetro, que entra por su marca $\pm$ y sale al nodo $c$; la bobina de tensión mide $c$ respecto de la referencia, con su $\pm$ en $c$.
En $c$ se unen el resistor de 20 Ω (con $i_o$ de $c$ hacia $d$), el inductor de 10 mH, que también llega a $d$, y la fuente de corriente controlada $2i_o$, que baja de $c$ a la referencia (su línea vertical cruza en recto la del inductor: es un nodo); de $d$ baja el capacitor de 500 µF.
Se pide la lectura, $P = \operatorname{Re}(\mathbf{V}_c\mathbf{I}^*)$, con $\mathbf{I}$ la corriente de $b$ a $c$; con fasores eficaces, $\mathbf{V}_s = 10/\sqrt{2} = 7.07107\angle 0^\circ\,\text{V}$.

*Ecuaciones.*
A $\omega = 100\,\text{rad/s}$: $j\omega L = j1\,\Omega$ y $1/(j\omega C) = -j20\,\Omega$.
Con $\mathbf{I}_o = (\mathbf{V}_c - \mathbf{V}_d)/20$, la LCK en $c$ y en $d$:

$$
\begin{aligned}
\frac{\mathbf{V}_c - \mathbf{V}_s}{40} + \frac{3(\mathbf{V}_c - \mathbf{V}_d)}{20} + \frac{\mathbf{V}_c - \mathbf{V}_d}{j1} &= 0 \\
\frac{\mathbf{V}_d - \mathbf{V}_c}{20} + \frac{\mathbf{V}_d - \mathbf{V}_c}{j1} + \frac{\mathbf{V}_d}{-j20} &= 0
\end{aligned}
$$

El factor 3 junta la corriente $\mathbf{I}_o$ del resistor y la $2\mathbf{I}_o$ de la fuente controlada, que salen de $c$.
En forma matricial:

$$
\begin{bmatrix} 0.175 - j1 & -0.15 + j1 \\ -0.05 + j1 & 0.05 - j0.95 \end{bmatrix}
\begin{bmatrix} \mathbf{V}_c \\ \mathbf{V}_d \end{bmatrix}
=
\begin{bmatrix} 0.176777 \\ 0 \end{bmatrix}
$$

*Solución.*

$$
\mathbf{V}_c = 3.1279\angle -69.3948^\circ\,\text{V},
\qquad
\mathbf{V}_d = 3.29209\angle -69.5452^\circ\,\text{V},
\qquad
\mathbf{I} = \frac{\mathbf{V}_s - \mathbf{V}_c}{40} = 0.166238\angle 26.1232^\circ\,\text{A}
$$

$$
P = \operatorname{Re}(\mathbf{V}_c\mathbf{I}^*) = 3.1279 \cdot 0.166238\cos(-95.518^\circ) = -0.05\,\text{W} = -50\,\text{mW}
$$

La lectura es negativa: con las marcas de la figura, la potencia va de la red de la derecha hacia la fuente.

*Verificación.*
Balance de potencia activa a la derecha del wattímetro: $\mathbf{I}_o = 0.00821995\angle 107.592^\circ\,\text{A}$, y el resistor de 20 Ω absorbe $0.00821995^2 \cdot 20 = 1.35135\,\text{mW}$; la fuente controlada absorbe $\operatorname{Re}[\mathbf{V}_c(2\mathbf{I}_o)^*] = -51.3514\,\text{mW}$, es decir, entrega 51.3514 mW.
La suma, $-50\,\text{mW}$, es la lectura.
A la izquierda, la fuente entrega $\operatorname{Re}(\mathbf{V}_s\mathbf{I}^*) = 1.05541\,\text{W}$ y el resistor de 40 Ω disipa $0.166238^2 \cdot 40 = 1.10541\,\text{W}$: los 50 mW que faltan llegan por el wattímetro.
La netlist de la caja simula el circuito y da la misma lectura.
El apéndice G imprime 50 mW; con las marcas $\pm$ de la figura corresponde $-50\,\text{mW}$: falta el signo.
