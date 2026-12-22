*Planteo.*
Se toma como referencia el conductor inferior y se llaman $T$ al conductor superior, y $ML$, $MC$ y $MR$ a los nodos de la fila del medio, de izquierda a derecha.
Las polaridades: 3 V con el $+$ en $T$ y el $-$ en $ML$; 4 V con el $-$ en $ML$ y el $+$ abajo; $V_3$ con el $+$ en $ML$ y el $-$ en $MC$; $V_1$ con el $+$ en $T$ y el $-$ en $MC$; $V_4$ con el $+$ en $MC$; 2 V con el $+$ en $MC$ y el $-$ en $MR$; $V_2$ con el $-$ en $T$ y el $+$ en $MR$; 5 V con el $+$ en $MR$.
La LTK da el potencial de cada nodo recorriendo elementos de tensión conocida desde la referencia, y cada tensión pedida es una diferencia de potenciales.

*Ecuaciones.*

$$
v_{MR} = 5,
\qquad
v_{MC} = v_{MR} + 2,
\qquad
v_{ML} = -4,
\qquad
v_T = v_{ML} + 3
$$

$$
V_1 = v_T - v_{MC},
\qquad
V_2 = v_{MR} - v_T,
\qquad
V_3 = v_{ML} - v_{MC},
\qquad
V_4 = v_{MC}
$$

*Solución.*
Los potenciales son $v_{MR} = 5\,\text{V}$, $v_{MC} = 7\,\text{V}$, $v_{ML} = -4\,\text{V}$ y $v_T = -1\,\text{V}$, así que

$$
V_1 = -1 - 7 = -8\,\text{V},
\qquad
V_2 = 5 + 1 = 6\,\text{V},
\qquad
V_3 = -4 - 7 = -11\,\text{V},
\qquad
V_4 = 7\,\text{V}
$$

*Verificación.*
La LTK en las cuatro ventanas del dibujo, en sentido horario, con las tensiones obtenidas:

- arriba a la izquierda (3 V, $V_1$, $V_3$): $-3 + V_1 - V_3 = -3 - 8 + 11 = 0$;
- arriba a la derecha ($V_1$, $V_2$, 2 V): $-V_1 - V_2 - 2 = 8 - 6 - 2 = 0$;
- abajo a la izquierda (4 V, $V_3$, $V_4$): $4 + V_3 + V_4 = 4 - 11 + 7 = 0$;
- abajo a la derecha ($V_4$, 2 V, 5 V): $-V_4 + 2 + 5 = -7 + 2 + 5 = 0$.
