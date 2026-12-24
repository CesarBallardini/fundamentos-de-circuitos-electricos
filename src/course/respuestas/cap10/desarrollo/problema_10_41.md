*Planteo.*
En la figura 10.86, la fuente $v_s = 6\cos 2t + 4\operatorname{sen} 4t\,\text{V}$ ($+$ arriba) alimenta el capacitor de 0.25 F en serie con el resistor de 2 Ω, sobre el que se mide $v_o$ ($+$ arriba).
Se pide $v_o$.

*Ecuaciones.*
La fuente es la suma de dos senoides de pulsaciones distintas: por superposición, se calcula la respuesta a cada una con su propio fasor y se suman en el tiempo.
El divisor de tensión entre el capacitor y el resistor da, a la pulsación $\omega$,

$$
\frac{\mathbf{V}_o}{\mathbf{V}_s} = \frac{R}{R + 1/(j\omega C)} = \frac{j\omega RC}{1 + j\omega RC} = \frac{j0.5\,\omega}{1 + j0.5\,\omega}
$$

con $RC = 2 \cdot 0.25 = 0.5\,\text{s}$.
Los fasores de la fuente, con referencia coseno, son $6\angle 0^\circ\,\text{V}$ a $\omega = 2$ y $4\angle -90^\circ\,\text{V}$ a $\omega = 4\,\text{rad/s}$.

*Solución.*
$\omega = 2\,\text{rad/s}$: el cociente vale $j1/(1 + j1) = 0.707107\angle 45^\circ$, y

$$
\mathbf{V}_o' = 6 \cdot 0.707107\angle 45^\circ = 3 + j3 = 4.24264\angle 45^\circ\,\text{V}
$$

$\omega = 4\,\text{rad/s}$: el cociente vale $j2/(1 + j2) = 0.894427\angle 26.5651^\circ$, y

$$
\mathbf{V}_o'' = 4\angle -90^\circ \cdot 0.894427\angle 26.5651^\circ = 1.6 - j3.2 = 3.57771\angle -63.4349^\circ\,\text{V}
$$

$$
v_o(t) = 4.243\cos(2t + 45^\circ) + 3.578\cos(4t - 63.43^\circ)\,\text{V}
$$

El segundo término también se escribe $3.578\operatorname{sen}(4t + 26.57^\circ)\,\text{V}$, porque $\cos(x - 90^\circ) = \operatorname{sen} x$.

*Verificación.*
Balance de potencia media por pulsación: a $\omega = 2$ la corriente es $\mathbf{V}_o'/2 = 1.5 + j1.5\,\text{A}$, la fuente entrega $\tfrac{1}{2} \cdot 6 \cdot 1.5 = 4.5\,\text{W}$ y el resistor disipa $\tfrac{1}{2} \cdot 2 \cdot 2.12132^2 = 4.5\,\text{W}$; a $\omega = 4$, $\mathbf{I} = 0.8 - j1.6\,\text{A}$, la fuente entrega $\tfrac{1}{2}\operatorname{Re}(-j4 \cdot (0.8 + j1.6)) = 3.2\,\text{W}$ y el resistor $\tfrac{1}{2} \cdot 2 \cdot 1.78885^2 = 3.2\,\text{W}$.
La respuesta impresa en el apéndice G tiene el término $3.578\operatorname{sen}(4t + 25.56^\circ)$: un dígito cambiado en el ángulo, que en $\omega = 4$ es $26.57^\circ$; la amplitud es correcta.
La netlist de la caja simula una copia del circuito por pulsación y da los dos fasores.
