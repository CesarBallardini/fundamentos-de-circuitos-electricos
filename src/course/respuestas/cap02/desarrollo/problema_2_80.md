*Planteo.*
El amplificador alimenta el altavoz; un altavoz de 10 Ω toma una potencia máxima de 12 W, y se pide la que tomaría uno de 4 Ω.
Como en la nota, el amplificador se modela como una fuente de tensión ideal: su tensión máxima de salida es la misma con los dos altavoces.

*Ecuaciones.*
Con la tensión $v$ de la fuente sobre un altavoz de resistencia $R$:

$$
p = \frac{v^2}{R}
\quad\Rightarrow\quad
v^2 = p_{10}\,R_{10},
\qquad
p_4 = \frac{v^2}{4}
$$

*Solución.*

$$
v^2 = 12 \cdot 10 = 120\,\text{V}^2,
\qquad
p_4 = \frac{120}{4} = 30\,\text{W}
$$

La tensión es $v = \sqrt{120} = 10.954\,\text{V}$.

*Verificación.*
Con la misma tensión, la potencia es inversamente proporcional a la resistencia: $p_4 = 12 \cdot 10/4 = 30\,\text{W}$.
Por corrientes: el de 10 Ω lleva $10.954/10 = 1.0954\,\text{A}$ y absorbe $10.954 \cdot 1.0954 = 12\,\text{W}$; el de 4 Ω lleva $10.954/4 = 2.7386\,\text{A}$ y absorbe $10.954 \cdot 2.7386 = 30\,\text{W}$.
La simulación SPICE de la caja de código, con la fuente de $\sqrt{120}$ V sobre cada altavoz, da los mismos 30 W.
