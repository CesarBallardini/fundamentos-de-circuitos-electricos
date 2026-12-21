*Planteo.*
La fuente de 100 V (terminal $+$ arriba) entrega $i_o$ a la combinación en paralelo del resistor desconocido $R$ y el de 3 kΩ, sobre la que se mide $V_1$, en serie con el resistor de 4 kΩ, sobre el que se mide $V_2$ (ambas con el $+$ arriba).
Se da $i_o = 18\,\text{mA}$ y se piden $R$, $V_1$ y $V_2$.
Toda la corriente $i_o$ atraviesa el resistor de 4 kΩ, y la LTK por el único lazo exterior reparte los 100 V entre el paralelo y ese resistor.

*Ecuaciones.*
Ley de Ohm en el resistor de 4 kΩ, LTK por la fuente, el paralelo y el resistor de 4 kΩ, y ley de Ohm en el paralelo:

$$
V_2 = 4\,\text{k}\Omega \cdot i_o,
\qquad
-100 + V_1 + V_2 = 0,
\qquad
\frac{V_1}{R} + \frac{V_1}{3\,\text{k}\Omega} = i_o
$$

*Solución.*

$$
V_2 = 4\,\text{k}\Omega \cdot 18\,\text{mA} = 72\,\text{V},
\qquad
V_1 = 100 - 72 = 28\,\text{V}
$$

Por el resistor de 3 kΩ circulan $28/3 = 9.3333\,\text{mA}$, así que por $R$ circulan $18 - 9.3333 = 8.6667\,\text{mA}$:

$$
R = \frac{28\,\text{V}}{8.6667\,\text{mA}} = \frac{42}{13}\,\text{k}\Omega = 3.231\,\text{k}\Omega
$$

*Verificación.*
Con $R = 42/13\,\text{k}\Omega$, el paralelo vale $\dfrac{(42/13) \cdot 3}{42/13 + 3} = \dfrac{126}{81} = \dfrac{14}{9}\,\text{k}\Omega$ y la fuente ve $14/9 + 4 = 50/9\,\text{k}\Omega$, de modo que $i_o = 100 \cdot 9/50 = 18\,\text{mA}$, el dato.
Balance de potencia: la fuente entrega $100 \cdot 18 = 1800\,\text{mW}$; $R$ absorbe $28 \cdot 8.6667 = 242.67\,\text{mW}$, el resistor de 3 kΩ $28^2/3 = 261.33\,\text{mW}$ y el de 4 kΩ $72 \cdot 18 = 1296\,\text{mW}$, en total 1800 mW.
