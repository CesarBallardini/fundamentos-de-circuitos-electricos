*Planteo.*
La figura 5.74 es un sumador inversor con 30 kΩ de realimentación y la entrada no inversora a tierra.
Llegan a la entrada inversora una fuente de 1 V por 10 kΩ y una de 2 V por 20 kΩ, ambas con el $+$ del lado del resistor, y una de 3 V por 30 kΩ con el $+$ del lado de tierra, que pone $-3\,\text{V}$ en su resistor.
Se pide $v_o$ con el amplificador ideal.

*Ecuaciones.*
Con $v_n = 0$, las corrientes de las tres entradas siguen por el resistor de 30 kΩ:

$$
v_o = -R_f\left(\frac{v_1}{R_1} + \frac{v_2}{R_2} + \frac{v_3}{R_3}\right)
$$

*Solución.*

$$
v_o = -30\left(\frac{1}{10} + \frac{2}{20} + \frac{-3}{30}\right) = -30 \cdot 0.1 = -3\,\text{V}
$$

*Verificación.*
Por superposición, cada entrada sola ve un inversor: $-(30/10) \cdot 1 = -3\,\text{V}$, $-(30/20) \cdot 2 = -3\,\text{V}$ y $-(30/30) \cdot (-3) = 3\,\text{V}$; la suma es $-3\,\text{V}$.
LCK en la tierra virtual: llegan $0.1 + 0.1 - 0.1 = 0.1\,\text{mA}$, que en 30 kΩ producen los 3 V de caída de la entrada inversora a la salida.
