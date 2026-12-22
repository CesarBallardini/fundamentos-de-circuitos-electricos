*Planteo.*
Los dos circuitos de la figura 5.48 usan un amplificador ideal con realimentación negativa: $v_n = v_p$ y no entra corriente por las entradas.

a) La fuente de 1 mA inyecta su corriente en la entrada inversora, realimentada desde la salida por 2 kΩ; una fuente de 4 V (con el $+$ arriba) fija la entrada no inversora.

b) Una fuente de 3 V fija la entrada no inversora; una fuente de 1 V tiene su $+$ en la entrada inversora y su $-$ en la salida, que tiene una carga de 2 kΩ.

*Ecuaciones.*
a) $v_n = v_p = 4\,\text{V}$, y el miliampere que llega a $n$ sigue por el resistor de 2 kΩ hacia la salida:

$$
v_n - v_o = 2\,\text{k}\Omega \cdot 1\,\text{mA} = 2\,\text{V}
$$

b) $v_n = v_p = 3\,\text{V}$, y la LTK por la fuente de 1 V da

$$
v_n - v_o = 1\,\text{V}
$$

*Solución.*
a) $v_o = 4 - 2 = 2\,\text{V}$.

b) $v_o = 3 - 1 = 2\,\text{V}$; la carga de 2 kΩ toma 1 mA de la salida sin cambiar la tensión.

*Verificación.*
Con ganancia finita $A$: en a), $v_o = A\,(4 - v_n)$ con $v_n = v_o + 2$, de donde $v_o = 2A/(1 + A)$; en b), $v_o = A\,(3 - v_o - 1)$ da también $v_o = 2A/(1 + A)$.
Las dos expresiones tienden a 2 V cuando $A \to \infty$.
