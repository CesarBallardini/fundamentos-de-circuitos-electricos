*Planteo.*
En el separador de frecuencias de la figura 14.108, la fuente $\mathbf{V}_i$ (el amplificador) llega por $R_i$ al nodo $a$, que tiene $C_1$ a tierra; la bobina $L$ lleva al nodo de salida, con $C_2$ y el altavoz $R_L$ a tierra, cuya tensión es $\mathbf{V}_o$.
Se pide $\mathbf{H}(\omega) = \mathbf{V}_o/\mathbf{V}_i$, con los elementos literales.

*Ecuaciones.*
La corriente de la bobina es la de $C_2$ y $R_L$, así que

$$
\mathbf{V}_a = \mathbf{V}_o + sL\,\mathbf{V}_o\left(\frac{1}{R_L} + sC_2\right) = \mathbf{V}_o\left(1 + \frac{sL}{R_L} + s^2LC_2\right)
$$

LCK en $a$:

$$
\frac{\mathbf{V}_i - \mathbf{V}_a}{R_i} = sC_1\mathbf{V}_a + \mathbf{V}_o\left(\frac{1}{R_L} + sC_2\right)
$$

*Solución.*
Al despejar y multiplicar por $R_L$,

$$
\frac{R_L\mathbf{V}_i}{\mathbf{V}_o} = (1 + sR_iC_1)(R_L + sL + s^2LC_2R_L) + R_i + sR_iR_LC_2
$$

$$
= (R_i + R_L) + s\left[L + R_iR_L(C_1 + C_2)\right] + s^2L(R_LC_2 + R_iC_1) + s^3R_iR_LLC_1C_2
$$

Con $s = j\omega$:

$$
\mathbf{H}(\omega) = \frac{R_L}{(R_i + R_L) - \omega^2L(R_LC_2 + R_iC_1) + j\omega\left[L + R_iR_L(C_1 + C_2) - \omega^2R_iR_LLC_1C_2\right]}
$$

un pasabajas de tercer orden.

*Verificación.*
Casos límite: en cd los capacitores son circuitos abiertos y la bobina un cortocircuito, y queda el divisor $R_L/(R_i + R_L)$, el valor de la fórmula en $\omega = 0$; a frecuencia muy alta la bobina se abre y los capacitores ponen a tierra los dos nodos: $\mathbf{H} \to 0$.
Con datos supuestos, $R_i = R_L = 8\,\Omega$, $L = 1\,\text{mH}$ y $C_1 = C_2 = 10\,\mu\text{F}$, en $\omega = 10^4\,\text{rad/s}$ la fórmula da $-j0.487805$, igual que las dos ecuaciones de nodo resueltas numéricamente.
