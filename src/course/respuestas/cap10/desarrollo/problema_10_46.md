*Planteo.*
En la figura 10.91, la fuente $12\cos 3t\,\text{V}$ ($+$ arriba) llega al nodo $A$ por el resistor de 6 Ω.
De $A$ bajan el capacitor de $\tfrac{1}{12}\,\text{F}$, con $v_o$ ($+$ arriba), y la fuente $4\operatorname{sen} 2t\,\text{A}$, cuya flecha sube hacia $A$; de $A$ sale el inductor de 2 H hasta la fuente de 10 V de continua ($+$ arriba).
Se pide $v_o(t)$ por superposición.

*Ecuaciones.*
Hay tres pulsaciones (0, 3 y 2 rad/s): cada fuente se resuelve con las otras anuladas (las de tensión en corto, la de corriente abierta) y las respuestas se suman en el tiempo.
Continua: el capacitor es un circuito abierto y el inductor un corto, así que $A$ queda unido al $+$ de la fuente de 10 V:

$$
v_o' = 10\,\text{V}
$$

$\omega = 3\,\text{rad/s}$: el capacitor vale $1/(j3/12) = -j4\,\Omega$ y el inductor $j6\,\Omega$ (a la referencia, porque la fuente de 10 V está en corto); la LCK en $A$ es

$$
\frac{12 - \mathbf{V}_o''}{6} = \frac{\mathbf{V}_o''}{-j4} + \frac{\mathbf{V}_o''}{j6}
$$

$\omega = 2\,\text{rad/s}$: el capacitor vale $-j6\,\Omega$, el inductor $j4\,\Omega$ y la fuente $4\angle -90^\circ\,\text{A}$, que inyecta su corriente en los tres elementos en paralelo:

$$
\mathbf{V}_o''' = 4\angle -90^\circ\,(6 \parallel -j6 \parallel j4)
$$

*Solución.*
$\omega = 3$: la admitancia de $A$ es $1/6 + j0.25 - j0.166667 = 0.166667 + j0.0833333\,\text{S}$, y

$$
\mathbf{V}_o'' = \frac{2}{0.166667 + j0.0833333} = 9.6 - j4.8 = 10.7331\angle -26.5651^\circ\,\text{V}
$$

$\omega = 2$: la admitancia del paralelo es $1/6 + j1/6 - j0.25 = 0.166667 - j0.0833333\,\text{S}$, su impedancia $4.8 + j2.4\,\Omega$, y

$$
\mathbf{V}_o''' = -j4\,(4.8 + j2.4) = 9.6 - j19.2 = 21.4663\angle -63.4349^\circ\,\text{V}
$$

$$
v_o(t) = 10 + 10.73\cos(3t - 26.57^\circ) + 21.47\cos(2t - 63.43^\circ)\,\text{V}
$$

*Verificación.*
Balance de potencia media por pulsación: a 3 rad/s la corriente del resistor es $(12 - \mathbf{V}_o'')/6 = 0.4 + j0.8\,\text{A}$, la fuente entrega $\tfrac{1}{2} \cdot 12 \cdot 0.4 = 2.4\,\text{W}$ y el resistor disipa $\tfrac{1}{2} \cdot 6 \cdot 0.894427^2 = 2.4\,\text{W}$; a 2 rad/s la fuente de corriente entrega $\tfrac{1}{2}\operatorname{Re}(\mathbf{V}_o'''(-j4)^*) = 38.4\,\text{W}$ y el resistor disipa $\tfrac{1}{2} \cdot 21.4663^2/6 = 38.4\,\text{W}$.
En continua, el resistor de 6 Ω lleva $10/6\,\text{A}$ desde la fuente de 10 V, a través del inductor, hacia la fuente de 12 V en corto.
La netlist de la caja simula una copia del circuito por pulsación y da 10 V y los dos fasores.
