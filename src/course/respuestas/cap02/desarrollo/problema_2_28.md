*Planteo.*
La fuente de 40 V (con el $+$ arriba) alimenta el resistor de 14 Ω, de tensión $v_1$, en serie con el paralelo de los resistores de 15 Ω (tensión $v_2$) y de 10 Ω (tensión $v_3$).
Las tres tensiones tienen el $+$ del lado de la fuente o arriba; $v_2 = v_3$ porque los dos resistores están en paralelo.
Se reduce el paralelo, se obtiene la corriente de la fuente y se aplica la ley de Ohm.

*Ecuaciones.*

$$
R_p = 15 \parallel 10 = \frac{15 \cdot 10}{15 + 10},
\qquad
i = \frac{40}{14 + R_p},
\qquad
v_1 = 14\,i,
\qquad
v_2 = v_3 = R_p\,i
$$

*Solución.*
$R_p = 150/25 = 6\,\Omega$, $i = 40/20 = 2\,\text{A}$, y

$$
v_1 = 28\,\text{V},
\qquad
v_2 = v_3 = 12\,\text{V}
$$

*Verificación.*
LCK en el nodo superior del paralelo: por el de 15 Ω bajan $12/15 = 0.8\,\text{A}$ y por el de 10 Ω $12/10 = 1.2\,\text{A}$; su suma es la corriente de la fuente, 2 A.
LTK en la malla exterior: $v_1 + v_3 = 28 + 12 = 40\,\text{V}$.
Balance de potencia: la fuente entrega $40 \cdot 2 = 80\,\text{W}$ y los resistores absorben $14 \cdot 2^2 + 12^2/15 + 12^2/10 = 56 + 9.6 + 14.4 = 80\,\text{W}$.
