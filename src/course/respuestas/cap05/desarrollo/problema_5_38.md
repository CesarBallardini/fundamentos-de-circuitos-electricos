*Planteo.*
La figura 5.75 es un sumador inversor con 50 kΩ de realimentación y la entrada no inversora a tierra.
Llegan a la entrada inversora cuatro fuentes, cada una por su resistor; el signo de cada una sale de su polaridad: $+10\,\text{mV}$ por 25 kΩ, $-20\,\text{mV}$ por 20 kΩ, $+50\,\text{mV}$ por 10 kΩ y $-100\,\text{mV}$ por 50 kΩ (las de 20 y 100 mV tienen el $+$ del lado de tierra).
Se pide $v_o$ con el amplificador ideal.

*Ecuaciones.*

$$
v_o = -R_f \sum_k \frac{v_k}{R_k}
$$

*Solución.*
En milivoltios y kilohmios:

$$
v_o = -50\left(\frac{10}{25} - \frac{20}{20} + \frac{50}{10} - \frac{100}{50}\right) = -50\,(0.4 - 1 + 5 - 2) = -50 \cdot 2.4 = -120\,\text{mV}
$$

*Verificación.*
Por superposición, los aportes de cada entrada son $-20$, $+50$, $-250$ y $+100\,\text{mV}$, que suman $-120\,\text{mV}$.
La netlist de la caja simula el sumador con las cuatro fuentes y da $-120\,\text{mV}$.
