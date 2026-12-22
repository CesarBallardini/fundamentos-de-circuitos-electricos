*Planteo.*
La figura 5.81 muestra tres amplificadores de diferencia; en los tres $v_i$ es la tensión entre los dos bornes de entrada, con la polaridad marcada, y el amplificador es ideal.
a) Es el básico: $R_1$ en cada entrada, $R_2$ de la entrada inversora a la salida y $R_2$ de la no inversora a tierra; el + de $v_i$ está en el borne que va a la entrada no inversora.
b) Cada $R_1$ está partida en dos mitades $R_1/2$, y $R_G$ une los puntos medios $x$ (rama de la entrada inversora) e $y$ (rama de la no inversora); la polaridad de $v_i$ es la de a).
c) $R_1$ en cada entrada; cada $R_2$ está partida en dos mitades $R_2/2$, y $R_G$ une el punto medio $u$ de la realimentación con el punto medio $w$ de la rama a tierra; el + de $v_i$ está en el borne que va a la entrada inversora.
Se pide demostrar la ganancia $v_o/v_i$ de cada uno.

*Ecuaciones.*
En los tres casos $v_n = v_p = u_0$.
a) Con $v_t$ en el borne de la entrada inversora y $v_b = v_t + v_i$ en el otro, la LCK en las dos entradas da

$$
\frac{v_b - u_0}{R_1} = \frac{u_0}{R_2},
\qquad
\frac{v_t - u_0}{R_1} = \frac{u_0 - v_o}{R_2}
$$

b) Con $a = R_1/2$ y $k = a/R_2$, la LCK en $p$ y en $n$ da $v_y = u_0(1 + k)$ y $v_x = u_0(1 + k) - k\,v_o$, y la LCK en los puntos medios:

$$
\frac{v_t - v_x}{a} = \frac{v_x - v_y}{R_G} + \frac{v_x - u_0}{a},
\qquad
\frac{v_b - v_y}{a} = \frac{v_y - v_x}{R_G} + \frac{v_y - u_0}{a}
$$

c) Con $b = R_2/2$, $v_t$ en el borne de la entrada inversora y $v_b = v_t - v_i$ en el otro, la LCK en $p$ y en $n$ da $v_w = u_0 - b\,(v_b - u_0)/R_1$ y $v_u = u_0 - b\,(v_t - u_0)/R_1$, y la LCK en $w$ y en $u$:

$$
\frac{u_0 - v_w}{b} + \frac{v_u - v_w}{R_G} = \frac{v_w}{b},
\qquad
\frac{u_0 - v_u}{b} = \frac{v_u - v_w}{R_G} + \frac{v_u - v_o}{b}
$$

*Solución.*
a) La primera ecuación da $u_0 = v_b R_2/(R_1 + R_2)$ y la segunda, $v_o = u_0\,(1 + R_2/R_1) - (R_2/R_1)\,v_t$:

$$
v_o = \frac{R_2}{R_1}\,(v_b - v_t)
\quad\Rightarrow\quad
\frac{v_o}{v_i} = \frac{R_2}{R_1}
$$

b) Al restar la ecuación de $x$ de la de $y$, con $d = v_y - v_x = k\,v_o$ y $v_b - v_t = v_i$:

$$
\frac{v_i - d}{a} = \frac{2d}{R_G} + \frac{d}{a}
\quad\Rightarrow\quad
d = \frac{v_i}{2\,(1 + a/R_G)}
$$

y como $v_o = d/k = d\,R_2/a$:

$$
\frac{v_o}{v_i} = \frac{R_2}{2a\,(1 + a/R_G)} = \frac{R_2}{R_1}\,\frac{1}{1 + R_1/(2R_G)}
$$

c) Las dos expresiones de la LCK en $p$ y en $n$ dan $v_u - v_w = -b\,v_i/R_1$, $(u_0 - v_w)/b = (v_b - u_0)/R_1$ y $(u_0 - v_u)/b = (v_t - u_0)/R_1$.
Al restar la ecuación de $w$ de la de $u$:

$$
\frac{v_i}{R_1}\left(1 + \frac{2b}{R_G}\right) = \frac{v_u - v_w - v_o}{b} = -\frac{v_i}{R_1} - \frac{v_o}{b}
$$

$$
\frac{v_o}{v_i} = -\frac{2b}{R_1}\left(1 + \frac{b}{R_G}\right) = -\frac{R_2}{R_1}\left(1 + \frac{R_2}{2R_G}\right)
$$

En c) la figura pone el + de $v_i$ en la entrada que va a la entrada inversora, por eso resulta el signo menos; con $v_i$ medida al revés, como en a) y b), vale la expresión positiva que da el enunciado.

*Verificación.*
Casos límite: con $R_G \to \infty$ (sin $R_G$), b) y c) vuelven a la ganancia $R_2/R_1$ de a), en módulo; con $R_G$ finita, en b) la ganancia baja y en c) sube.
Con $R_1 = 10\,\text{k}\Omega$, $R_2 = 30\,\text{k}\Omega$ y $R_G = 5\,\text{k}\Omega$, las fórmulas dan 3, $3/(1 + 1) = 1.5$ y $-3\,(1 + 3) = -12$.
La prueba de la respuesta simula los tres circuitos en ngspice con esos valores y obtiene las mismas ganancias.
