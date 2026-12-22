*Planteo.*
En la figura 5.50 la fuente de 3 V alimenta dos ramas: un resistor de 2 kΩ hasta la entrada inversora y el divisor de 5 kΩ y 10 kΩ, cuyo punto medio es la entrada no inversora.
Un resistor de 8 kΩ une la salida con la entrada inversora y la carga de 4 kΩ va de la salida a tierra.
Se piden $v_o$, sobre la carga, e $i_o$, la corriente que sale del amplificador hacia el nodo de salida.
El amplificador es ideal: no entra corriente por sus entradas y $v_n = v_p$.

*Ecuaciones.*
Como la entrada no inversora no toma corriente, el divisor fija

$$
v_p = 3 \cdot \frac{10}{5 + 10} = 2\,\text{V} = v_n
$$

La LCK en la entrada inversora iguala la corriente que llega por 2 kΩ con la que sigue por 8 kΩ:

$$
\frac{3 - v_n}{2\,\text{k}\Omega} = \frac{v_n - v_o}{8\,\text{k}\Omega}
$$

La LCK en el nodo de salida da $i_o = v_o/4\,\text{k}\Omega + (v_o - v_n)/8\,\text{k}\Omega$.

*Solución.*
Por el resistor de 2 kΩ circulan $(3 - 2)/2 = 0.5\,\text{mA}$, que producen $0.5 \cdot 8 = 4\,\text{V}$ en el de 8 kΩ:

$$
v_o = 2 - 4 = -2\,\text{V}
$$

$$
i_o = \frac{-2}{4} + \frac{-2 - 2}{8} = -0.5 - 0.5 = -1\,\text{mA}
$$

El signo negativo indica que la corriente entra al amplificador por su salida.

*Verificación.*
Balance de potencia: la fuente de 3 V entrega $0.5 + 3/15 = 0.7\,\text{mA}$, es decir 2.1 mW, y el amplificador entrega $v_o\,i_o = (-2)(-1) = 2\,\text{mW}$.
Los resistores absorben $0.5^2 \cdot 2 = 0.5$, $1^2/5 = 0.2$, $2^2/10 = 0.4$, $4^2/8 = 2$ y $2^2/4 = 1\,\text{mW}$, en total 4.1 mW, igual a $2.1 + 2$.
