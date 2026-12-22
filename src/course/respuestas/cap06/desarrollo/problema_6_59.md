*Planteo.*
En la figura 6.81a), la fuente $v_s$ alimenta los reactores $L_1$ (con $v_1$) y $L_2$ (con $v_2$) en serie; en la figura 6.81b), la fuente $i_s$ alimenta $L_1$ (con $i_1$) y $L_2$ (con $i_2$) en paralelo.
Las corrientes iniciales son nulas.
Se piden las reglas del divisor inductivo de tensión y de corriente.

*Ecuaciones.*
En serie, la corriente $i$ es común y cada tensión es $v_k = L_k\,di/dt$; la LTK da

$$
v_s = v_1 + v_2 = (L_1 + L_2)\,\frac{di}{dt}
$$

En paralelo, la tensión $v$ es común y, con corrientes iniciales nulas, $i_k = \frac{1}{L_k}\int_0^t v\,d\tau$; la LCK da

$$
i_s = i_1 + i_2 = \left(\frac{1}{L_1} + \frac{1}{L_2}\right)\int_0^t v\,d\tau = \frac{L_1 + L_2}{L_1 L_2}\int_0^t v\,d\tau
$$

*Solución.*
a) Con $di/dt = v_s/(L_1 + L_2)$:

$$
v_1 = \frac{L_1}{L_1 + L_2}\,v_s,
\qquad
v_2 = \frac{L_2}{L_1 + L_2}\,v_s
$$

b) Con $\int_0^t v\,d\tau = \dfrac{L_1 L_2}{L_1 + L_2}\,i_s$:

$$
i_1 = \frac{1}{L_1} \cdot \frac{L_1 L_2}{L_1 + L_2}\,i_s = \frac{L_2}{L_1 + L_2}\,i_s,
\qquad
i_2 = \frac{L_1}{L_1 + L_2}\,i_s
$$

*Verificación.*
Las partes suman el total: $v_1 + v_2 = v_s$ e $i_1 + i_2 = i_s$.
Con $L_1 = 2\,\text{H}$ y $L_2 = 6\,\text{H}$, a) da $v_1 = v_s/4$ y b) $i_1 = 3i_s/4$: el reactor menor toma la menor tensión en serie y la mayor corriente en paralelo, como un resistor.
En b) la condición inicial nula importa: con corrientes iniciales que no guarden la proporción $L_2 : L_1$, cada $i_k$ arrastra su propio valor inicial y la regla sólo vale para los incrementos.
