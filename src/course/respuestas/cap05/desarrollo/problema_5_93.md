*Planteo.*
Errata del enunciado: la condición que independiza $i_L$ de $R_L$ es $R_1R_2 = R_3R_4$; se toma $R_1R_4 = R_2R_3$.
La figura 5.110 es un convertidor de tensión a corriente: $v_i$ llega por $R_1$ a la entrada inversora $n$, $R_3$ une $n$ con la salida $v_o$, y $R_4$ va de la salida al nodo $B$, la entrada no inversora.
$B$ tiene $R_2$ y la carga $R_L$ a tierra; $i_L$ baja por $R_L$, así que $v_B = i_L R_L$.
Se pide la constante $A$ de $i_L = A\,v_i$, con el amplificador ideal.

*Ecuaciones.*
Con $v_n = v_B$ y sin corriente por las entradas, la LCK en $n$ y en $B$ da

$$
\frac{v_i - v_B}{R_1} = \frac{v_B - v_o}{R_3},
\qquad
\frac{v_o - v_B}{R_4} = \frac{v_B}{R_2} + \frac{v_B}{R_L}
$$

*Solución.*
La primera da $v_o - v_B = (R_3/R_1)(v_B - v_i)$; en la segunda, con $v_B = i_L R_L$ y multiplicando por $R_4$:

$$
\frac{R_3}{R_1}\,(i_L R_L - v_i) = i_L R_L\,\frac{R_4}{R_2} + i_L R_4
\quad\Rightarrow\quad
i_L = \frac{R_3v_i/R_1}{R_L\left(R_3/R_1 - R_4/R_2\right) - R_4}
$$

$i_L$ deja de depender de $R_L$ cuando su coeficiente se anula, $R_3/R_1 = R_4/R_2$, es decir $R_1R_4 = R_2R_3$; entonces

$$
i_L = -\frac{R_3}{R_1R_4}\,v_i = -\frac{v_i}{R_2}
\quad\Rightarrow\quad
A = -\frac{1}{R_2}
$$

La condición impresa, $R_1R_2 = R_3R_4$, da $R_3/R_1 = R_2/R_4$, que anula el coeficiente de $R_L$ sólo si además $R_2 = R_4$.

*Verificación.*
Con $R_1 = 1$, $R_2 = 2$, $R_3 = 3$ y $R_4 = 6\,\text{k}\Omega$ (se cumple $R_1R_4 = R_2R_3 = 6$), $v_i = 1\,\text{V}$ y $R_L = 1\,\text{k}\Omega$: $v_B = -0.5\,\text{V}$ y $v_o = 4v_B - 3v_i = -5\,\text{V}$; en $B$ llegan por $R_4$ $(-5 + 0.5)/6 = -0.75\,\text{mA}$ y bajan $-0.25 - 0.5 = -0.75\,\text{mA}$, de modo que $i_L = -0.5\,\text{mA} = -1/R_2$; con $R_L = 5\,\text{k}\Omega$ la fórmula general da también −0.5 mA.
Con la condición impresa ($R_1 = 2$, $R_2 = 3$, $R_3 = 1$, $R_4 = 6\,\text{k}\Omega$) la fórmula general da −0.066667 mA con $R_L = 1\,\text{k}\Omega$ y −0.037037 mA con 5 kΩ: la corriente sí depende de la carga.
La prueba de la respuesta simula los cuatro casos en ngspice y obtiene los mismos valores.
