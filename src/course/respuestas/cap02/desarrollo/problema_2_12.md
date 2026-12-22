*Planteo.*
Se toma como referencia el conductor inferior y se llaman $a$ al terminal superior del elemento de 20 V, $b$ al nodo entre los elementos de 25 V y de 10 V (del que sale hacia arriba la rama del de 15 V), $c$ al nodo entre el de 10 V y $v_2$ (arriba de $v_1$) y $d$ al nodo de la derecha, arriba de $v_3$.
Las polaridades: 20 V con el $+$ en $a$; 25 V con el $-$ en $a$ y el $+$ en $b$; 10 V con el $+$ en $b$ y el $-$ en $c$; 15 V con el $+$ en $b$ y el $-$ en $d$; $v_1$ con el $+$ en $c$; $v_2$ con el $+$ en $c$ y el $-$ en $d$; $v_3$ con el $+$ en $d$.
La LTK permite obtener el potencial de cada nodo recorriendo elementos de tensión conocida desde la referencia.

*Ecuaciones.*

$$
v_a = 20,
\qquad
v_b = v_a + 25,
\qquad
v_c = v_b - 10,
\qquad
v_d = v_b - 15
$$

y las tensiones pedidas son $v_1 = v_c$, $v_2 = v_c - v_d$ y $v_3 = v_d$.

*Solución.*
$v_b = 45\,\text{V}$, $v_c = 35\,\text{V}$ y $v_d = 30\,\text{V}$, así que

$$
v_1 = 35\,\text{V},
\qquad
v_2 = 35 - 30 = 5\,\text{V},
\qquad
v_3 = 30\,\text{V}
$$

*Verificación.*
Dos lazos que no se usaron, recorridos en sentido horario:
el formado por los elementos de 15 V, $v_2$ y 10 V da $15 - v_2 - 10 = 15 - 5 - 10 = 0$;
el formado por $v_1$, $v_2$ y $v_3$ con el conductor inferior da $-v_1 + v_2 + v_3 = -35 + 5 + 30 = 0$.
