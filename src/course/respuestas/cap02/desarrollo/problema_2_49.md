*Planteo.*
Cada red es una delta entre los terminales $a$, $b$ y $c$: en a) los tres lados de 12 Ω; en b), 60 Ω entre $a$ y $b$, 10 Ω entre $b$ y $c$ y 30 Ω entre $c$ y $a$.
Con la notación del libro, cada lado se nombra por el terminal opuesto: en b), $R_a = 10\,\Omega$ (entre $b$ y $c$), $R_b = 30\,\Omega$ (entre $c$ y $a$) y $R_c = 60\,\Omega$ (entre $a$ y $b$).
Se pide la estrella equivalente, con los brazos $R_1$, $R_2$ y $R_3$ en $a$, $b$ y $c$.

*Ecuaciones.*
Cada brazo es el producto de los dos lados que llegan a su terminal dividido por la suma de los tres lados:

$$
R_1 = \frac{R_b R_c}{R_a + R_b + R_c},
\qquad
R_2 = \frac{R_c R_a}{R_a + R_b + R_c},
\qquad
R_3 = \frac{R_a R_b}{R_a + R_b + R_c}
$$

*Solución.*
En a), cada brazo vale $12 \cdot 12/36 = 4\,\Omega$.
En b), la suma de los lados es $10 + 30 + 60 = 100\,\Omega$:

$$
R_1 = \frac{30 \cdot 60}{100} = 18\,\Omega,
\qquad
R_2 = \frac{60 \cdot 10}{100} = 6\,\Omega,
\qquad
R_3 = \frac{10 \cdot 30}{100} = 3\,\Omega
$$

*Verificación.*
Resistencia entre cada par de terminales con el tercero abierto, en b):
entre $a$ y $b$, la estrella da $18 + 6 = 24\,\Omega$ y la delta $60 \parallel (10 + 30) = 2400/100 = 24\,\Omega$;
entre $b$ y $c$, $6 + 3 = 9\,\Omega$ y $10 \parallel 90 = 900/100 = 9\,\Omega$;
entre $c$ y $a$, $3 + 18 = 21\,\Omega$ y $30 \parallel 70 = 2100/100 = 21\,\Omega$.
En a), $4 + 4 = 8\,\Omega$ y $12 \parallel 24 = 8\,\Omega$: una delta equilibrada pasa a una estrella de brazos $R_\Delta/3$.
