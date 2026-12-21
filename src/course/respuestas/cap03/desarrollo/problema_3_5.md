*Planteo.*
Las tres ramas van en paralelo entre el nodo superior y la línea inferior, que se toma como referencia; la tensión del nodo superior es $v_o$, la del resistor de 4 kΩ.
La rama de la izquierda tiene la fuente de 30 V (terminal $+$ arriba) en serie con el resistor de 2 kΩ; la central, la fuente de 20 V (terminal $+$ arriba) en serie con el resistor de 5 kΩ.
Con una sola incógnita basta una LCK en el nodo superior.

*Ecuaciones.*
Con las corrientes que salen del nodo por cada rama, en kΩ y mA:

$$
\frac{v_o - 30}{2} + \frac{v_o - 20}{5} + \frac{v_o}{4} = 0
$$

*Solución.*
Multiplicada por 20, la ecuación queda $10(v_o - 30) + 4(v_o - 20) + 5v_o = 0$, es decir $19v_o = 380$:

$$
v_o = 20\,\text{V}
$$

*Verificación.*
El nodo queda a la tensión de la fuente de 20 V, así que la rama central no lleva corriente.
Por la rama de la izquierda suben $(30 - 20)/2 = 5\,\text{mA}$, los mismos que bajan por el resistor de 4 kΩ, $20/4 = 5\,\text{mA}$.
Balance de potencia: la fuente de 30 V entrega $30 \cdot 5 = 150\,\text{mW}$; el resistor de 2 kΩ absorbe $2 \cdot 5^2 = 50\,\text{mW}$ y el de 4 kΩ, $4 \cdot 5^2 = 100\,\text{mW}$.
