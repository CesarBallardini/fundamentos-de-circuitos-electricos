*Planteo.*
Un amplificador operacional de ganancia de lazo abierto $A = 2 \times 10^6$ entrega $v_o = -4\,\text{V}$ con $v_2 = 1\,\text{mV}$ en la entrada no inversora.
Se busca la tensión $v_1$ de la entrada inversora.

*Ecuaciones.*
De $v_o = A\,(v_2 - v_1)$ se despeja

$$
v_1 = v_2 - \frac{v_o}{A}
$$

*Solución.*
La tensión diferencial es $v_d = v_o/A = -4/(2 \times 10^6) = -2\,\mu\text{V}$, así que la entrada inversora está 2 µV por encima de la no inversora:

$$
v_1 = 1\,\text{mV} + 2\,\mu\text{V} = 1.002\,\text{mV}
$$

*Verificación.*
Con ese valor, $A\,(v_2 - v_1) = 2 \times 10^6\,(1 - 1.002) \times 10^{-3} = 2 \times 10^6 \cdot (-2 \times 10^{-6}) = -4\,\text{V}$, la salida dada.
La salida es negativa, como corresponde a una entrada inversora más alta que la no inversora.
