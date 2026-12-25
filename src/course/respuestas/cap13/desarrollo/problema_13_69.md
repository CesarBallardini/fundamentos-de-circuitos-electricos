*Planteo.*
En la figura 13.132, la fuente $120\angle 0^\circ\,\text{V}$ eficaces ($+$ arriba) llega por $75\,\Omega$ y $j125\,\Omega$ a la toma de un autotransformador ideal: $N_2 = 600$ vueltas de la toma a la línea común y $N_1 = 600$ vueltas por encima, con un punto en el extremo superior de cada parte.
La carga $\mathbf{Z}_L$ está entre el extremo superior y la línea común.
Se piden la $\mathbf{Z}_L$ que recibe la máxima potencia promedio y esa potencia.

*Ecuaciones.*
Con los puntos en el extremo superior de cada parte, las tensiones de las dos partes se suman: es elevador, con $V_2/V_1 = (N_1 + N_2)/N_2 = 2$.
La carga se ve desde la fuente como $\mathbf{Z}_L/2^2$, y la potencia es máxima cuando esa impedancia es la conjugada de la de la fuente:

$$
\frac{\mathbf{Z}_L}{4} = (75 + j125)^* = 75 - j125,
\qquad
P_{máx} = \frac{120^2}{4 \cdot 75}
$$

*Solución.*

$$
\mathbf{Z}_L = 4\,(75 - j125) = 300 - j500\,\Omega,
\qquad
P_{máx} = \frac{14\,400}{300} = 48\,\text{W}
$$

*Verificación.*
Con esa carga, la impedancia total vista por la fuente es $75 + j125 + 75 - j125 = 150\,\Omega$: la corriente es $120/150 = 0.8\,\text{A}$ y la carga reflejada recibe $0.8^2 \cdot 75 = 48\,\text{W}$.
Del lado de la carga, $I_2 = 0.8/2 = 0.4\,\text{A}$ y $300 \cdot 0.4^2 = 48\,\text{W}$; la parte común lleva $0.8 - 0.4 = 0.4\,\text{A}$, y $600 \cdot 0.4 = 600 \cdot 0.4$ compensa los amperios-vuelta.
La netlist de la caja simula el circuito con $\mathbf{Z}_L = 300 - j500\,\Omega$ y da la misma potencia.
La respuesta impresa en el apéndice G, $(1.2 - j2)\,\text{k}\Omega$ y 5.333 W, corresponde a $N_2 = 200$ vueltas y, para la potencia, a dividir la fuente en lugar de reflejar la impedancia; la potencia máxima no depende de las vueltas.
