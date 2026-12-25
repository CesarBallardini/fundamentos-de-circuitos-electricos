*Planteo.*
En la figura 13.131, la fuente $20\angle 30^\circ\,\text{V}$ eficaces ($+$ arriba) envía $\mathbf{I}_1$ por una impedancia de $2 - j6\,\Omega$ a la toma de un autotransformador ideal: 80 vueltas de la toma a la línea común y 200 vueltas por encima, con un punto en el extremo superior de cada parte.
Del extremo superior sale $\mathbf{I}_2$ hacia la carga de $10 + j40\,\Omega$, que vuelve a la línea común; por la parte común sube $\mathbf{I}_o$ hacia la toma.
Se piden $\mathbf{I}_1$, $\mathbf{I}_2$, $\mathbf{I}_o$ y la potencia promedio de la carga.

*Ecuaciones.*
Con los puntos en el extremo superior de cada parte, sus tensiones se suman: el autotransformador es elevador, con $V_2/V_1 = (80 + 200)/80 = 3.5$ e $I_1/I_2 = 3.5$.
La carga se ve desde la fuente como $\mathbf{Z}_L/3.5^2$, y la ley de corrientes en la toma da $\mathbf{I}_o$:

$$
\mathbf{I}_1 = \frac{20\angle 30^\circ}{2 - j6 + \mathbf{Z}_L/12.25},
\qquad
\mathbf{I}_2 = \frac{\mathbf{I}_1}{3.5},
\qquad
\mathbf{I}_o = \mathbf{I}_2 - \mathbf{I}_1,
\qquad
P = 10\,|\mathbf{I}_2|^2
$$

*Solución.*
$(10 + j40)/12.25 = 0.816327 + j3.26531\,\Omega$, y la impedancia de entrada es $2.81633 - j2.73469 = 3.92559\angle -44.1575^\circ\,\Omega$:

$$
\mathbf{I}_1 = \frac{20\angle 30^\circ}{3.92559\angle -44.1575^\circ} = 5.09478\angle 74.1575^\circ\,\text{A},
\qquad
\mathbf{I}_2 = 1.45565\angle 74.1575^\circ\,\text{A}
$$

$$
\mathbf{I}_o = -0.993461 - j3.50090 = 3.63913\angle -105.843^\circ\,\text{A},
\qquad
P = 10 \cdot 1.45565^2 = 21.1892\,\text{W}
$$

*Verificación.*
Fuerza magnetomotriz: la parte serie (200 vueltas) lleva $\mathbf{I}_2$ y la común (80 vueltas) $\mathbf{I}_o$; $200 \cdot 1.45565 = 80 \cdot 3.63913 = 291.130$, con las corrientes en oposición.
Balance: la fuente entrega $20\angle 30^\circ\,\mathbf{I}_1^* = 73.1027 - j70.9838\,\text{VA}$; los resistores disipan $2 \cdot 5.09478^2 + 21.1892 = 51.9135 + 21.1892 = 73.1027\,\text{W}$ y la reactiva es $-6 \cdot 5.09478^2 + 40 \cdot 1.45565^2 = -70.9838\,\text{var}$.
La netlist de la caja modela el autotransformador con un ideal entre la parte común y la parte serie y da las mismas corrientes.
