*Planteo.*
Cada red es una estrella con los brazos $R_1$, $R_2$ y $R_3$ en los terminales $a$, $b$ y $c$: en a) los tres de 10 Ω; en b), $R_1 = 30\,\Omega$, $R_2 = 20\,\Omega$ y $R_3 = 50\,\Omega$.
Se pide la delta equivalente, con la notación del libro: $R_a$ es el lado entre $b$ y $c$ (opuesto a $a$), $R_b$ el lado entre $c$ y $a$, y $R_c$ el lado entre $a$ y $b$.

*Ecuaciones.*
Cada lado de la delta es la suma de los productos de a pares de los brazos dividida por el brazo opuesto:

$$
R_a = \frac{R_1R_2 + R_2R_3 + R_3R_1}{R_1},
\qquad
R_b = \frac{R_1R_2 + R_2R_3 + R_3R_1}{R_2},
\qquad
R_c = \frac{R_1R_2 + R_2R_3 + R_3R_1}{R_3}
$$

*Solución.*
En a), la suma de productos es $3 \cdot 10 \cdot 10 = 300\,\Omega^2$, y los tres lados valen

$$
R_a = R_b = R_c = \frac{300}{10} = 30\,\Omega
$$

En b), la suma es $30 \cdot 20 + 20 \cdot 50 + 50 \cdot 30 = 600 + 1000 + 1500 = 3100\,\Omega^2$:

$$
R_a = \frac{3100}{30} = 103.33\,\Omega,
\qquad
R_b = \frac{3100}{20} = 155\,\Omega,
\qquad
R_c = \frac{3100}{50} = 62\,\Omega
$$

*Verificación.*
Las dos redes tienen que presentar la misma resistencia entre cada par de terminales con el tercero abierto.
En b), entre $a$ y $b$ la estrella da $30 + 20 = 50\,\Omega$ y la delta $62 \parallel (155 + 103.33) = 62 \cdot 258.33/320.33 = 50\,\Omega$.
Entre $b$ y $c$: $20 + 50 = 70\,\Omega$ y $103.33 \parallel (62 + 155) = 103.33 \cdot 217/320.33 = 70\,\Omega$.
Entre $c$ y $a$: $50 + 30 = 80\,\Omega$ y $155 \parallel (62 + 103.33) = 155 \cdot 165.33/320.33 = 80\,\Omega$.
En a), $10 + 10 = 20\,\Omega$ y $30 \parallel 60 = 20\,\Omega$; una estrella equilibrada pasa a una delta de lados $3R_Y$.
