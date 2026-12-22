*Planteo.*
A la izquierda, la fuente $V_s$ (con el $+$ arriba) alimenta los resistores $R_1$ y $R_2$ en serie; $I_o$ es la corriente de esa malla, que sale por el $+$ de $V_s$.
A la derecha, la fuente de corriente controlada por corriente $\alpha I_o$, con la flecha hacia abajo, está en paralelo con $R_3$ y $R_4$; $V_o$ es la tensión de ese paralelo, con el $+$ arriba.
Las dos partes comparten sólo el conductor inferior, así que no hay corriente entre ellas: la única relación es el control de la fuente.

*Ecuaciones.*
LTK en la malla izquierda, y LCK en el nodo superior derecho (la fuente saca $\alpha I_o$ de ese nodo, y los resistores deben devolverla):

$$
I_o = \frac{V_s}{R_1 + R_2},
\qquad
V_o = -\alpha I_o \,\frac{R_3 R_4}{R_3 + R_4}
$$

*Solución.*
Al sustituir $I_o$:

$$
\frac{V_o}{V_s} = -\frac{\alpha R_3 R_4}{(R_1 + R_2)(R_3 + R_4)}
$$

Con los cuatro resistores iguales a $R$, el cociente vale $-\alpha R^2/(2R \cdot 2R) = -\alpha/4$, y $|V_o/V_s| = 10$ exige

$$
\alpha = 4 \cdot 10 = 40
$$

*Verificación.*
Con valores numéricos, $R = 1\,\text{k}\Omega$, $V_s = 1\,\text{V}$ y $\alpha = 40$: $I_o = 1/2000 = 0.5\,\text{mA}$, la fuente controlada lleva $40 \cdot 0.5 = 20\,\text{mA}$ hacia abajo, y esa corriente sube por $R_3 \parallel R_4 = 500\,\Omega$, de modo que $V_o = -20\,\text{mA} \cdot 500\,\Omega = -10\,\text{V}$.
Unidades: $\alpha$ es adimensional (relaciona dos corrientes) y la fracción es un cociente de $\Omega^2$ entre $\Omega^2$, como corresponde a una ganancia de tensión.
