*Planteo.*
Se toma como referencia el nodo inferior izquierdo y se llaman $TL$ al nodo superior izquierdo, $TR$ al nodo superior central (al que llegan el resistor de $v_1$, el diagonal de $v_2$, el de $v_3$ y la fuente de 10 V) y $BR$ al nodo inferior derecho.
Las polaridades: 24 V con el $+$ en $TL$; $v_1$ con el $+$ en $TL$ y el $-$ en $TR$; $v_2$ con el $+$ en la referencia y el $-$ en $TR$; $v_3$ con el $+$ en $TR$ y el $-$ en $BR$; 10 V con el $+$ en $TR$ y el $-$ en $BR$; 12 V con el $-$ en la referencia y el $+$ en $BR$.
Los valores de los resistores no hacen falta: las fuentes fijan todos los potenciales.

*Ecuaciones.*

$$
v_{TL} = 24,
\qquad
v_{BR} = 12,
\qquad
v_{TR} = v_{BR} + 10
$$

$$
v_1 = v_{TL} - v_{TR},
\qquad
v_2 = 0 - v_{TR},
\qquad
v_3 = v_{TR} - v_{BR}
$$

*Solución.*
Con $v_{TR} = 22\,\text{V}$:

$$
v_1 = 24 - 22 = 2\,\text{V},
\qquad
v_2 = -22\,\text{V},
\qquad
v_3 = 10\,\text{V}
$$

La tensión $v_3$ es la de la fuente de 10 V, que está en paralelo con ese resistor.

*Verificación.*
Dos lazos recorridos en sentido horario con las tensiones obtenidas:
el de la fuente de 24 V, $v_1$ y $v_2$ da $-24 + v_1 - v_2 = -24 + 2 + 22 = 0$;
el de $v_2$, $v_3$ y la fuente de 12 V da $v_2 + v_3 + 12 = -22 + 10 + 12 = 0$.
