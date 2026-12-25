*Planteo.*
En la figura 13.133, la fuente $120\angle 0^\circ\,\text{V}$ eficaces ($+$ arriba) llega por $30 + j12\,\Omega$ al extremo superior de un autotransformador ideal: 1000 vueltas por encima de la toma y 200 vueltas de la toma a la línea común, con un punto en el extremo superior de cada parte.
La carga de $20 - j40\,\Omega$ está entre la toma y la línea común.
Se pide la potencia promedio de la carga.

*Ecuaciones.*
Los puntos indican que las tensiones de las dos partes se suman; la fuente ve el devanado completo (1200 vueltas) y la carga, las 200 de la parte común: es reductor, con $V_2/V_1 = 200/1200 = 1/6$ e $I_2 = 6I_1$.
La carga se ve desde la fuente multiplicada por $6^2 = 36$:

$$
\mathbf{I}_1 = \frac{120}{30 + j12 + 36\,(20 - j40)},
\qquad
\mathbf{I}_2 = 6\,\mathbf{I}_1,
\qquad
P = 20\,|\mathbf{I}_2|^2
$$

*Solución.*
La reflejada es $720 - j1440\,\Omega$ y la impedancia total, $750 - j1428 = 1612.97\angle -62.2911^\circ\,\Omega$:

$$
\mathbf{I}_1 = 0.0743968\angle 62.2911^\circ\,\text{A},
\qquad
\mathbf{I}_2 = 0.446381\angle 62.2911^\circ\,\text{A},
\qquad
P = 20 \cdot 0.446381^2 = 3.98511\,\text{W}
$$

*Verificación.*
Balance: la fuente entrega $120\,\mathbf{I}_1^* = 4.15116 - j7.90380\,\text{VA}$; los resistores disipan $30 \cdot 0.0743968^2 + 3.98511 = 0.166046 + 3.98511 = 4.15116\,\text{W}$ y la reactiva es $12 \cdot 0.0743968^2 - 40 \cdot 0.446381^2 = -7.90380\,\text{var}$.
Fuerza magnetomotriz: la parte serie (1000 vueltas) lleva $I_1$ y la común (200 vueltas) $I_2 - I_1 = 0.371984\,\text{A}$; $1000 \cdot 0.0743968 = 200 \cdot 0.371984 = 74.3968$.
La netlist de la caja modela el autotransformador con un ideal entre la parte común y la parte serie y da la misma potencia.
