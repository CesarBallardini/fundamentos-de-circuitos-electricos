*Planteo.*
En la figura 13.124, la fuente $v_s = 40\cos 1000t\,\text{V}$ ($+$ arriba) envía $\mathbf{I}_1$ por el resistor de 10 Ω al borne superior del primario de un transformador ideal 1:4, con los dos puntos arriba.
Los bornes inferiores de los devanados están unidos en un nodo $m$, que llega a la línea inferior por un resistor de 12 Ω; del borne superior del secundario, $\mathbf{I}_2$ baja por el resistor de 20 Ω.
Se pide la potencia promedio de cada resistor.

*Ecuaciones.*
El circuito es resistivo; la fuente es $40\angle 0^\circ\,\text{V}$ (pico).
Con $n = 4$ y los puntos arriba, $\mathbf{V}_2 = 4\mathbf{V}_1$ (tensiones con el $+$ en el punto, desde $m$) e $\mathbf{I}_1 = 4\mathbf{I}_2$ ($\mathbf{I}_1$ entra por el punto del primario, $\mathbf{I}_2$ sale por el del secundario).
El resistor de 12 Ω es común a los dos lados y lleva hacia abajo $\mathbf{I}_1 - \mathbf{I}_2$:

$$
\begin{aligned}
40 &= 10\,\mathbf{I}_1 + \mathbf{V}_1 + 12\,(\mathbf{I}_1 - \mathbf{I}_2) \\
12\,(\mathbf{I}_1 - \mathbf{I}_2) + \mathbf{V}_2 &= 20\,\mathbf{I}_2
\end{aligned}
$$

*Solución.*
Con $\mathbf{I}_1 = 4\mathbf{I}_2$, el resistor de 12 Ω lleva $3\mathbf{I}_2$; la segunda ecuación da $\mathbf{V}_2 = 20\mathbf{I}_2 - 36\mathbf{I}_2 = -16\mathbf{I}_2$, y $\mathbf{V}_1 = -4\mathbf{I}_2$.
En la primera, $40 = (40 - 4 + 36)\,\mathbf{I}_2 = 72\,\mathbf{I}_2$:

$$
\mathbf{I}_2 = 0.555556\,\text{A},
\qquad
\mathbf{I}_1 = 2.22222\,\text{A},
\qquad
\mathbf{I}_1 - \mathbf{I}_2 = 1.66667\,\text{A}
$$

$$
P_{10} = \tfrac{1}{2} \cdot 10 \cdot 2.22222^2 = 24.6914\,\text{W},
\qquad
P_{12} = \tfrac{1}{2} \cdot 12 \cdot 1.66667^2 = 16.6667\,\text{W},
\qquad
P_{20} = \tfrac{1}{2} \cdot 20 \cdot 0.555556^2 = 3.08642\,\text{W}
$$

*Verificación.*
Balance de potencia: la fuente entrega $\tfrac{1}{2} \cdot 40 \cdot 2.22222 = 44.4444\,\text{W}$, y $24.6914 + 16.6667 + 3.08642 = 44.4444\,\text{W}$.
El transformador no absorbe potencia: $\mathbf{V}_1\mathbf{I}_1 = -4.93827$ y $\mathbf{V}_2\mathbf{I}_2 = -4.93827$ (sin el $\tfrac{1}{2}$), con la potencia pasando del secundario al primario.
La netlist de la caja simula el circuito y da las mismas potencias.
