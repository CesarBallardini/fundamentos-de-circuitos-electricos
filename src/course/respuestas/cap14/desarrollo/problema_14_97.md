*Planteo.*
En el separador de frecuencias de la figura 14.109, la fuente $\mathbf{V}_i$ (el amplificador) llega por $R_i$ y $C_1$ en serie al nodo $a$, que tiene la bobina $L$ a tierra; $C_2$ lleva al altavoz $R_L$, cuya tensión es $\mathbf{V}_o$.
Se pide $\mathbf{H}(\omega) = \mathbf{V}_o/\mathbf{V}_i$, con los elementos literales.

*Ecuaciones.*
La corriente de $C_2$ es la de $R_L$, así que $\mathbf{V}_a = \mathbf{V}_o[1 + 1/(sC_2R_L)]$.
LCK en $a$, con $\mathbf{Z}_i = R_i + 1/(sC_1) = (1 + sR_iC_1)/(sC_1)$:

$$
\frac{\mathbf{V}_i - \mathbf{V}_a}{\mathbf{Z}_i} = \frac{\mathbf{V}_a}{sL} + \frac{\mathbf{V}_o}{R_L}
\quad\Rightarrow\quad
\mathbf{V}_i = \mathbf{V}_a\left(1 + \frac{\mathbf{Z}_i}{sL}\right) + \frac{\mathbf{Z}_i}{R_L}\,\mathbf{V}_o
$$

*Solución.*
Al reemplazar $\mathbf{V}_a$ y multiplicar por $s^3LC_1C_2R_L$,

$$
s^3LC_1C_2R_L\,\frac{\mathbf{V}_i}{\mathbf{V}_o} = (1 + sC_2R_L)(s^2LC_1 + sR_iC_1 + 1) + s^2LC_2(1 + sR_iC_1)
$$

y, ordenado por potencias de $s$,

$$
\mathbf{H}(s) = \frac{s^3LC_1C_2R_L}{s^3LC_1C_2(R_i + R_L) + s^2\left[L(C_1 + C_2) + R_iR_LC_1C_2\right] + s(R_iC_1 + R_LC_2) + 1},
\qquad
s = j\omega
$$

un pasaaltas de tercer orden.

*Verificación.*
Casos límite: en cd los capacitores son circuitos abiertos y $\mathbf{H}(0) = 0$; a frecuencia muy alta son cortocircuitos y la bobina un circuito abierto, y queda el divisor $R_L/(R_i + R_L)$, el cociente de los términos en $s^3$.
Con datos supuestos, $R_i = R_L = 8\,\Omega$, $L = 1\,\text{mH}$ y $C_1 = C_2 = 10\,\mu\text{F}$, en $\omega = 10^4\,\text{rad/s}$ la fórmula da $j0.487805$, igual que las tres ecuaciones de nodo resueltas numéricamente; es el conjugado del valor del pasabajas del problema 14.96 con los mismos datos, porque en esa frecuencia $\omega L = 1/(\omega C) = 10\,\Omega$ y las dos escaleras sólo difieren en el signo de cada reactancia.
