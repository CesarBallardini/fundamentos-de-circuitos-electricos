*Planteo.*
A la izquierda, la fuente de 3 V (con el $+$ arriba) y el resistor de 1 kΩ, con $I_o$ hacia la derecha, llegan a la fuente de tensión dependiente $2V_x$ (con el $+$ arriba), que baja hasta la línea inferior.
A la derecha, la fuente de corriente dependiente $40I_o$ baja desde el terminal $a$ hasta la línea inferior, que es el terminal $b$, y el resistor de 50 Ω, con $V_x$ ($+$ arriba), está en paralelo con ella.
Las dos fuentes dependientes cruzan las mitades: $V_x = v_a$ fija la izquierda e $I_o$ la derecha.

*Ecuaciones.*
La LTK de la izquierda y la LCK en $a$ a circuito abierto:

$$
I_o = \frac{3 - 2V_x}{1000},
\qquad
V_x = -50 \cdot 40I_o = -2000\,I_o
$$

Para $R_{Th}$, con la fuente de 3 V en cortocircuito se inyecta 1 A de prueba en $a$:

$$
I_o = -\frac{2V_x}{1000},
\qquad
V_x = 50\,(1 - 40I_o)
$$

*Solución.*
A circuito abierto, $1000\,I_o = 3 + 4000\,I_o$, así que $I_o = -1\,\text{mA}$ y

$$
V_{Th} = V_x = -2000 \cdot (-10^{-3}) = 2\,\text{V}
$$

Con la fuente de prueba, $V_x = 50 + 4V_x$, así que $V_x = -16.667\,\text{V}$ y

$$
R_{Th} = \frac{V_x}{1\,\text{A}} = -16.667\,\Omega
$$

La resistencia negativa proviene de las fuentes dependientes, que entregan potencia.

*Verificación.*
Con $a$ unido a $b$, $V_x = 0$: la fuente $2V_x$ se anula, $I_o = 3/1000 = 3\,\text{mA}$ y la fuente $40I_o$ lleva $0.12\,\text{A}$ de $a$ hacia $b$, que vuelven por el cortocircuito.
La corriente de $a$ a $b$ por el cortocircuito es $-0.12\,\text{A}$, igual a $V_{Th}/R_{Th} = 2/(-16.667)$.
