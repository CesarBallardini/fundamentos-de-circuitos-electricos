*Planteo.*
La figura 5.108 es un amplificador de corriente no inversor: $i_s$ entra al nodo $A$, la entrada no inversora de un seguidor de tensión, y $R_1$ une $A$ con el nodo $C$.
$C$ tiene un $R_2$ hasta la salida del seguidor y otro $R_2$ a tierra, por el que baja $i_o$.
Se pide $i_o/i_s$ con $R_1 = 8\,\text{k}\Omega$ y $R_2 = 1\,\text{k}\Omega$, con el amplificador ideal.

*Ecuaciones.*
El seguidor copia la tensión de $A$ en su salida, $v_o = v_A$, y no toma corriente; la LCK en $A$ y en $C$ da

$$
i_s = \frac{v_A - v_C}{R_1},
\qquad
\frac{v_A - v_C}{R_1} + \frac{v_A - v_C}{R_2} = \frac{v_C}{R_2} = i_o
$$

*Solución.*
Con $v_A - v_C = R_1 i_s$:

$$
i_o = i_s + \frac{R_1}{R_2}\,i_s = \left(1 + \frac{R_1}{R_2}\right) i_s
\quad\Rightarrow\quad
\frac{i_o}{i_s} = 1 + \frac{8}{1} = 9
$$

*Verificación.*
Con $i_s = 1\,\text{mA}$: $i_o = 9\,\text{mA}$, $v_C = 9\,\text{V}$ y $v_A = 9 + 8 = 17\,\text{V}$; por el $R_2$ que viene de la salida circulan $(17 - 9)/1 = 8\,\text{mA}$, que con el 1 mA de $R_1$ suman los 9 mA de $i_o$.
La corriente adicional, 8 mA, la entrega el amplificador.
La netlist de la caja simula el circuito con $i_s = 1\,\text{A}$ y da la misma ganancia.
