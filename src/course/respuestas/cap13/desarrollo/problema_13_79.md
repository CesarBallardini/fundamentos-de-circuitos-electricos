*Planteo.*
En la figura 13.141, la fuente $60\angle 0^\circ\,\text{V}$ ($+$ arriba) fija el conductor izquierdo, nodo $a$, del que salen dos ramas: arriba, la bobina de $j100\,\Omega$ y el resistor de 80 Ω hasta el borne superior $b$ de la fuente $20\angle 90^\circ\,\text{V}$; en medio, la bobina de $j50\,\Omega$ hasta el nodo $c$, y de $c$ el resistor de 40 Ω y el capacitor de $-j20\,\Omega$ hasta $b$.
De $c$ baja la bobina de $j80\,\Omega$ a la línea inferior; las mutuas son $j15\,\Omega$ (100–50), $j10\,\Omega$ (100–80) y $j0$ (50–80).
Los puntos de $j100$ y $j50$ están del lado de $a$, y el de $j80$ arriba, en $c$.
Se piden $\mathbf{I}_1$ e $\mathbf{I}_3$, que salen por el $+$ de cada fuente, e $\mathbf{I}_2$, que recorre la bobina de $j100\,\Omega$ de izquierda a derecha.

*Ecuaciones.*
Sean $\mathbf{I}_A$ la corriente de $j100$ (de $a$ a la derecha, $\mathbf{I}_A = \mathbf{I}_2$), $\mathbf{I}_B$ la de $j50$ (de $a$ a $c$) e $\mathbf{I}_C$ la de $j80$ (de $c$ a tierra): las tres entran por los puntos y las mutuas suman.
Con $\mathbf{V}_x$ la tensión entre la bobina de $j100$ y el resistor de 80 Ω:

$$
\begin{aligned}
60 - \mathbf{V}_x &= j100\,\mathbf{I}_A + j15\,\mathbf{I}_B + j10\,\mathbf{I}_C \\
60 - \mathbf{V}_c &= j15\,\mathbf{I}_A + j50\,\mathbf{I}_B \\
\mathbf{V}_c &= j10\,\mathbf{I}_A + j80\,\mathbf{I}_C \\
\mathbf{I}_A &= \frac{\mathbf{V}_x - j20}{80},
\qquad
\mathbf{I}_B = \mathbf{I}_C + \frac{\mathbf{V}_c - j20}{40 - j20}
\end{aligned}
$$

e $\mathbf{I}_1 = \mathbf{I}_A + \mathbf{I}_B$; $\mathbf{I}_3$ es la suma de las corrientes que llegan a $b$ por las dos ramas, cambiada de signo.

*Solución.*
El sistema da $\mathbf{V}_x = 13.6653\angle -59.9175^\circ\,\text{V}$, $\mathbf{V}_c = 25.2912\angle -58.0350^\circ\,\text{V}$, $\mathbf{I}_B = 0.907484\angle -63.6042^\circ\,\text{A}$, $\mathbf{I}_C = 0.302701\angle -157.131^\circ\,\text{A}$, y la rama de 40 Ω lleva $0.974140\angle -45.5360^\circ\,\text{A}$ hacia $b$:

$$
\mathbf{I}_1 = 0.489062 - j1.21068 = 1.30573\angle -68.0035^\circ\,\text{A},
\qquad
\mathbf{I}_2 = 0.0856211 - j0.397808 = 0.406918\angle -77.8534^\circ\,\text{A}
$$

$$
\mathbf{I}_3 = -0.767968 + j1.09304 = 1.33586\angle 125.092^\circ\,\text{A}
$$

*Verificación.*
Balance de potencia: las fuentes entregan $60\,\mathbf{I}_1^* + j20\,\mathbf{I}_3^* = 51.2046 + j57.2815\,\text{VA}$ (en W y var si los fasores son eficaces).
Los resistores disipan $80 \cdot 0.406918^2 + 40 \cdot 0.974140^2 = 51.2046\,\text{W}$.
La reactiva de las bobinas acopladas, $100|\mathbf{I}_A|^2 + 50|\mathbf{I}_B|^2 + 80|\mathbf{I}_C|^2 + 2 \cdot 15\,\operatorname{Re}(\mathbf{I}_A\mathbf{I}_B^*) + 2 \cdot 10\,\operatorname{Re}(\mathbf{I}_A\mathbf{I}_C^*)$, menos $20 \cdot 0.974140^2$ del capacitor, es $57.2815\,\text{var}$.
La netlist de la caja simula el circuito con $L = 100$, 50 y 80 H y $K = 15/\sqrt{5000}$ y $10/\sqrt{8000}$ a $\omega = 1$ y da las mismas corrientes.
La respuesta impresa en el apéndice G, $\mathbf{I}_3 = 1.336\angle -54.92^\circ\,\text{A}$, es la corriente opuesta a la flecha de la figura; $\mathbf{I}_1$ e $\mathbf{I}_2$ coinciden.
