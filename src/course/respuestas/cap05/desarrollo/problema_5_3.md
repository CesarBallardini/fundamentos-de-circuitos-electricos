*Planteo.*
Un amplificador operacional en lazo abierto, de ganancia $A = 2 \times 10^5$, tiene $v_1 = -20\,\mu\text{V}$ en la entrada inversora y $v_2 = 30\,\mu\text{V}$ en la no inversora.
Se pide la tensión de salida $v_o$.
El problema no da la alimentación: se supone que admite la salida que resulta, es decir, que el amplificador no se satura.

*Ecuaciones.*

$$
v_o = A\,(v_2 - v_1)
$$

*Solución.*
La tensión diferencial es $v_d = 30 - (-20) = 50\,\mu\text{V}$, y

$$
v_o = 2 \times 10^5 \cdot 50 \times 10^{-6} = 10\,\text{V}
$$

*Verificación.*
Por superposición: la entrada no inversora sola aporta $2 \times 10^5 \cdot 30\,\mu\text{V} = 6\,\text{V}$ y la inversora sola $-2 \times 10^5 \cdot (-20\,\mu\text{V}) = 4\,\text{V}$; la suma es 10 V.
Con las alimentaciones habituales de ±12 V o ±15 V, 10 V queda dentro de la región lineal.
