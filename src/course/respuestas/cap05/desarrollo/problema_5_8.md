*Planteo.*
En la figura 5.47 el amplificador es ideal: no entra corriente por sus entradas y, con la realimentación negativa, $v_n = v_p$.

a) La fuente de 1 mA inyecta su corriente en la entrada inversora, que se une a la salida por 2 kΩ; la entrada no inversora está a tierra.

b) Una fuente de 1 V (con el $+$ arriba) fija la entrada no inversora; de la entrada inversora sale una fuente de 2 V, con el $+$ del lado de la entrada, en serie con un resistor de 10 kΩ hasta la salida, que tiene una carga de 2 kΩ.

*Ecuaciones.*
a) $v_n = v_p = 0$, y la LCK en la entrada inversora obliga a que el miliampere siga entero por el resistor de 2 kΩ, de $n$ hacia la salida:

$$
v_n - v_o = 2\,\text{k}\Omega \cdot 1\,\text{mA}
$$

b) $v_n = v_p = 1\,\text{V}$.
La rama de la fuente de 2 V y el resistor de 10 kΩ termina en la entrada inversora, que no toma corriente, así que por esa rama no circula corriente y el resistor no tiene caída:

$$
v_o = v_n - 2\,\text{V} - 10\,\text{k}\Omega \cdot 0
$$

*Solución.*
a) $v_o = 0 - 2 = -2\,\text{V}$.

b) $v_o = 1 - 2 = -1\,\text{V}$; la carga de 2 kΩ sólo toma de la salida $-1/2\,\text{k}\Omega = -0.5\,\text{mA}$ y no cambia la tensión.

*Verificación.*
Con ganancia de lazo abierto finita $A$, b) da $v_o = A\,(v_p - v_n) = A\,(1 - v_o - 2)$, es decir $v_o = -A/(1 + A)$, que tiende a −1 V cuando $A \to \infty$.
En a), el circuito es un conversor de corriente en tensión: $v_o = -R\,i = -2\,\text{k}\Omega \cdot 1\,\text{mA}$, y con $A$ finita $v_o = -2A/(1 + A)$ V, que tiende a −2 V.
