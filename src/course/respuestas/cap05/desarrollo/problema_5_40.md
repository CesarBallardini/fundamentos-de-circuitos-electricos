*Planteo.*
En la figura 5.77 las fuentes $v_1$, $v_2$ y $v_3$ llegan, cada una por un resistor $R$, a la entrada no inversora.
La salida alimenta el divisor $R_1$ (arriba) y $R_2$ (a tierra), cuyo punto medio va a la entrada inversora.
Se pide $v_o$ en función de $v_1$, $v_2$ y $v_3$, con el amplificador ideal.

*Ecuaciones.*
La entrada no inversora no toma corriente, así que la LCK en ella es

$$
\frac{v_1 - v_p}{R} + \frac{v_2 - v_p}{R} + \frac{v_3 - v_p}{R} = 0
$$

En la entrada inversora, el divisor sin carga da $v_n = v_o R_2/(R_1 + R_2)$, y $v_n = v_p$.

*Solución.*
De la LCK, $v_p$ es el promedio de las tres entradas, y del divisor, $v_o = (1 + R_1/R_2)\,v_p$:

$$
v_o = \left(1 + \frac{R_1}{R_2}\right)\frac{v_1 + v_2 + v_3}{3}
$$

Los tres resistores $R$ se cancelan, así que su valor no influye.

*Verificación.*
Con $v_1 = v_2 = v_3 = v$, por los resistores $R$ no circula corriente, $v_p = v$ y la fórmula da $(1 + R_1/R_2)\,v$, el no inversor.
Con $R_1 = 0$ el amplificador es un seguidor y entrega el promedio de las tres entradas; con $R_1 = 2R_2$, entrega su suma.
