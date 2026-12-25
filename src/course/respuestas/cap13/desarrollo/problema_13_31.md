*Planteo.*
En la figura 13.100, el transformador tiene $L_1 = 15\,\text{H}$ y $L_2 = 20\,\text{H}$ con los dos puntos arriba y $M = 5\,\text{H}$; los bornes inferiores se toman como comunes.
Se piden a) el circuito T equivalente y b) el circuito Π equivalente.

*Ecuaciones.*
Con los puntos en el mismo extremo, $M$ es positiva y las ecuaciones del par son $v_1 = L_1\,di_1/dt + M\,di_2/dt$ y $v_2 = M\,di_1/dt + L_2\,di_2/dt$.
La T reproduce esas ecuaciones con una rama serie en cada puerto y una rama común; la Π, con una rama en paralelo con cada puerto y una rama serie entre ellos:

$$
L_a = L_1 - M,
\quad
L_b = L_2 - M,
\quad
L_c = M;
\qquad
L_A = \frac{L_1L_2 - M^2}{L_2 - M},
\quad
L_B = \frac{L_1L_2 - M^2}{L_1 - M},
\quad
L_C = \frac{L_1L_2 - M^2}{M}
$$

*Solución.*
a) $L_a = 10\,\text{H}$ (rama serie del primario), $L_b = 15\,\text{H}$ (del secundario) y $L_c = 5\,\text{H}$ (común).

b) Con $L_1L_2 - M^2 = 300 - 25 = 275\,\text{H}^2$:

$$
L_A = \frac{275}{15} = 18.3333\,\text{H},
\qquad
L_B = \frac{275}{10} = 27.5\,\text{H},
\qquad
L_C = \frac{275}{5} = 55\,\text{H}
$$

$L_A$ queda en paralelo con el primario, $L_B$ con el secundario y $L_C$ une los bornes superiores.

*Verificación.*
Con el secundario abierto, la entrada del primario es $L_a + L_c = 15\,\text{H}$ en la T y $L_A \parallel (L_C + L_B) = 18.3333 \parallel 82.5 = 15\,\text{H}$ en la Π, la $L_1$ del transformador; del lado del secundario, $15 + 5 = 20\,\text{H}$ y $27.5 \parallel 73.3333 = 20\,\text{H}$.
Con el secundario en cortocircuito, el transformador da $L_1 - M^2/L_2 = 15 - 1.25 = 13.75\,\text{H}$, la T $10 + 15 \parallel 5 = 13.75\,\text{H}$ y la Π $18.3333 \parallel 55 = 13.75\,\text{H}$.
