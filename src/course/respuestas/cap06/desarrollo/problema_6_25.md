*Planteo.*
Se piden las reglas del divisor para dos capacitores con condiciones iniciales nulas.
En la figura 6.59a, la fuente $v_s$ alimenta $C_1$ en serie con $C_2$, con $v_1$ ($+$ a la izquierda) sobre $C_1$ y $v_2$ ($+$ arriba) sobre $C_2$.
En la figura 6.59b, la fuente de corriente $i_s$ alimenta $C_1$ y $C_2$ en paralelo, recorridos hacia abajo por $i_1$ e $i_2$.

*Ecuaciones.*
a) Por los dos capacitores en serie circula la misma corriente, y con cargas iniciales nulas acumulan la misma carga $q$; la LTK da $v_1 + v_2 = v_s$:

$$
\frac{q}{C_1} + \frac{q}{C_2} = v_s
$$

b) Los dos capacitores en paralelo tienen la misma tensión $v$, y la LCK da $i_1 + i_2 = i_s$:

$$
C_1\,\frac{dv}{dt} + C_2\,\frac{dv}{dt} = i_s
$$

*Solución.*
a)

$$
q = \frac{C_1 C_2}{C_1 + C_2}\,v_s,
\qquad
v_1 = \frac{q}{C_1} = \frac{C_2}{C_1 + C_2}\,v_s,
\qquad
v_2 = \frac{q}{C_2} = \frac{C_1}{C_1 + C_2}\,v_s
$$

b)

$$
\frac{dv}{dt} = \frac{i_s}{C_1 + C_2},
\qquad
i_1 = C_1\,\frac{dv}{dt} = \frac{C_1}{C_1 + C_2}\,i_s,
\qquad
i_2 = \frac{C_2}{C_1 + C_2}\,i_s
$$

*Verificación.*
Las partes suman el total: $v_1 + v_2 = v_s$ e $i_1 + i_2 = i_s$.
Caso límite: con $C_2 \to \infty$ (que se comporta como un cortocircuito), $v_1 \to v_s$ y $v_2 \to 0$, y en b) toda la corriente va por $C_2$.
Las reglas son las inversas de las de los resistores: la tensión mayor cae en el capacitor menor, y la corriente mayor va por el capacitor mayor.
