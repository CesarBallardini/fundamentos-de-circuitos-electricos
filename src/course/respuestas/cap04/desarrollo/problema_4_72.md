*Planteo.*
La fuente de 4 A sube hasta el nodo $L$, del que baja el resistor de 2 Ω hasta la línea inferior izquierda, que se toma como referencia.
De $L$ sale el resistor de 4 Ω hasta el nodo $m$, y de $m$ al terminal $a$ va el resistor de 6 Ω con la fuente de 2 A en paralelo, que lleva su corriente de $m$ a $a$.
Por abajo, la fuente de 20 V tiene el $+$ en la referencia y el $-$ en el terminal $b$, así que $v_b = -20\,\text{V}$; la carga $R_L$ va de $a$ a $b$.

*Ecuaciones.*
a) A circuito abierto, la corriente de la fuente de 2 A vuelve de $a$ a $m$ por el resistor de 6 Ω, y por el de 4 Ω no circula corriente: los 4 A bajan por el de 2 Ω.

$$
v_L = v_m = 4 \cdot 2,
\qquad
v_a = v_m + 2 \cdot 6,
\qquad
V_{Th} = v_a - v_b
$$

Con las fuentes apagadas, los tres resistores quedan en serie entre $a$ y $b$:

$$
R_{Th} = 2 + 4 + 6
$$

b), c) y d) usan el equivalente: $i = V_{Th}/(R_{Th} + R_L)$, $R_L = R_{Th}$ y $p_{\text{máx}} = V_{Th}^2/(4R_{Th})$.

*Solución.*
a) $v_m = 8\,\text{V}$, $v_a = 20\,\text{V}$ y

$$
V_{Th} = 20 + 20 = 40\,\text{V},
\qquad
R_{Th} = 12\,\Omega
$$

b) $i = 40/(12 + 8) = 2\,\text{A}$.
c) $R_L = 12\,\Omega$.
d) $p_{\text{máx}} = 40^2/48 = 33.333\,\text{W}$.

*Verificación.*
Análisis nodal con $R_L = 8\,\Omega$ conectado, en $L$, $m$ y $a$:

$$
4 = \frac{v_L}{2} + \frac{v_L - v_m}{4},
\qquad
\frac{v_L - v_m}{4} = 2 + \frac{v_m - v_a}{6},
\qquad
2 + \frac{v_m - v_a}{6} = \frac{v_a + 20}{8}
$$

da $v_L = 4\,\text{V}$ y $v_m = v_a = -4\,\text{V}$; por $R_L$ circulan $(-4 + 20)/8 = 2\,\text{A}$, como en b).
