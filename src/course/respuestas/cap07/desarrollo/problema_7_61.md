*Planteo.*
En la figura 7.126, la fuente $i_s$ (flecha hacia arriba), el resistor de 4 Ω y el inductor de 0.5 H están en paralelo; $i$ es la corriente del inductor hacia abajo y $v$ su tensión ($+$ arriba).
La fuente pasa de 5 A a 10 A en $t = 0$: $i_s = 5u(-t) + 10u(t)\,\text{A}$.
Se pide $v$ e $i$.

*Ecuaciones.*
Para $t < 0$, en cd, el inductor es un cortocircuito que toma toda la corriente: $i = 5\,\text{A}$ y $v = 0$.
Para $t > 0$, $i(0^+) = 5\,\text{A}$ porque la corriente del inductor no salta, $i(\infty) = 10\,\text{A}$, y el inductor ve el de 4 Ω:

$$
\tau = \frac{0.5}{4},
\qquad
v = L\,\frac{di}{dt}
$$

*Solución.*

$$
i = 5\,\text{A},\ v = 0\quad (t < 0)
$$

$$
\tau = 0.125\,\text{s},
\qquad
i(t) = 10 - 5e^{-8t}\,\text{A},
\qquad
v(t) = 0.5 \cdot 40e^{-8t} = 20e^{-8t}\,\text{V}\quad (t > 0)
$$

*Verificación.*
LCK en el nodo superior para $t > 0$: $10 = v/4 + i$, de donde $v = 4(10 - i) = 20e^{-8t}\,\text{V}$, el mismo resultado.
En $t = 0^+$, los 5 A adicionales de la fuente pasan todos por el resistor, porque el inductor mantiene sus 5 A: $v(0^+) = 4 \cdot 5 = 20\,\text{V}$.
