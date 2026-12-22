*Planteo.*
Tres fuentes, de 1 V, 2 V y 3 V (todas con el $+$ arriba), tienen cada una un resistor $R$ en serie; los otros extremos de los tres resistores se unen en un nodo $n$, que es el terminal superior de la carga $R_L$.
La línea inferior es la referencia.
Se busca $R$ tal que la potencia máxima que puede recibir $R_L$, $V_{Th}^2/(4R_{Th})$, sea de 3 mW.

*Ecuaciones.*
Sin la carga, la LCK en $n$ da la tensión de circuito abierto (teorema de Millman), y con las fuentes en cortocircuito quedan los tres resistores en paralelo:

$$
\frac{1 - V_{Th}}{R} + \frac{2 - V_{Th}}{R} + \frac{3 - V_{Th}}{R} = 0,
\qquad
R_{Th} = \frac{R}{3}
$$

*Solución.*
$V_{Th} = (1 + 2 + 3)/3 = 2\,\text{V}$, y la condición de potencia es

$$
\frac{V_{Th}^2}{4R_{Th}} = \frac{4}{4R/3} = \frac{3}{R} = 3 \cdot 10^{-3}\,\text{W}
$$

así que

$$
R = 1000\,\Omega = 1\,\text{k}\Omega
$$

*Verificación.*
Con $R = 1\,\text{k}\Omega$ y la carga que recibe la máxima potencia, $R_L = R/3 = 333.33\,\Omega$, la LCK en $n$ es $(6 - 3v_n)/1000 = v_n/333.33$, de donde $v_n = 1\,\text{V}$, la mitad de $V_{Th}$.
La carga absorbe $1^2/333.33 = 3\,\text{mW}$.
