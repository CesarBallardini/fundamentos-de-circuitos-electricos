*Planteo.*
En la figura 6.92a), la fuente $v_i$ llega por $R_i$ a la entrada inversora, y de la salida a esa entrada están $R_f$ y $C$ en paralelo; la entrada no inversora va a tierra.
Con $R_i = R_f = 1\,\text{M}\Omega$ y $C = 1\,\mu\text{F}$, la salida es el triángulo de la figura 6.92b): sube de 0 a 4 V en 1 s, baja a $-4\,\text{V}$ en 3 s y vuelve a 0 en 4 s.
Se pide la tensión de entrada que la produce.

*Ecuaciones.*
LCK en la tierra virtual:

$$
\frac{v_i}{R_i} + \frac{v_o}{R_f} + C\,\frac{dv_o}{dt} = 0
\quad\Rightarrow\quad
v_i = -\frac{R_i}{R_f}\,v_o - R_iC\,\frac{dv_o}{dt} = -v_o - \frac{dv_o}{dt}
$$

porque $R_i/R_f = 1$ y $R_iC = 1\,\text{s}$.

*Solución.*
En $0 < t < 1$: $v_o = 4t$, pendiente 4:

$$
v_i = -4t - 4\,\text{V}
$$

En $1 < t < 3$: $v_o = 8 - 4t$, pendiente $-4$:

$$
v_i = -(8 - 4t) + 4 = 4t - 4\,\text{V}
$$

En $3 < t < 4$: $v_o = 4t - 16$, pendiente 4:

$$
v_i = -(4t - 16) - 4 = 12 - 4t\,\text{V}
$$

En $t = 1\,\text{s}$ la entrada salta de $-8$ a 0 V y en $t = 3\,\text{s}$ de 8 a 0 V: saltos de 8 V donde cambia la pendiente de la salida.

*Verificación.*
Con esa entrada, la ecuación del circuito, $dv_o/dt = -v_o - v_i$, da en el primer tramo $-4t - (-4t - 4) = 4$, en el segundo $-(8 - 4t) - (4t - 4) = -4$ y en el tercero $-(4t - 16) - (12 - 4t) = 4$: las pendientes del triángulo, que con $v_o(0) = 0$ lo reproducen.
