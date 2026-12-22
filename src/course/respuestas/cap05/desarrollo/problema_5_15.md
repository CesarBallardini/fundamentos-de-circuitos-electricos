*Planteo.*
En la figura 5.54 la fuente $i_s$ inyecta su corriente en la entrada inversora, y la realimentación es una red en T: $R_1$ de la entrada inversora al nodo central $T$, $R_2$ de $T$ a tierra y $R_3$ de $T$ a la salida.
La entrada no inversora está a tierra; con el amplificador ideal, $v_n = 0$ y no entra corriente por las entradas.
Se pide la transresistencia $v_o/i_s$, en general y con $R_1 = 20\,\text{k}\Omega$, $R_2 = 25\,\text{k}\Omega$ y $R_3 = 40\,\text{k}\Omega$.

*Ecuaciones.*
La corriente $i_s$ sigue entera por $R_1$, de la entrada inversora hacia $T$:

$$
v_T = 0 - R_1 i_s = -R_1 i_s
$$

LCK en $T$: lo que llega por $R_1$ sale por $R_2$ y por $R_3$:

$$
i_s = \frac{v_T}{R_2} + \frac{v_T - v_o}{R_3}
$$

*Solución.*
a) Al despejar $v_o$ y reemplazar $v_T$:

$$
v_o = v_T\left(1 + \frac{R_3}{R_2}\right) - R_3 i_s = -i_s\left(R_1 + \frac{R_1 R_3}{R_2} + R_3\right)
\quad\Rightarrow\quad
\frac{v_o}{i_s} = -\left(R_1 + R_3 + \frac{R_1 R_3}{R_2}\right)
$$

b)

$$
\frac{v_o}{i_s} = -\left(20 + 40 + \frac{20 \cdot 40}{25}\right)\text{k}\Omega = -(60 + 32)\,\text{k}\Omega = -92\,\text{k}\Omega
$$

*Verificación.*
Otro método: la T se transforma en una Δ; la rama de la Δ entre la entrada inversora y la salida vale $(R_1R_2 + R_2R_3 + R_3R_1)/R_2 = (500 + 1000 + 800)/25 = 92\,\text{k}\Omega$.
Las otras dos ramas quedan, una, entre la entrada inversora y tierra, ambas a 0 V, sin corriente, y la otra entre la salida y tierra, alimentada por el amplificador; así el circuito es un conversor de corriente en tensión con $v_o = -92\,\text{k}\Omega \cdot i_s$.
Caso límite: con $R_2 \to \infty$ la T se reduce a $R_1 + R_3$ en serie, y la fórmula da $-(R_1 + R_3)$.
