*Planteo.*
La figura 5.104 es un no inversor: $v_s = 2\,\text{V}$ en la entrada no inversora, 40 kΩ de la entrada inversora a tierra y $R$ de la salida a esa entrada; la carga de 10 kΩ va de la salida a tierra.
Se busca $R$ para que la carga absorba 10 mW, con el amplificador ideal.

*Ecuaciones.*
La potencia en la carga fija la salida, y la ganancia del no inversor la relaciona con $R$:

$$
\frac{v_o^2}{10\,\text{k}\Omega} = 10\,\text{mW},
\qquad
\frac{v_o}{v_s} = 1 + \frac{R}{40\,\text{k}\Omega}
$$

*Solución.*

$$
v_o = \sqrt{10 \times 10^{-3} \cdot 10^4} = 10\,\text{V},
\qquad
1 + \frac{R}{40} = \frac{10}{2} = 5
\quad\Rightarrow\quad
R = 160\,\text{k}\Omega
$$

Se toma la salida positiva; $v_o = -10\,\text{V}$ daría la misma potencia, pero pediría una ganancia negativa, que un no inversor no da.

*Verificación.*
Con $R = 160\,\text{k}\Omega$: en la entrada inversora, a 2 V, bajan a tierra $2/40 = 0.05\,\text{mA}$, que llegan por $R$ desde la salida, $v_o = 2 + 0.05 \cdot 160 = 10\,\text{V}$, y la carga absorbe $10^2/10 = 10\,\text{mW}$.
La netlist de la caja calcula $R$ con la entrada inversora fijada en 2 V y la salida en 10 V, y una segunda copia, el circuito con 160 kΩ, da 10 V en la carga.
