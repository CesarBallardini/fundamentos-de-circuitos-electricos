*Planteo.*
Un amplificador operacional sin realimentación, con ganancia de lazo abierto $A = 10^5$, recibe $v_1 = 10\,\mu\text{V}$ en la entrada inversora y $v_2 = 20\,\mu\text{V}$ en la no inversora.
Se pide la tensión de salida $v_o$, suponiendo que el amplificador trabaja en su región lineal.

*Ecuaciones.*
En lazo abierto la salida es la ganancia por la tensión diferencial, la de la entrada no inversora menos la de la inversora:

$$
v_o = A\,v_d = A\,(v_2 - v_1)
$$

*Solución.*
$v_d = 20 - 10 = 10\,\mu\text{V}$, y

$$
v_o = 10^5 \cdot 10 \times 10^{-6} = 1\,\text{V}
$$

*Verificación.*
Por superposición, la entrada no inversora sola aporta $10^5 \cdot 20\,\mu\text{V} = 2\,\text{V}$ y la inversora sola $-10^5 \cdot 10\,\mu\text{V} = -1\,\text{V}$; la suma es 1 V.
El signo es positivo porque la entrada no inversora está más alta que la inversora.
