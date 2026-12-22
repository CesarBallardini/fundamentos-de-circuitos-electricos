*Planteo.*
La fuente de 4 V alimenta, a través del resistor de 1 Ω, el nodo superior central, del que baja el resistor de 3 Ω y sale el de 4 Ω hacia el resistor de 2 Ω de la derecha; $V_o$ es la tensión del resistor de 2 Ω, con el $+$ arriba.
Se llama $v_b$ a la tensión del nodo central.
Por linealidad se supone $V_o = 1\,\text{V}$, se recorre la red hacia la fuente y se halla la tensión de fuente que haría falta; la respuesta real se obtiene escalando.

*Ecuaciones.*
Con $V_o = 1\,\text{V}$, ley de Ohm y LCK desde la derecha:

$$
\begin{aligned}
i_{4\Omega} &= \frac{V_o}{2} = 0.5\,\text{A}, & v_b &= V_o + 4\, i_{4\Omega} = 1 + 2 = 3\,\text{V} \\
i_{1\Omega} &= \frac{v_b}{3} + i_{4\Omega} = 1 + 0.5 = 1.5\,\text{A}, & V_s &= v_b + 1 \cdot i_{1\Omega} = 3 + 1.5 = 4.5\,\text{V}
\end{aligned}
$$

*Solución.*
Una fuente de 4.5 V produce $V_o = 1\,\text{V}$; la de 4 V produce, por linealidad,

$$
V_o = \frac{4}{4.5} \cdot 1 = \frac{8}{9} = 0.8889\,\text{V}
$$

*Verificación.*
Por reducción serie-paralelo: la rama de 4 Ω y 2 Ω suma 6 Ω, en paralelo con el de 3 Ω da 2 Ω, y con el de 1 Ω la fuente ve 3 Ω.
La fuente entrega $4/3\,\text{A}$, así que $v_b = 4 - 4/3 = 8/3\,\text{V}$, y el divisor de tensión da $V_o = (8/3) \cdot 2/6 = 8/9\,\text{V}$.
Balance de potencia: la fuente entrega $4 \cdot 4/3 = 5.333\,\text{W}$ y los resistores absorben $1 \cdot (4/3)^2 + (8/3)^2/3 + (8/3)^2/6 = 1.778 + 2.370 + 1.185 = 5.333\,\text{W}$.
