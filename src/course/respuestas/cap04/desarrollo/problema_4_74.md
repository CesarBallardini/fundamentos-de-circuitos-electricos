*Planteo.*
El puente tiene la fuente $v_s$ con el $+$ unido al vértice superior $T$ y el $-$ unido al inferior $B$, que se toma como referencia.
$R_1$ va de $T$ al vértice izquierdo $L$, $R_2$ de $L$ a $B$, $R_3$ de $T$ al vértice derecho $N$ y $R_4$ de $N$ a $B$; la carga $R_L$ une $L$ y $N$.
La carga recibe la máxima potencia cuando $R_L = R_{Th}$, con el equivalente de Thevenin entre $L$ y $N$.

*Ecuaciones.*
Sin la carga, cada lado del puente es un divisor de $v_s$:

$$
v_L = v_s\,\frac{R_2}{R_1 + R_2},
\qquad
v_N = v_s\,\frac{R_4}{R_3 + R_4}
$$

Con $v_s$ en cortocircuito, $T$ y $B$ quedan unidos, $R_1$ queda en paralelo con $R_2$ y $R_3$ con $R_4$, y los dos paralelos quedan en serie entre $L$ y $N$.

*Solución.*

$$
R_L = R_{Th} = \frac{R_1R_2}{R_1 + R_2} + \frac{R_3R_4}{R_3 + R_4}
$$

$$
V_{Th} = v_L - v_N = v_s\left(\frac{R_2}{R_1 + R_2} - \frac{R_4}{R_3 + R_4}\right),
\qquad
p_{\text{máx}} = \frac{V_{Th}^2}{4R_L}
$$

*Verificación.*
El puente del problema 4.73 tiene la misma forma, con $v_s = 60\,\text{V}$, $R_1 = 10\,\Omega$, $R_2 = 20\,\Omega$, $R_3 = 25\,\Omega$ y $R_4 = 5\,\Omega$: las fórmulas dan $V_{Th} = 60(2/3 - 1/6) = 30\,\text{V}$ y $R_L = 6.6667 + 4.1667 = 10.8333\,\Omega$, los valores hallados allí por otro camino.
Caso límite: con el puente equilibrado, $R_1R_4 = R_2R_3$, los dos cocientes son iguales, $V_{Th} = 0$ y la carga no recibe potencia, como corresponde a un puente en equilibrio.
