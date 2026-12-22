*Planteo.*
La fuente de 12 V (con el $+$ arriba) alimenta el nodo $m$ a través del resistor variable $R$; de $m$ bajan el resistor de 10 Ω en serie con la fuente de 8 V (con el $+$ arriba) y el resistor de 20 Ω.
$R$ está del lado de la fuente, no de la carga, así que la condición $R = R_{Th}$ no se aplica: se escribe la corriente del resistor de 10 Ω en función de $R$ y se busca su módulo máximo.

*Ecuaciones.*
Lo que ve la rama de 10 Ω y 8 V es el equivalente de Thevenin de la fuente de 12 V con $R$ y el resistor de 20 Ω:

$$
V_{Th} = \frac{12 \cdot 20}{R + 20},
\qquad
R_{Th} = \frac{20R}{R + 20}
$$

y la corriente que baja por el resistor de 10 Ω es

$$
i = \frac{V_{Th} - 8}{R_{Th} + 10} = \frac{80 - 8R}{30R + 200}
$$

*Solución.*
La derivada es

$$
\frac{di}{dR} = \frac{-8(30R + 200) - 30(80 - 8R)}{(30R + 200)^2} = \frac{-4000}{(30R + 200)^2} < 0
$$

así que $i$ decrece con $R$: vale 0.4 A en $R = 0$, se anula en $R = 10\,\Omega$ y tiende a $-8/30 = -0.2667\,\text{A}$ cuando $R \to \infty$.
El módulo máximo es el de $R = 0$:

$$
R = 0,
\qquad
p_{\text{máx}} = 10 \cdot 0.4^2 = 1.6\,\text{W}
$$

$R$ es la resistencia interna de la fuente, no la carga: la potencia en la carga es máxima con la menor resistencia de fuente posible.

*Verificación.*
Con $R = 0$, $v_m = 12\,\text{V}$ directamente y por el resistor de 10 Ω bajan $(12 - 8)/10 = 0.4\,\text{A}$.
Con $R = 20\,\Omega$ (el valor de la condición $R = R_{Th}$ mal aplicada), la LCK en $m$, $(12 - v_m)/20 = (v_m - 8)/10 + v_m/20$, da $v_m = 7\,\text{V}$, $i = -0.1\,\text{A}$ y sólo 0.1 W; con $R \to \infty$, $v_m = 8 \cdot 20/30$ y la potencia tiende a $10 \cdot 0.2667^2 = 0.711\,\text{W}$.
