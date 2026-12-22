*Planteo.*
El circuito es una sola malla: la fuente de 15 V (con el $+$ arriba), el resistor de 1 Ω, la fuente de tensión controlada $2V_x$ (con el $+$ a la izquierda), el resistor de 5 Ω, cuya tensión es $V_x$ (con el $+$ arriba), y el resistor de 2 Ω en el conductor inferior.
Se llama $i$ a la corriente de la malla en sentido horario; baja por el resistor de 5 Ω, así que $V_x = 5i$.

*Ecuaciones.*
LTK en sentido horario; la fuente controlada se atraviesa de $+$ a $-$:

$$
-15 + 1\,i + 2V_x + 5i + 2i = 0,
\qquad
V_x = 5i
$$

*Solución.*
Al sustituir $V_x$, la ecuación queda $-15 + i + 10i + 5i + 2i = 0$, es decir $18i = 15$:

$$
i = \frac{15}{18} = 0.83333\,\text{A},
\qquad
V_x = 5 \cdot 0.83333 = 4.167\,\text{V}
$$

*Verificación.*
Balance de potencia: la fuente de 15 V entrega $15 \cdot 0.83333 = 12.5\,\text{W}$; los tres resistores absorben $(1 + 5 + 2) \cdot 0.83333^2 = 5.5556\,\text{W}$ y la fuente controlada, que vale $2V_x = 8.3333\,\text{V}$ y en la que $i$ entra por el $+$, absorbe $8.3333 \cdot 0.83333 = 6.9444\,\text{W}$: en total, 12.5 W.
