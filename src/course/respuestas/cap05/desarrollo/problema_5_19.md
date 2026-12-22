*Planteo.*
En la figura 5.58 la fuente de 1 V llega por 2 kΩ al nodo $A$, que tiene 4 kΩ a tierra y otros 4 kΩ hasta la entrada inversora.
Un resistor de 10 kΩ une la entrada inversora con la salida, la entrada no inversora está a tierra y la carga de 5 kΩ va de la salida a tierra.
Se pide $i_o$, la corriente que sale del amplificador, con el amplificador ideal.

*Ecuaciones.*
Con $v_n = 0$, la LCK en $A$ es

$$
\frac{1 - v_A}{2\,\text{k}\Omega} = \frac{v_A}{4\,\text{k}\Omega} + \frac{v_A - 0}{4\,\text{k}\Omega}
$$

La corriente del resistor de 4 kΩ que llega a la entrada inversora sigue por el de 10 kΩ, y la salida entrega la corriente de la carga y la del resistor de 10 kΩ:

$$
v_o = -10\,\text{k}\Omega \cdot \frac{v_A}{4\,\text{k}\Omega},
\qquad
i_o = \frac{v_o}{5\,\text{k}\Omega} + \frac{v_o - 0}{10\,\text{k}\Omega}
$$

*Solución.*
Multiplicando la LCK por 4 kΩ: $2\,(1 - v_A) = 2v_A$, de modo que $v_A = 0.5\,\text{V}$.
Por el resistor de 4 kΩ circulan 0.125 mA hacia la entrada inversora, y

$$
v_o = -10 \cdot 0.125 = -1.25\,\text{V},
\qquad
i_o = \frac{-1.25}{5} + \frac{-1.25}{10} = -0.25 - 0.125 = -0.375\,\text{mA}
$$

*Verificación.*
Otro método: la fuente con los resistores de 2 kΩ y 4 kΩ se reemplaza por su equivalente de Thevenin, $1 \cdot 4/6 = 0.666667\,\text{V}$ detrás de $2 \parallel 4 = 1.333333\,\text{k}\Omega$.
Hasta la tierra virtual hay $1.333333 + 4 = 5.333333\,\text{k}\Omega$, así que la corriente es $0.666667/5.333333 = 0.125\,\text{mA}$, la misma.
