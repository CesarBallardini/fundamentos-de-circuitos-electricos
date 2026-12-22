*Planteo.*
La fuente de 6 A sube por la izquierda e inyecta su corriente en el conductor superior, que se llama nodo $T$.
De $T$ bajan los dos resistores de 2 Ω en paralelo (1 Ω equivalente) hasta el resistor de 1 Ω, sobre el que está $v_o$ con el $+$ arriba, y a la derecha el resistor de 4 Ω con la fuente de 18 V, con el $+$ arriba.
Por superposición, $v_o$ es la suma de los aportes de cada fuente: la de corriente se abre y la de tensión se pone en cortocircuito cuando están apagadas.

*Ecuaciones.*
Fuente de 6 A sola: la rama de los resistores de 2 Ω y el de 1 Ω suma $1 + 1 = 2\,\Omega$, en paralelo con el de 4 Ω; el divisor de corriente da

$$
i' = 6 \cdot \frac{4}{4 + 2} = 4\,\text{A},
\qquad
v_o' = 1 \cdot i'
$$

Fuente de 18 V sola: con la de corriente abierta queda un único lazo de $4 + 1 + 1 = 6\,\Omega$:

$$
i'' = \frac{18}{6} = 3\,\text{A},
\qquad
v_o'' = 1 \cdot i''
$$

*Solución.*
$v_o' = 4\,\text{V}$ y $v_o'' = 3\,\text{V}$, así que

$$
v_o = v_o' + v_o'' = 7\,\text{V}
$$

*Verificación.*
Por análisis nodal con las dos fuentes, la LCK en $T$ es $6 = (v_T - 18)/4 + v_T/2$, de donde $3 v_T = 42$, $v_T = 14\,\text{V}$ y $v_o = 14/2 = 7\,\text{V}$.
Balance de potencia: por el resistor de 4 Ω sube 1 A desde la fuente de 18 V, que entrega 18 W, y la de 6 A entrega $14 \cdot 6 = 84\,\text{W}$; los resistores absorben $4 \cdot 1^2 + 1 \cdot 7^2 + 1 \cdot 7^2 = 102\,\text{W}$, igual a $84 + 18$.
