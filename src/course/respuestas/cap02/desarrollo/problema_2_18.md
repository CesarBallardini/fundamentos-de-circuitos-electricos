*Planteo.*
El circuito es una sola malla: la fuente de 30 V (con el $+$ arriba), el resistor de 3 Ω, la fuente de 10 V (con el $-$ a la izquierda y el $+$ hacia el terminal $a$), el resistor de 5 Ω y la fuente de 8 V (con el $+$ arriba); el terminal $b$ está en el conductor inferior.
La corriente $I$ baja por la fuente de 8 V, es decir, recorre la malla en sentido horario.

*Ecuaciones.*
LTK en sentido horario y tensión $V_{ab}$ por la rama de la derecha:

$$
-30 + 3I - 10 + 5I + 8 = 0,
\qquad
V_{ab} = 5I + 8
$$

*Solución.*

$$
I = \frac{30 + 10 - 8}{3 + 5} = \frac{32}{8} = 4\,\text{A},
\qquad
V_{ab} = 5 \cdot 4 + 8 = 28\,\text{V}
$$

*Verificación.*
Por la rama de la izquierda: $V_{ab} = 30 - 3I + 10 = 30 - 12 + 10 = 28\,\text{V}$.
Balance de potencia: las fuentes de 30 V y de 10 V entregan $(30 + 10) \cdot 4 = 160\,\text{W}$; la de 8 V absorbe $8 \cdot 4 = 32\,\text{W}$ y los resistores $(3 + 5) \cdot 4^2 = 128\,\text{W}$: en total, 160 W.
