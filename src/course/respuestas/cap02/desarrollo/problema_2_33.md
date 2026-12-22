*Planteo.*
Los elementos están dados por su conductancia.
La fuente de 9 A inyecta corriente en el nodo izquierdo, del que bajan la conductancia de 1 S (tensión $v$, con el $+$ arriba) y sale la de 4 S (corriente $i$) hacia el nodo central.
Del nodo central bajan la de 2 S y la rama de 6 S en serie con 3 S.
Con conductancias, las de un paralelo se suman y dos en serie se combinan como $G_1 G_2/(G_1 + G_2)$.

*Ecuaciones.*

$$
G_B = 2 + \frac{6 \cdot 3}{6 + 3},
\qquad
G_\text{rama} = \frac{4\,G_B}{4 + G_B},
\qquad
v = \frac{9}{1 + G_\text{rama}},
\qquad
i = G_\text{rama}\,v
$$

*Solución.*
$G_B = 2 + 2 = 4\,\text{S}$ y $G_\text{rama} = 16/8 = 2\,\text{S}$, así que

$$
v = \frac{9}{3} = 3\,\text{V},
\qquad
i = 2 \cdot 3 = 6\,\text{A}
$$

*Verificación.*
LCK en el nodo izquierdo: por la de 1 S bajan $1 \cdot 3 = 3\,\text{A}$, y $3 + 6 = 9\,\text{A}$.
El nodo central queda a $v - i/4 = 3 - 1.5 = 1.5\,\text{V}$; por la de 2 S bajan $3\,\text{A}$ y por la rama de 6 S y 3 S, de 2 S equivalentes, otros 3 A: suman los 6 A de $i$.
Balance de potencia, con $p = G v^2$: la fuente entrega $9 \cdot 3 = 27\,\text{W}$; las conductancias absorben $1 \cdot 3^2 + 4 \cdot 1.5^2 + 2 \cdot 1.5^2 + 6 \cdot 0.5^2 + 3 \cdot 1^2 = 9 + 9 + 4.5 + 1.5 + 3 = 27\,\text{W}$ (la de 6 S tiene $3/6 = 0.5\,\text{V}$ y la de 3 S, $3/3 = 1\,\text{V}$).
