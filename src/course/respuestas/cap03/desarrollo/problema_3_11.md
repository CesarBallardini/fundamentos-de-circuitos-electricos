*Planteo.*
Con la línea inferior como referencia, la fuente de 36 V (terminal $+$ arriba) fija el nodo superior izquierdo en 36 V.
La fuente de 12 V de la derecha tiene el terminal $+$ abajo, así que el nodo superior derecho, $T$, está en $v_T = -12\,\text{V}$.
El resistor de 1 Ω une el nodo izquierdo con $V_o$, el de 2 Ω baja de $V_o$ a tierra y el de 4 Ω une $V_o$ con $T$.
La única incógnita es $v_o$; las potencias se obtienen después con $p = v^2/R$.

*Ecuaciones.*
LCK en $V_o$, con las corrientes que salen del nodo:

$$
\frac{v_o - 36}{1} + \frac{v_o}{2} + \frac{v_o + 12}{4} = 0
$$

*Solución.*
Multiplicada por 4, la ecuación queda $7v_o = 144 - 12 = 132$:

$$
v_o = \frac{132}{7} = 18.86\,\text{V}
$$

Con $v_o = 18.857\,\text{V}$, las tensiones de los resistores son $36 - 18.857 = 17.143\,\text{V}$, $18.857\,\text{V}$ y $18.857 + 12 = 30.857\,\text{V}$:

$$
p_{1\,\Omega} = \frac{17.143^2}{1} = 293.9\,\text{W},
\qquad
p_{2\,\Omega} = \frac{18.857^2}{2} = 177.8\,\text{W},
\qquad
p_{4\,\Omega} = \frac{30.857^2}{4} = 238.0\,\text{W}
$$

*Verificación.*
Balance de potencia: la fuente de 36 V entrega $36 \cdot 17.143 = 617.1\,\text{W}$.
Por el resistor de 4 Ω circulan $30.857/4 = 7.714\,\text{A}$ de $V_o$ a $T$, que atraviesan la fuente de 12 V de $-$ a $+$: esa fuente también entrega, $12 \cdot 7.714 = 92.57\,\text{W}$.
Las fuentes entregan $617.1 + 92.57 = 709.7\,\text{W}$ y los resistores absorben $293.9 + 177.8 + 238.0 = 709.7\,\text{W}$.
