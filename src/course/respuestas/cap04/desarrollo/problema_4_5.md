*Planteo.*
La fuente de 15 V alimenta, a través del resistor de 2 Ω, el primer nodo superior, del que baja un resistor de 6 Ω y sale el de 3 Ω hacia el nodo $v_o$.
Del nodo $v_o$ baja otro resistor de 6 Ω y sale una rama serie de 2 Ω y 4 Ω hasta la línea inferior.
Se llama $v_b$ a la tensión del primer nodo superior.
Por linealidad se supone $v_o = 1\,\text{V}$, se recorre la red desde la derecha hasta la fuente y se halla la tensión de fuente que haría falta; la respuesta real se obtiene escalando.

*Ecuaciones.*
Con $v_o = 1\,\text{V}$, ley de Ohm y LCK desde la derecha:

$$
\begin{aligned}
i_{2+4} &= \frac{1}{2 + 4} = \frac{1}{6}\,\text{A}, & i_{3\Omega} &= \frac{v_o}{6} + i_{2+4} = \frac{1}{3}\,\text{A} \\
v_b &= v_o + 3\, i_{3\Omega} = 2\,\text{V}, & i_{2\Omega} &= \frac{v_b}{6} + i_{3\Omega} = \frac{2}{3}\,\text{A} \\
V_s &= v_b + 2\, i_{2\Omega} = 2 + \frac{4}{3} = \frac{10}{3} = 3.333\,\text{V}
\end{aligned}
$$

*Solución.*
Una fuente de 10/3 V produce $v_o = 1\,\text{V}$; la de 15 V produce, por linealidad,

$$
v_o = \frac{15}{10/3} \cdot 1 = 4.5\,\text{V}
$$

*Verificación.*
Por reducción serie-paralelo desde la derecha: $(2 + 4) \parallel 6 = 3\,\Omega$, más 3 Ω da 6 Ω, en paralelo con el primer 6 Ω da 3 Ω, y con el resistor de 2 Ω la fuente ve 5 Ω.
La fuente entrega $15/5 = 3\,\text{A}$, así que $v_b = 15 - 2 \cdot 3 = 9\,\text{V}$; por el resistor de 3 Ω pasan $9/6 = 1.5\,\text{A}$ y $v_o = 9 - 3 \cdot 1.5 = 4.5\,\text{V}$.
Balance de potencia: la fuente entrega $15 \cdot 3 = 45\,\text{W}$ y los resistores absorben $2 \cdot 3^2 + 9^2/6 + 3 \cdot 1.5^2 + 4.5^2/6 + (2 + 4) \cdot 0.75^2 = 18 + 13.5 + 6.75 + 3.375 + 3.375 = 45\,\text{W}$.
