*Planteo.*
En la figura 5.59 la fuente de 9 V llega por 4 kΩ al nodo $A$; de $A$ salen otro resistor de 4 kΩ hasta la entrada inversora y uno de 8 kΩ, por arriba, hasta la salida.
Un resistor de 2 kΩ une la salida con la entrada inversora, y la fuente $v_s$ fija la entrada no inversora; se pide $v_o$ con $v_s = 0$.
Con el amplificador ideal, $v_n = v_p = 0$ y no entra corriente por las entradas.

*Ecuaciones.*
LCK en la entrada inversora:

$$
\frac{v_A - 0}{4\,\text{k}\Omega} + \frac{v_o - 0}{2\,\text{k}\Omega} = 0
$$

LCK en $A$:

$$
\frac{9 - v_A}{4\,\text{k}\Omega} = \frac{v_A}{4\,\text{k}\Omega} + \frac{v_A - v_o}{8\,\text{k}\Omega}
$$

*Solución.*
La primera da $v_o = -v_A/2$.
La segunda, multiplicada por 8 kΩ, queda $18 - 2v_A = 2v_A + v_A + v_A/2 = 5.5\,v_A$, de modo que $v_A = 3.272727\,\text{V}$ y

$$
v_o = -\frac{3.272727}{2} = -1.636364\,\text{V}
$$

*Verificación.*
Balance de potencia: la fuente entrega $9 \cdot (9 - 3.272727)/4 = 12.8864\,\text{mW}$; la salida entrega $(-1.636364 - 3.272727)/8 + (-1.636364)/2 = -1.431818\,\text{mA}$, es decir $(-1.636364)(-1.431818) = 2.3430\,\text{mW}$.
Los resistores absorben 8.2004 (4 kΩ de la fuente), 2.6777 (4 kΩ hacia la entrada inversora), 3.0124 (8 kΩ) y 1.3388 mW (2 kΩ), en total 15.2293 mW, igual a $12.8864 + 2.3430$.
