*Planteo.*
El circuito es una sola malla: la fuente de 20 V a la izquierda (con el $+$ arriba), el resistor $R$, cuya tensión es de 10 V con el $+$ a la izquierda, el resistor de 10 Ω y la fuente de 30 V a la derecha, con el $-$ arriba y el $+$ abajo.
La polaridad de la tensión de $R$ indica que la corriente $i$ de la malla circula en sentido horario.
Se obtiene $i$ con la LTK y después $R$ con la ley de Ohm.

*Ecuaciones.*
LTK en sentido horario; la fuente de 30 V se atraviesa de $-$ a $+$:

$$
-20 + 10 + 10\,i - 30 = 0,
\qquad
R = \frac{10\,\text{V}}{i}
$$

*Solución.*

$$
i = \frac{20 - 10 + 30}{10} = 4\,\text{A},
\qquad
R = \frac{10}{4} = 2.5\,\Omega
$$

Las dos fuentes empujan la corriente en el mismo sentido, por eso sus tensiones se suman.

*Verificación.*
Con $R = 2.5\,\Omega$ la malla tiene $12.5\,\Omega$ en total y las fuentes suman 50 V: $i = 50/12.5 = 4\,\text{A}$, y la tensión de $R$ es $2.5 \cdot 4 = 10\,\text{V}$, como indica la figura.
Balance de potencia: las fuentes entregan $(20 + 30) \cdot 4 = 200\,\text{W}$; $R$ absorbe $10 \cdot 4 = 40\,\text{W}$ y el de 10 Ω $10 \cdot 4^2 = 160\,\text{W}$.
