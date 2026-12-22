*Planteo.*
En la figura 5.89 el primer amplificador es un inversor: $v_i$ llega por $R_1$ a su entrada inversora $n_1$, con $R_2$ a su salida $v_{o1}$ y la entrada no inversora a tierra.
$v_{o1}$ pasa por el divisor $R_3$–$R_4$ a la entrada no inversora de un seguidor, cuya salida es $v_o$; $R_f$ vuelve de $v_o$ a $n_1$.
Se pide la ganancia de lazo cerrado $v_o/v_i$ en letras, con amplificadores ideales.

*Ecuaciones.*
El seguidor no toma corriente, así que el divisor trabaja en vacío:

$$
v_o = \frac{R_4}{R_3 + R_4}\,v_{o1}
$$

$n_1$ es una tierra virtual; la LCK en ese nodo suma las corrientes que llegan por $R_1$, $R_2$ y $R_f$:

$$
\frac{v_i}{R_1} + \frac{v_{o1}}{R_2} + \frac{v_o}{R_f} = 0
$$

*Solución.*
Con $v_{o1} = v_o\,(R_3 + R_4)/R_4$:

$$
\frac{v_i}{R_1} = -v_o\left(\frac{R_3 + R_4}{R_2R_4} + \frac{1}{R_f}\right) = -v_o\,\frac{(R_3 + R_4)R_f + R_2R_4}{R_2R_4R_f}
$$

$$
\frac{v_o}{v_i} = -\frac{R_2R_4R_f}{R_1\left[(R_3 + R_4)R_f + R_2R_4\right]}
$$

*Verificación.*
Caso límite: sin $R_f$ ($R_f \to \infty$) la expresión tiende a $-(R_2/R_1)\,R_4/(R_3 + R_4)$, un inversor seguido de un divisor, como corresponde.
Con $R_1 = 1$, $R_2 = 2$, $R_3 = 3$, $R_4 = 4$ y $R_f = 5\,\text{k}\Omega$ la fórmula da $-40/43 = -0.930233$; con $v_i = 1\,\text{V}$ resulta $v_{o1} = -0.930233 \cdot 7/4 = -1.627907\,\text{V}$, y en $n_1$ llegan $1 - 0.813953 - 0.186047 = 0\,\text{mA}$.
La prueba de la respuesta simula el circuito en ngspice con esos valores y obtiene la misma ganancia.
