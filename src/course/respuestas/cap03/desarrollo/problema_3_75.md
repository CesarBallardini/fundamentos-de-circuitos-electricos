*Planteo.*
Es el circuito del problema 3.58, que se describe a ngspice con una línea por elemento.
Los nodos son los del desarrollo de ese problema: $P$ y $Q$ a la izquierda y a la derecha de la circunferencia, $C$ el centro y $B$ el nodo inferior, que se toma como referencia (nodo 0).
La lista tiene los tres arcos de 30 Ω ($P$–$Q$, $P$–$B$, $Q$–$B$), los dos resistores de 10 Ω ($P$–$C$, $Q$–$C$) y la fuente `V120 c 0 DC 120`, con el $+$ en $C$.
ngspice no da corrientes de lazo: el análisis `.op` da las tensiones de nodo, y las corrientes de lazo se obtienen de las ramas que recorre un solo lazo, los arcos.
$i_1$ sube por el arco izquierdo, $i_2$ recorre el arco superior de $P$ a $Q$ e $i_3$ baja por el arco derecho:

$$
i_1 = -\frac{v_P}{30},
\qquad
i_2 = \frac{v_P - v_Q}{30},
\qquad
i_3 = \frac{v_Q}{30}
$$

*Ecuaciones.*
ngspice resuelve las ecuaciones nodales; con $v_C = 120\,\text{V}$ fijado por la fuente, son las LCK en $P$ y en $Q$, multiplicadas por 30:

$$
5 v_P - v_Q = 360,
\qquad
-v_P + 5 v_Q = 360
$$

*Solución.*
La suma da $4(v_P + v_Q) = 720$ y la resta, $6(v_P - v_Q) = 0$: $v_P = v_Q = 90\,\text{V}$, que es lo que informa ngspice.
Entonces

$$
i_1 = -3\,\text{A},
\qquad
i_2 = 0,
\qquad
i_3 = 3\,\text{A}
$$

*Verificación.*
El análisis de lazos del problema 3.58 da las mismas tres corrientes.
Balance de potencia: por la fuente suben $i_3 - i_1 = 6\,\text{A}$ y entrega $120 \cdot 6 = 720\,\text{W}$; los arcos laterales absorben $2 \cdot 90^2/30 = 540\,\text{W}$ y los resistores de 10 Ω, $2 \cdot 30^2/10 = 180\,\text{W}$.
