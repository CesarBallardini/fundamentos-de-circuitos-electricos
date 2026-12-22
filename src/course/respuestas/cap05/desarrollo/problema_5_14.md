*Planteo.*
En la figura 5.53 la fuente de 2 mA inyecta su corriente en el nodo $A$, del que salen un resistor de 5 kΩ a tierra, uno de 20 kΩ a la entrada inversora y uno de 10 kΩ, por arriba, hasta la salida.
Otro resistor de 10 kΩ une la salida con la entrada inversora, y la entrada no inversora está a tierra.
El cable de la fuente cruza el del 5 kΩ sin el puente que la figura 5.71 usa para los cruces sin unión: se toma como un nodo, el nodo $A$.
Con el amplificador ideal, $v_n = 0$; se pide $v_o$.

*Ecuaciones.*
LCK en la entrada inversora, que no toma corriente:

$$
\frac{v_A}{20\,\text{k}\Omega} + \frac{v_o}{10\,\text{k}\Omega} = 0
$$

LCK en $A$, con la corriente de la fuente entrando:

$$
2\,\text{mA} = \frac{v_A}{5\,\text{k}\Omega} + \frac{v_A}{20\,\text{k}\Omega} + \frac{v_A - v_o}{10\,\text{k}\Omega}
$$

*Solución.*
La primera da $v_o = -v_A/2$.
En la segunda, en miliamperes y voltios: $2 = 0.2v_A + 0.05v_A + 0.1v_A + 0.05v_A = 0.4v_A$, de modo que $v_A = 5\,\text{V}$ y

$$
v_o = -\frac{5}{2} = -2.5\,\text{V}
$$

*Verificación.*
Balance de potencia: la fuente entrega $5 \cdot 2 = 10\,\text{mW}$; la salida del amplificador entrega $(-2.5 - 5)/10 + (-2.5)/10 = -1\,\text{mA}$ a los dos resistores de 10 kΩ, es decir $(-2.5)(-1) = 2.5\,\text{mW}$.
Los resistores absorben $25/5 = 5$, $25/20 = 1.25$, $7.5^2/10 = 5.625$ y $2.5^2/10 = 0.625\,\text{mW}$, en total 12.5 mW, igual a $10 + 2.5$.
