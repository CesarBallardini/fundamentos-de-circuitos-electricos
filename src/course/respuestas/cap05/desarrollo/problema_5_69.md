*Planteo.*
Es el circuito de la figura 5.95 del problema 5.68, ahora con $R_f = 10\,\text{k}\Omega$ entre la salida $v_o$ y la entrada inversora $n_1$ del primer amplificador.
El cable de $R_f$ cruza la salida sin puente: se toma unido a ella.
Se pide $v_o$, con amplificadores ideales.

*Ecuaciones.*
El segundo amplificador sigue siendo un no inversor de ganancia $1 + 6/2 = 4$:

$$
v_o = 4\,v_{o1}
$$

$n_1$ es una tierra virtual; la LCK en ese nodo suma las corrientes que llegan por 5 kΩ, 15 kΩ y $R_f$ (en µA, con tensiones en mV y resistencias en kΩ):

$$
\frac{10}{5} + \frac{v_{o1}}{15} + \frac{v_o}{10} = 0
$$

*Solución.*
Con $v_{o1} = v_o/4$:

$$
2 + \frac{v_o}{60} + \frac{6\,v_o}{60} = 0
\quad\Rightarrow\quad
v_o = -\frac{120}{7} = -17.1429\,\text{mV}
$$

y $v_{o1} = -4.285714\,\text{mV}$.

*Verificación.*
En $n_1$ llegan $2 - 0.285714 - 1.714286 = 0\,\mu\text{A}$.
Caso límite: con $R_f \to \infty$ la ecuación de $n_1$ pierde el último término y da $v_o = -120\,\text{mV}$, el resultado del problema 5.68; $R_f$ cierra un lazo de realimentación negativa (una sola inversión) que reduce la ganancia de −12 a $-12/7$.
La netlist de la caja simula el circuito y da el mismo valor.
