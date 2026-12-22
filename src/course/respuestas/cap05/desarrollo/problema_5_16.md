*Planteo.*
En la figura 5.55 la fuente de 0.5 V llega por 5 kΩ a la entrada inversora, con $i_x$ hacia ella, y un resistor de 10 kΩ une esa entrada con la salida.
La salida alimenta además el divisor de 2 kΩ (arriba) y 8 kΩ (a tierra), cuyo punto medio es la entrada no inversora.
Se piden $i_x$ e $i_y$, la corriente que sale del amplificador.
Con el amplificador ideal, $v_n = v_p$ y no entra corriente por las entradas.

*Ecuaciones.*
Sin corriente hacia la entrada no inversora, el divisor da

$$
v_p = \frac{8}{2 + 8}\,v_o = 0.8\,v_o = v_n
$$

LCK en la entrada inversora:

$$
\frac{0.5 - v_n}{5\,\text{k}\Omega} = \frac{v_n - v_o}{10\,\text{k}\Omega}
$$

*Solución.*
Con $v_n = 0.8v_o$, multiplicando por 10 kΩ: $2\,(0.5 - 0.8v_o) = 0.8v_o - v_o$, es decir $1 = 1.4\,v_o$:

$$
v_o = \frac{1}{1.4} = 0.714286\,\text{V},
\qquad
v_n = 0.571429\,\text{V}
$$

$$
i_x = \frac{0.5 - 0.571429}{5\,\text{k}\Omega} = -14.2857\,\mu\text{A}
$$

La salida entrega la corriente del resistor de 10 kΩ, $(0.714286 - 0.571429)/10\,\text{k}\Omega = 14.2857\,\mu\text{A}$, y la del divisor, $0.714286/10\,\text{k}\Omega = 71.4286\,\mu\text{A}$:

$$
i_y = 14.2857 + 71.4286 = 85.7143\,\mu\text{A}
$$

La realimentación hacia la entrada no inversora ($0.8v_o$) es mayor que la que llega a la inversora ($v_o/3$ por el divisor de 5 kΩ y 10 kΩ), así que este punto de trabajo, el que da el modelo ideal, es inestable: un amplificador real se saturaría.

*Verificación.*
LCK en la entrada inversora: $i_x = -14.2857\,\mu\text{A}$ llega por el resistor de 5 kΩ y por el de 10 kΩ llegan $14.2857\,\mu\text{A}$ desde la salida; suman cero.
Con ganancia finita $A$, $v_n = (2 \cdot 0.5 + v_o)/3$ y $v_o = A\,(0.8v_o - v_n)$, de donde $v_o = (A/3)/(0.466667A - 1)$ V, que tiende a $1/1.4 = 0.714286\,\text{V}$ cuando $A \to \infty$.
