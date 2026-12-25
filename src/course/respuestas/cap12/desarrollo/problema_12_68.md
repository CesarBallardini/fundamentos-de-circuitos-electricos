*Planteo.*
En el esquema, un alternador trifásico en estrella alimenta un motor; las mediciones dan 330 V de línea, 8.4 A de línea y una potencia total de 4.5 kW.
Se piden a) la potencia aparente de la carga, b) su factor de potencia, c) la corriente de fase y d) la tensión de fase.

*Ecuaciones.*
Para una carga balanceada, $|\mathbf{S}| = \sqrt{3}\,V_LI_L$ y $\text{fp} = P/|\mathbf{S}|$; en estrella la corriente de fase es la de línea y la tensión de fase es $V_L/\sqrt{3}$:

$$
|\mathbf{S}| = \sqrt{3}\,V_LI_L, \qquad \text{fp} = \frac{P}{|\mathbf{S}|}, \qquad I_p = I_L, \qquad V_p = \frac{V_L}{\sqrt{3}}
$$

*Solución.*
a) $|\mathbf{S}| = \sqrt{3} \cdot 330 \cdot 8.4 = 4801.24\,\text{VA}$.

b) $\text{fp} = 4500/4801.24 = 0.937257$ (un motor lo da en atraso).

c) $I_p = 8.4\,\text{A}$.

d) $V_p = 330/\sqrt{3} = 190.526\,\text{V}$.

*Verificación.*
Por fase: $3V_pI_p = 3 \cdot 190.526 \cdot 8.4 = 4801.24\,\text{VA}$, la potencia aparente de a).
La reactiva es $\sqrt{4801.24^2 - 4500^2} = 1673.9\,\text{var}$, con ángulo $\arccos 0.937257 = 20.4041^\circ$.
