*Planteo.*
En la figura 1.30 hay dos nodos: el conductor superior y el inferior, que se toma como referencia.
Entre ellos hay tres ramas: la fuente de 4 A, que empuja su corriente hacia arriba y tiene 9 V con el $+$ arriba; el elemento central, con 1 A hacia abajo y 9 V con el $+$ arriba; y la rama derecha, por la que baja $I$ a través de un elemento de 3 V ($+$ arriba) en serie con una fuente de 6 V ($+$ arriba).
Se pide $I$.

*Ecuaciones.*
LCK en el nodo superior: la corriente que entra por la fuente es igual a la que sale por las otras dos ramas.

$$
4 = 1 + I
$$

*Solución.*

$$
I = 4 - 1 = 3\,\text{A}
$$

*Verificación.*
LTK en la rama derecha: las tensiones de sus dos elementos suman $3 + 6 = 9\,\text{V}$, la tensión entre los dos nodos que marcan las otras ramas.
Balance de potencia: la fuente de 4 A entrega $9 \cdot 4 = 36\,\text{W}$; absorben el elemento central $9 \cdot 1 = 9\,\text{W}$, el de 3 V $3 \cdot 3 = 9\,\text{W}$ y la fuente de 6 V, por la que $I$ entra por el terminal $+$, $6 \cdot 3 = 18\,\text{W}$: en total, 36 W.
La simulación de la pestaña SPICE de la caja de código da la misma corriente.
