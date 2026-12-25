*Planteo.*
En la figura 13.109, la fuente de cd $V_o$ envía $i_1(t)$ por el resistor $R$ al primario de un transformador ideal $1:n$, con el punto arriba.
El secundario, con el punto abajo, está conectado a la fuente $V_m\cos\omega t$ ($+$ arriba); $i_2(t)$ entra al secundario por su borne superior.
Se piden $i_1(t)$ e $i_2(t)$.

*Ecuaciones.*
Por superposición, cada fuente por separado.
La cd: un transformador real no transmite corriente continua y su devanado es un cortocircuito para ella, así que sólo circula $V_o/R$ en el primario.
La ca: el secundario tiene la tensión de la fuente, $V_m\cos\omega t$ con el $+$ arriba, es decir, $-V_m\cos\omega t$ con el $+$ en su punto; con el $+$ del primario en su punto,

$$
v_1 = \frac{v_2}{n} = -\frac{V_m}{n}\cos\omega t
$$

La fuente de cd se anula (cortocircuito) y la LTK del primario da $-R\,i_1 = v_1$.
$i_1$ entra por el punto del primario e $i_2$ por el borne sin punto del secundario, así que $i_2 = +i_1/n$.

*Solución.*

$$
i_1(t) = \frac{V_o}{R} + \frac{V_m}{nR}\cos\omega t,
\qquad
i_2(t) = \frac{V_m}{n^2R}\cos\omega t
$$

*Verificación.*
Caso $V_o = 0$: la resistencia $R$ reflejada al secundario es $n^2R$, y la fuente de ca ve sólo esa carga: $i_2 = V_m\cos\omega t/(n^2R)$, el mismo resultado.
Potencia promedio: las fuentes entregan $V_o^2/R$ (la cd) y $V_m^2/(2n^2R)$ (la ca), y el resistor disipa el promedio de $R\,i_1^2$, $V_o^2/R + V_m^2/(2n^2R)$, porque el término cruzado tiene promedio nulo.
El modelo ideal con fuentes controladas transmitiría también la cd ($i_2$ tendría un término $V_o/(nR)$), lo que no ocurre en un transformador real.
