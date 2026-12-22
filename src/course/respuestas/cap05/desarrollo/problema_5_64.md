*Planteo.*
La figura 5.91 da los resistores por sus conductancias, y las dos entradas no inversoras van a tierra.
La entrada inversora $n_1$ del primer amplificador recibe $v_s$ por $G_1$, su propia salida $v_{o1}$ por $G$ y la salida final $v_o$ por $G_4$.
La entrada inversora $n_2$ del segundo recibe $v_{o1}$ por otra $G$, $v_s$ por $G_2$ y $v_o$ por $G_3$.
Se pide $v_o/v_s$ en letras, con amplificadores ideales.

*Ecuaciones.*
Con conductancias, la corriente de un resistor hacia una tierra virtual es $G$ por la tensión del otro extremo; la LCK en $n_1$ y en $n_2$ da

$$
G_1v_s + G\,v_{o1} + G_4v_o = 0,
\qquad
G\,v_{o1} + G_2v_s + G_3v_o = 0
$$

*Solución.*
Al restar la segunda de la primera se cancela $G\,v_{o1}$:

$$
(G_1 - G_2)\,v_s + (G_4 - G_3)\,v_o = 0
\quad\Rightarrow\quad
\frac{v_o}{v_s} = \frac{G_1 - G_2}{G_3 - G_4}
$$

El valor de $G$ no interviene; con $G_3 = G_4$ el circuito no tiene solución finita.

*Verificación.*
Con $G_1 = 1$, $G_2 = 0.5$, $G_3 = 0.2$, $G_4 = 0.25$ y $G = 1/3\,\text{mS}$ la fórmula da $0.5/(-0.05) = -10$.
Con $v_s = 1\,\text{V}$ y $v_o = -10\,\text{V}$, la primera ecuación da $G\,v_{o1} = -(1 - 2.5) = 1.5\,\text{mA}$, es decir $v_{o1} = 4.5\,\text{V}$, y la segunda suma $1.5 + 0.5 - 2 = 0\,\text{mA}$.
La prueba de la respuesta simula el circuito en ngspice con esos valores y obtiene la misma ganancia.
