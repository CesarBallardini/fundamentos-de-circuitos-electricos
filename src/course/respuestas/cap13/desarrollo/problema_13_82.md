*Planteo.*
En la figura 13.143, la fuente $40\angle 60^\circ\,\text{V}$ ($+$ arriba) fija el nodo $s$, del que salen dos ramas: un resistor de 2 Ω y un capacitor de $-j4\,\Omega$ hasta el borne superior del primario de un transformador ideal 1:2 (puntos arriba, con los $+$ de $\mathbf{V}_1$ y $\mathbf{V}_2$), y por arriba un resistor de 16 Ω y una bobina de $j8\,\Omega$ hasta el nodo $w$.
El borne superior del secundario llega a $w$ por un capacitor de $-j12\,\Omega$, y de $w$ un resistor de 20 Ω va a la fuente $30\angle 0^\circ\,\text{V}$ ($+$ arriba); $\mathbf{I}_o$ sube de $w$ hacia la bobina.
Se piden $\mathbf{V}_1$, $\mathbf{V}_2$ e $\mathbf{I}_o$.

*Ecuaciones.*
Con $n = 2$ y los puntos arriba, $\mathbf{V}_2 = 2\mathbf{V}_1$, y la corriente $\mathbf{I}_p$ que entra por el punto del primario es el doble de la $\mathbf{I}_s$ que sale por el del secundario.
La rama de 16 Ω une los dos lados, así que se resuelve por nodos:

$$
\begin{aligned}
\frac{40\angle 60^\circ - \mathbf{V}_1}{2 - j4} &= 2\,\frac{2\mathbf{V}_1 - \mathbf{V}_w}{-j12} \\
\frac{2\mathbf{V}_1 - \mathbf{V}_w}{-j12} &= \frac{\mathbf{V}_w - 30}{20} + \frac{\mathbf{V}_w - 40\angle 60^\circ}{16 + j8}
\end{aligned}
$$

e $\mathbf{I}_o = (\mathbf{V}_w - 40\angle 60^\circ)/(16 + j8)$.

*Solución.*
El sistema da $\mathbf{V}_w = 15.3672 + j28.1739\,\text{V}$ y

$$
\mathbf{V}_1 = 14.8906 + j20.8367 = 25.6105\angle 54.4492^\circ\,\text{V},
\qquad
\mathbf{V}_2 = 51.2210\angle 54.4492^\circ\,\text{V}
$$

$$
\mathbf{I}_o = -0.393318 - j0.207535 = 0.444714\angle -152.182^\circ\,\text{A}
$$

*Verificación.*
Balance de potencia: la fuente de 40 V entrega $\mathbf{I}_p - \mathbf{I}_o$, con $\mathbf{I}_p = 3.29139\angle 133.124^\circ\,\text{A}$, y la de 30 V la corriente $-(\mathbf{V}_w - 30)/20$; juntas dan $75.2253 - j74.2507\,\text{VA}$ (en W y var si los fasores son eficaces).
Los resistores disipan $2|\mathbf{I}_p|^2 + 16|\mathbf{I}_o|^2 + 20 \cdot 1.58736^2 = 75.2253\,\text{W}$, y $-4|\mathbf{I}_p|^2 - 12|\mathbf{I}_s|^2 + 8|\mathbf{I}_o|^2 = -74.2507\,\text{var}$, con $|\mathbf{I}_s| = 1.64570\,\text{A}$.
El transformador no absorbe potencia: $\mathbf{V}_1\mathbf{I}_p^* = \mathbf{V}_2\mathbf{I}_s^* = 16.5539 - j82.6527\,\text{VA}$.
La netlist de la caja simula el circuito con el subcircuito del ideal y da los mismos valores.
