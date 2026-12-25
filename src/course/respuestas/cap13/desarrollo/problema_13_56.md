*Planteo.*
En la figura 13.121, la fuente $46\angle 0^\circ\,\text{V}$ ($+$ arriba) envía $\mathbf{I}_1$ por el resistor de 2 Ω al borne superior del primario de un transformador ideal 1:2, con los dos puntos arriba.
Los bornes inferiores de los devanados están unidos en un nodo $m$, que llega a la línea inferior por un resistor de 5 Ω.
Del borne superior del secundario, $\mathbf{I}_2$ baja por el resistor de 10 Ω a la línea inferior.
Se pide la potencia que absorbe el resistor de 10 Ω.

*Ecuaciones.*
Con $n = 2$ y los puntos arriba, las tensiones de los devanados (con el $+$ en el punto, desde $m$) cumplen $\mathbf{V}_2 = 2\mathbf{V}_1$; $\mathbf{I}_1$ entra por el punto del primario e $\mathbf{I}_2$ sale por el del secundario, así que $\mathbf{I}_1 = n\mathbf{I}_2 = 2\mathbf{I}_2$.
El resistor de 5 Ω es común a los dos lados (no se puede reflejar) y lleva hacia abajo $\mathbf{I}_1 - \mathbf{I}_2$; la tensión de $m$ es $5\,(\mathbf{I}_1 - \mathbf{I}_2)$.
Las dos mallas:

$$
\begin{aligned}
46 &= 2\,\mathbf{I}_1 + \mathbf{V}_1 + 5\,(\mathbf{I}_1 - \mathbf{I}_2) \\
5\,(\mathbf{I}_1 - \mathbf{I}_2) + \mathbf{V}_2 &= 10\,\mathbf{I}_2
\end{aligned}
$$

*Solución.*
Con $\mathbf{I}_1 = 2\mathbf{I}_2$, el resistor de 5 Ω lleva $\mathbf{I}_2$ y la segunda ecuación da $2\mathbf{V}_1 = 5\,\mathbf{I}_2$, $\mathbf{V}_1 = 2.5\,\mathbf{I}_2$.
En la primera, $46 = (4 + 2.5 + 5)\,\mathbf{I}_2 = 11.5\,\mathbf{I}_2$:

$$
\mathbf{I}_2 = 4\,\text{A},
\qquad
\mathbf{I}_1 = 8\,\text{A},
\qquad
P_{10} = 10 \cdot 4^2 = 160\,\text{W}
$$

La potencia supone el fasor de la fuente eficaz (la figura no lo rotula); con fasor de pico sería la mitad, 80 W.

*Verificación.*
Balance de potencia: la fuente entrega $46 \cdot 8 = 368\,\text{W}$ y los resistores absorben $2 \cdot 8^2 + 5 \cdot 4^2 + 10 \cdot 4^2 = 128 + 80 + 160 = 368\,\text{W}$.
El transformador no absorbe potencia: $\mathbf{V}_1\mathbf{I}_1 = 10 \cdot 8 = 80\,\text{W}$ y $\mathbf{V}_2\mathbf{I}_2 = 20 \cdot 4 = 80\,\text{W}$.
La netlist de la caja simula el circuito y da la misma potencia.
