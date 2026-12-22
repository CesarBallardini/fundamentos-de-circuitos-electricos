*Planteo.*
La fuente de 4 V (con el $+$ arriba), el resistor de 10 Ω y la fuente dependiente $3V_{ab}$ (con el $+$ a la izquierda) llegan en serie al terminal $a$; la fuente de 2 A sube desde $b$ hasta $a$, y $b$ es la línea inferior.
Los terminales $a$-$b$ están abiertos, así que el circuito es un único lazo; se llama $v_x$ a la tensión del nodo entre el resistor de 10 Ω y la fuente dependiente.
Por superposición se suman los aportes de las dos fuentes independientes; la fuente dependiente queda encendida en los dos casos.

*Ecuaciones.*
En los dos casos la fuente dependiente fija $v_x - V_{ab} = 3V_{ab}$, es decir

$$
V_{ab} = \frac{v_x}{4}
$$

y $v_x$ es la tensión del lado izquierdo de la fuente dependiente.

*Solución.*
Fuente de 4 V sola: la fuente de 2 A queda abierta y el lazo se corta, así que no circula corriente y el resistor de 10 Ω no tiene caída: $v_x = 4\,\text{V}$ y $V_{ab}' = 1\,\text{V}$.
Fuente de 2 A sola: la de 4 V queda en cortocircuito y los 2 A recorren el lazo desde $a$, a través de la fuente dependiente y del resistor de 10 Ω, hasta la línea inferior: $v_x = 10 \cdot 2 = 20\,\text{V}$ y $V_{ab}'' = 5\,\text{V}$.
La suma es

$$
V_{ab} = V_{ab}' + V_{ab}'' = 1 + 5 = 6\,\text{V}
$$

*Verificación.*
Con las dos fuentes, por el lazo circulan los 2 A de la fuente de corriente: $v_x = 4 + 10 \cdot 2 = 24\,\text{V}$ y $V_{ab} = 24/4 = 6\,\text{V}$.
Balance de potencia: la fuente de 2 A entrega $6 \cdot 2 = 12\,\text{W}$ y la dependiente, recorrida de $-$ a $+$ por los 2 A, entrega $18 \cdot 2 = 36\,\text{W}$; la corriente entra por el $+$ de la fuente de 4 V, que absorbe 8 W, y el resistor absorbe $10 \cdot 2^2 = 40\,\text{W}$: $12 + 36 = 8 + 40$.
