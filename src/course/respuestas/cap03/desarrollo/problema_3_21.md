*Planteo.*
La referencia es la línea inferior.
La fuente de 3 mA inyecta corriente en $v_1$; de $v_2$ baja el resistor de 1 kΩ, cuya tensión es $v_o = v_2$.
Entre $v_1$ y $v_2$ hay dos ramas: el resistor de 4 kΩ por arriba, y el de 2 kΩ en serie con la fuente dependiente $3v_o$, con el terminal $+$ del lado de $v_2$.
Se llama $X$ al nodo entre el resistor de 2 kΩ y la fuente dependiente, así que $v_X = v_2 - 3v_o$.
Se trabaja en kΩ, mA y V.

*Ecuaciones.*
A la línea inferior sólo llegan la fuente de 3 mA y el resistor de 1 kΩ, así que la LCK en esa línea dice que los 3 mA de la fuente bajan todos por ese resistor (primera ecuación).
La segunda es la LCK en $v_1$, y la tercera, la restricción de la fuente dependiente con $v_o = v_2$:

$$
\frac{v_2}{1} = 3,
\qquad
\frac{v_1 - v_2}{4} + \frac{v_1 - v_X}{2} = 3,
\qquad
v_X = v_2 - 3v_2
$$

*Solución.*
La primera ecuación da $v_2 = v_o = 3\,\text{V}$, así que la fuente dependiente vale 9 V y $v_X = 3 - 9 = -6\,\text{V}$.
La LCK en $v_1$, multiplicada por 4, queda $(v_1 - 3) + 2(v_1 + 6) = 12$, es decir $3v_1 = 3$:

$$
v_1 = 1\,\text{V},
\qquad
v_2 = 3\,\text{V}
$$

*Verificación.*
Por el resistor de 2 kΩ pasan $(1 + 6)/2 = 3.5\,\text{mA}$ de $v_1$ a $X$, y por el de 4 kΩ, $(1 - 3)/4 = -0.5\,\text{mA}$, es decir 0.5 mA de $v_2$ a $v_1$.
En $v_2$ llegan los 3.5 mA de la fuente dependiente y salen 0.5 mA hacia $v_1$ y $3/1 = 3\,\text{mA}$ por el resistor de 1 kΩ.
Balance de potencia: la fuente de 3 mA entrega $1 \cdot 3 = 3\,\text{mW}$ y la dependiente, recorrida de $-$ a $+$ por 3.5 mA, entrega $9 \cdot 3.5 = 31.5\,\text{mW}$; los resistores absorben $4 \cdot 0.5^2 + 2 \cdot 3.5^2 + 1 \cdot 3^2 = 1 + 24.5 + 9 = 34.5\,\text{mW}$.
