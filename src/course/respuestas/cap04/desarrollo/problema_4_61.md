*Planteo.*
La fuente de 12 V de la izquierda (con el $+$ arriba) y el resistor de 2 Ω bajan desde el nodo superior izquierdo $T$ hasta la línea inferior, que es el terminal $b$ y la referencia.
De $T$ sale el resistor de 2 Ω hacia el terminal $a$; de $T$ y de $a$ bajan dos resistores de 6 Ω hasta el nodo central $M$, del que baja un tercer resistor de 6 Ω y la fuente de 12 V del centro, con el $+$ abajo.
De $a$ bajan la fuente de 12 V de la derecha (con el $+$ arriba) y un resistor de 2 Ω.

*Ecuaciones.*
La fuente del centro, con el $+$ en la línea inferior, deja el extremo inferior de su resistor de 6 Ω a $-12\,\text{V}$.
A circuito abierto, la LCK en $T$, $a$ y $M$ es

$$
\frac{v_T - 12}{2} + \frac{v_T - v_a}{2} + \frac{v_T - v_M}{6} = 0,
\qquad
\frac{v_a - 12}{2} + \frac{v_a - v_T}{2} + \frac{v_a - v_M}{6} = 0,
\qquad
\frac{v_M - v_T}{6} + \frac{v_M - v_a}{6} + \frac{v_M + 12}{6} = 0
$$

Para $R_{Th}$, con las tres fuentes en cortocircuito se inyecta 1 A de prueba en $a$; las mismas ecuaciones quedan sin los 12 V y con 1 A en la de $a$.

*Solución.*
Las ecuaciones de $T$ y $a$ son simétricas, así que $v_T = v_a = v$.
La de $M$ da $3v_M - 2v + 12 = 0$, es decir $v_M = (2v - 12)/3$; en la de $T$, multiplicada por 6, $3(v - 12) + v - v_M = 0$, que lleva a $10v = 96$:

$$
V_{Th} = v_a = 9.6\,\text{V},
\qquad
v_M = 2.4\,\text{V}
$$

Con la fuente de prueba, el sistema da $v_T = 0.6\,\text{V}$, $v_M = 0.6\,\text{V}$ y $v_a = 1.2\,\text{V}$:

$$
R_{Th} = R_N = 1.2\,\Omega,
\qquad
I_N = \frac{9.6}{1.2} = 8\,\text{A}
$$

*Verificación.*
Con $a$ unido a $b$, la LCK en $T$ y $M$ da $v_T = 4.8\,\text{V}$ y $v_M = -2.4\,\text{V}$.
Al cortocircuito llegan, por el resistor de 2 Ω de arriba, $4.8/2 = 2.4\,\text{A}$; por el de 6 Ω de la derecha, $-2.4/6 = -0.4\,\text{A}$; y por la rama de la derecha, cuyo resistor queda a $-12\,\text{V}$, $12/2 = 6\,\text{A}$.
La suma, $2.4 - 0.4 + 6 = 8\,\text{A}$, es $I_N$.
