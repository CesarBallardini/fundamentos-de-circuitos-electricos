*Planteo.*
En la figura 6.79, la corriente $i$ entra por $a$ y recorre el reactor de 4 H hasta el nodo $X$.
De $X$ a $b$ hay dos ramas: el reactor de 3 H (corriente $i_3$) y la fuente dependiente $2\,di/dt$ ($+$ del lado de $X$) en serie con el reactor de 5 H (corriente $i_5$).
Se pide la inductancia equivalente: $L_{eq} = v_{ab}/(di/dt)$, con corrientes iniciales nulas.

*Ecuaciones.*
Se trabaja con las derivadas de las corrientes y se toma $di/dt = 1\,\text{A/s}$, de modo que $v_{ab}$ en volts es $L_{eq}$ en henrys.
LCK en $X$ y LTK en la malla de las dos ramas:

$$
i_3' + i_5' = i' = 1,
\qquad
v_X = 3\,i_3' = 2\,i' + 5\,i_5'
$$

*Solución.*
Con $i_5' = 1 - i_3'$: $3i_3' = 2 + 5 - 5i_3'$, de donde

$$
i_3' = \frac{7}{8}\,\text{A/s},
\qquad
i_5' = \frac{1}{8}\,\text{A/s},
\qquad
v_X = 3 \cdot \frac{7}{8} = \frac{21}{8} = 2.625\,\text{V}
$$

$$
v_{ab} = 4\,i' + v_X = 4 + 2.625 = 6.625\,\text{V}
\quad\Rightarrow\quad
L_{eq} = \frac{53}{8} = 6.625\,\text{H}
$$

*Verificación.*
Por la otra rama: $v_X = 2 \cdot 1 + 5 \cdot \tfrac{1}{8} = 2.625\,\text{V}$, igual que en el reactor de 3 H.
Sin la fuente dependiente, la red sería $4 + 3 \cdot 5/8 = 5.875\,\text{H}$; la fuente, que suma tensión en el sentido de $i$, desvía corriente hacia el reactor de 3 H y aumenta $L_{eq}$.
La netlist de la caja (con la fuente como fuente controlada) da los mismos 6.625 H.
