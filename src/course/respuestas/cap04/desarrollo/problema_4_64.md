*Planteo.*
La fuente de tensión dependiente $10i_x$ (con el $+$ arriba) y el resistor de 4 Ω llegan al nodo $m$, del que baja el resistor de 2 Ω con $i_x$ hacia abajo; de $m$ sale el resistor de 1 Ω hacia el terminal $a$.
La línea inferior es el terminal $b$ y la referencia; $i_x = v_m/2$, así que la fuente vale $5v_m$.
No hay fuentes independientes: $V_{Th} = 0$ y $R_{Th}$ se obtiene con 1 A de prueba inyectado en $a$.

*Ecuaciones.*
El amperio de prueba pasa por el resistor de 1 Ω y llega a $m$; la LCK en $m$ y la tensión en $a$ son

$$
1 = i_x + \frac{v_m - 10i_x}{4},
\qquad
v_a = v_m + 1 \cdot 1
$$

*Solución.*
Con $i_x = v_m/2$: $1 = v_m/2 + (v_m - 5v_m)/4 = -v_m/2$, así que $v_m = -2\,\text{V}$, $v_a = -1\,\text{V}$ y

$$
R_{Th} = \frac{v_a}{1\,\text{A}} = -1\,\Omega
$$

$R_{Th}$ es negativa por la fuente dependiente.

*Verificación.*
Balance de potencia con la fuente de prueba: $i_x = -1\,\text{A}$, la fuente dependiente vale $-10\,\text{V}$ y por el resistor de 4 Ω pasan $(-2 + 10)/4 = 2\,\text{A}$ de $m$ hacia la fuente.
Los resistores absorben $1 \cdot 1^2 + 2 \cdot 1^2 + 4 \cdot 2^2 = 19\,\text{W}$; la fuente de prueba entrega $v_a \cdot 1 = -1\,\text{W}$ y la dependiente, que recibe los 2 A por su $+$, absorbe $-10 \cdot 2 = -20\,\text{W}$, es decir, entrega 20 W: $-1 + 20 = 19\,\text{W}$.
