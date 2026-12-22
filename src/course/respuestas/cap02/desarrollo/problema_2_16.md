*Planteo.*
Las fuentes de 9 V (izquierda) y de 3 V (derecha), las dos con el $+$ arriba, están unidas por arriba con los resistores de 6 Ω y de 2 Ω en serie, y por abajo con un conductor.
$V_o$ es la tensión del punto entre los dos resistores respecto del conductor inferior.
El circuito es una sola malla; se llama $i$ a su corriente, en sentido horario.

*Ecuaciones.*
LTK en sentido horario y tensión de salida por la rama de la izquierda:

$$
-9 + 6i + 2i + 3 = 0,
\qquad
V_o = 9 - 6i
$$

*Solución.*

$$
i = \frac{9 - 3}{6 + 2} = 0.75\,\text{A},
\qquad
V_o = 9 - 6 \cdot 0.75 = 4.5\,\text{V}
$$

*Verificación.*
Por la rama de la derecha: $V_o = 3 + 2i = 3 + 1.5 = 4.5\,\text{V}$, el mismo valor.
Balance de potencia: la fuente de 9 V entrega $9 \cdot 0.75 = 6.75\,\text{W}$; la de 3 V, recorrida de $+$ a $-$, absorbe $3 \cdot 0.75 = 2.25\,\text{W}$, y los resistores $(6 + 2) \cdot 0.75^2 = 4.5\,\text{W}$: en total, 6.75 W.
