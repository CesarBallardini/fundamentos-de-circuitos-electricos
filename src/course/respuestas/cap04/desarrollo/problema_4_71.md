*Planteo.*
A la izquierda, la fuente de 8 V (con el $+$ arriba), el resistor de 3 kΩ y el de 1 kΩ, con $v_o$ ($+$ arriba), forman un divisor.
A la derecha, la fuente de tensión dependiente $120v_o$, con el $-$ arriba y el $+$ en la línea inferior, alimenta por el resistor de 10 kΩ el terminal $a$, del que baja el resistor de 40 kΩ.
La línea inferior es el terminal $b$ y la referencia.
El resistor que absorbe la máxima potencia es $R_{Th}$, y la potencia vale $V_{Th}^2/(4R_{Th})$.

*Ecuaciones.*

$$
v_o = 8\,\frac{1}{3 + 1},
\qquad
v_q = -120v_o
$$

donde $v_q$ es la tensión del extremo superior de la fuente dependiente.
El divisor de 10 kΩ y 40 kΩ da $V_{Th}$; con $v_o = 0$ (fuente de 8 V apagada) la fuente dependiente es un cortocircuito y desde $a$-$b$ se ven los dos resistores en paralelo:

$$
V_{Th} = v_q\,\frac{40}{10 + 40},
\qquad
R_{Th} = 10 \parallel 40
$$

*Solución.*
$v_o = 2\,\text{V}$, $v_q = -240\,\text{V}$ y

$$
V_{Th} = -192\,\text{V},
\qquad
R = R_{Th} = 8\,\text{k}\Omega,
\qquad
p_{\text{máx}} = \frac{192^2}{4 \cdot 8000} = 1.152\,\text{W}
$$

*Verificación.*
Con 8 kΩ conectados entre $a$ y $b$, el resistor de 40 kΩ queda en paralelo con ellos ($40 \parallel 8 = 6.6667\,\text{k}\Omega$) y el divisor da $v_a = -240 \cdot 6.6667/16.6667 = -96\,\text{V}$, la mitad de $V_{Th}$.
La carga absorbe $96^2/8000 = 1.152\,\text{W}$.
