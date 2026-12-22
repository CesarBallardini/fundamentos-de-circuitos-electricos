*Planteo.*
La fuente de 9 A inyecta su corriente en el nodo superior derecho, del que baja el resistor de 4 Ω y sale el de 2 Ω hacia el nodo superior central.
Del nodo central baja el resistor de 6 Ω, con $i_o$ hacia abajo, y sale el de 3 Ω, que por el conductor de la izquierda llega a la línea inferior: el de 3 Ω queda en paralelo con el de 6 Ω.
Se llaman $v_a$ y $v_b$ a las tensiones del nodo central y del derecho.
Por linealidad se supone $i_o = 1\,\text{A}$, se recorre la red hacia la fuente y se halla la corriente de fuente que haría falta; la respuesta real se obtiene escalando.

*Ecuaciones.*
Con $i_o = 1\,\text{A}$, ley de Ohm y LCK desde el resistor de 6 Ω hacia la fuente:

$$
\begin{aligned}
v_a &= 6 \cdot 1 = 6\,\text{V}, & i_{2\Omega} &= i_o + \frac{v_a}{3} = 1 + 2 = 3\,\text{A} \\
v_b &= v_a + 2\, i_{2\Omega} = 6 + 6 = 12\,\text{V}, & I_s &= i_{2\Omega} + \frac{v_b}{4} = 3 + 3 = 6\,\text{A}
\end{aligned}
$$

*Solución.*
Una fuente de 6 A produce $i_o = 1\,\text{A}$; la de 9 A produce, por linealidad,

$$
i_o = \frac{9}{6} \cdot 1 = 1.5\,\text{A}
$$

*Verificación.*
Por reducción serie-paralelo: $6 \parallel 3 = 2\,\Omega$, más el resistor de 2 Ω da 4 Ω, en paralelo con el de 4 Ω.
Las dos ramas del nodo derecho valen 4 Ω, así que cada una lleva 4.5 A; en el nodo central el divisor de corriente da $i_o = 4.5 \cdot 3/(3 + 6) = 1.5\,\text{A}$.
Balance de potencia: $v_b = 9 \cdot 2 = 18\,\text{V}$ y $v_a = 18 - 2 \cdot 4.5 = 9\,\text{V}$; la fuente entrega $18 \cdot 9 = 162\,\text{W}$ y los resistores absorben $18^2/4 + 2 \cdot 4.5^2 + 9^2/6 + 9^2/3 = 81 + 40.5 + 13.5 + 27 = 162\,\text{W}$.
