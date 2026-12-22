*Planteo.*
Se pide un circuito que entregue el doble de la diferencia entre dos entradas, $v_o = 2\,(v_2 - v_1)$: en a) con un solo amplificador operacional y en b) con dos.
Los dos esquemas muestran los diseños elegidos, con amplificadores ideales.
En a) es un amplificador de diferencia; en b), la etapa 1 invierte $v_2$ y la etapa 2 es un sumador inversor de $v_1$ y de la salida $v_a$ de la etapa 1.

*Ecuaciones.*
a) En el amplificador de diferencia con $R_3 = R_1$ y $R_4 = R_2$, el divisor de la entrada no inversora y la LCK en la inversora dan

$$
v_o = \frac{R_2}{R_1}\,(v_2 - v_1)
$$

b) La etapa 1, un inversor con 10 kΩ de entrada y 10 kΩ de realimentación, da $v_a = -v_2$; la etapa 2, con las entradas por 10 kΩ y $R_f = 20\,\text{k}\Omega$:

$$
v_o = -R_f\left(\frac{v_1}{10\,\text{k}\Omega} + \frac{v_a}{10\,\text{k}\Omega}\right)
$$

*Solución.*
a) La ganancia 2 pide $R_2/R_1 = 2$: con $R_1 = R_3 = 10\,\text{k}\Omega$ y $R_2 = R_4 = 20\,\text{k}\Omega$, $v_o = 2\,(v_2 - v_1)$.

b) Con $v_a = -v_2$:

$$
v_o = -2\,(v_1 - v_2) = 2\,(v_2 - v_1)
$$

Son diseños posibles; cualquier par de resistores con los mismos cocientes sirve.

*Verificación.*
Con $v_1 = 1\,\text{V}$ y $v_2 = 3\,\text{V}$ se espera $v_o = 4\,\text{V}$.
En a), $v_p = 3 \cdot 20/30 = 2\,\text{V} = v_n$, por el resistor de entrada circulan $(1 - 2)/10 = -0.1\,\text{mA}$ y la salida queda en $2 + 0.1 \cdot 20 = 4\,\text{V}$.
En b), $v_a = -3\,\text{V}$ y $v_o = -20\,(1/10 - 3/10) = 4\,\text{V}$.
La prueba de la respuesta simula los dos circuitos en ngspice con $v_1 = 1\,\text{V}$ y $v_2 = 1.7\,\text{V}$ y obtiene $v_o = 1.4\,\text{V}$ en ambos.
