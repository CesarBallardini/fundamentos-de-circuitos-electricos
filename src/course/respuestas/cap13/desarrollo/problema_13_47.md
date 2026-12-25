*Planteo.*
En la figura 13.112, la fuente $4\cos 3t\,\text{V}$ ($+$ arriba) llega por el resistor de 1 Ω al nodo $x$; de $x$, el resistor de 2 Ω llega al nodo $p$, borne superior del primario de un transformador ideal 1:4 con los dos puntos arriba.
El borne superior del secundario es el nodo $o$, del que baja el resistor de 5 Ω con $v(t)$ ($+$ arriba); el capacitor de ⅓ F une $x$ con $o$ por arriba, y los dos devanados van a la línea inferior común.
Se pide $v(t)$.

*Ecuaciones.*
A $\omega = 3\,\text{rad/s}$ el capacitor es $1/(j3 \cdot \tfrac{1}{3}) = -j1\,\Omega$; la fuente es $4\angle 0^\circ\,\text{V}$ (pico).
El capacitor une los dos lados del transformador, así que no se puede reflejar: se resuelve por nodos.
Con los puntos arriba, $\mathbf{V}_o = 4\mathbf{V}_p$ y, con $\mathbf{I}_1$ entrando por el punto del primario e $\mathbf{I}_2$ saliendo por el del secundario, $\mathbf{I}_1 = 4\,\mathbf{I}_2$.

$$
\begin{aligned}
4 - \mathbf{V}_x &= \frac{\mathbf{V}_x - \mathbf{V}_p}{2} + j(\mathbf{V}_x - \mathbf{V}_o) \\
\frac{\mathbf{V}_x - \mathbf{V}_p}{2} &= \mathbf{I}_1 \\
\mathbf{I}_2 + j(\mathbf{V}_x - \mathbf{V}_o) &= \frac{\mathbf{V}_o}{5}
\end{aligned}
$$

*Solución.*
El sistema, con $\mathbf{V}_o = 4\mathbf{V}_p$ e $\mathbf{I}_1 = 4\mathbf{I}_2$, da $\mathbf{V}_x = 2.70481 - j0.0196005\,\text{V}$, $\mathbf{V}_p = 0.660924 + j0.0634135\,\text{V}$, $\mathbf{I}_1 = 1.02278\angle -2.32584^\circ\,\text{A}$ y

$$
\mathbf{V} = \mathbf{V}_o = 2.6437 + j0.253654 = 2.65584\angle 5.48056^\circ\,\text{V},
\qquad
v(t) = 2.656\cos(3t + 5.481^\circ)\,\text{V}
$$

*Verificación.*
Balance de potencia (pico): la fuente entrega $\tfrac{1}{2} \cdot 4\,(4 - \mathbf{V}_x)^* = 2.59039 - j0.0392011\,\text{VA}$.
Los resistores disipan $0.838957 + 1.04608 + 0.705348 = 2.59039\,\text{W}$ (1 Ω, 2 Ω y 5 Ω) y el capacitor, con $0.280004\,\text{A}$, absorbe $-0.0392011\,\text{var}$.
El transformador no absorbe potencia: $\mathbf{V}_p\mathbf{I}_1^* = \mathbf{V}_o\mathbf{I}_2^* = 0.672793 + j0.0922378\,\text{VA}$ (sin el $\tfrac{1}{2}$), lo que entra por el primario sale por el secundario.
La netlist de la caja simula el circuito y da el mismo fasor.
La respuesta impresa en el apéndice G, $3.934\cos(3t + 59.93^\circ)\,\text{V}$, no resulta del circuito.
