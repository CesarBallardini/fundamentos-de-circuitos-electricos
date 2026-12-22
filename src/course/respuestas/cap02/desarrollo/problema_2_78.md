*Planteo.*
La fuente $v_s$ alimenta, a través del resistor $R$, el potenciómetro de resistencia total $R$, conectado entre el terminal $+$ de la salida y la línea inferior; $v_o$ es la tensión de salida.
El contacto deslizante divide el potenciómetro en $(1 - \alpha)R$ arriba y $\alpha R$ abajo, con $0 \le \alpha \le 1$, y está unido a la línea inferior.
Se pide $v_o/v_s$ en función de $\alpha$.

*Ecuaciones.*
El conductor del cursor queda en paralelo con la parte $\alpha R$ y la pone en cortocircuito: por ella no circula corriente.
Entre la salida y la línea inferior queda sólo $(1 - \alpha)R$, y el divisor de tensión con el resistor $R$ da

$$
\frac{v_o}{v_s} = \frac{(1 - \alpha)R}{R + (1 - \alpha)R}
$$

*Solución.*
Dividiendo por $R$:

$$
\frac{v_o}{v_s} = \frac{1 - \alpha}{2 - \alpha}
$$

*Verificación.*
Casos límite: con $\alpha = 0$ el cursor está abajo, no anula nada y el divisor de dos resistores $R$ da $1/2$; con $\alpha = 1$ el cursor está arriba, la salida queda en cortocircuito y la relación vale 0.
Un caso intermedio, $\alpha = 0.5$: quedan $R$ y $R/2$, y el divisor da $(R/2)/(3R/2) = 1/3$, lo mismo que $0.5/1.5$.
