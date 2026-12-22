*Planteo.*
En la figura 6.72 todos los reactores valen 10 mH; el terminal superior está en la línea de arriba, $T$, y el inferior en la de abajo, $B$.
A la izquierda, un reactor va de $T$ a un nodo intermedio $M$ y otro de $M$ a $B$; el reactor horizontal une $M$ con el conductor vertical del centro, que baja desde $T$, así que también va de $M$ a $T$.
Del extremo inferior de ese conductor sale un reactor hacia $B$, y a la derecha hay otro reactor entre $T$ y $B$.
Se pide la inductancia equivalente.

*Ecuaciones.*
Los reactores se combinan como los resistores: en serie se suman y en paralelo

$$
\frac{1}{L_{eq}} = \sum_k \frac{1}{L_k}
$$

*Solución.*
Los dos reactores entre $T$ y $M$ están en paralelo: 5 mH; en serie con el de $M$ a $B$, 15 mH.
Esa rama queda en paralelo con los dos reactores de 10 mH entre $T$ y $B$:

$$
\frac{1}{L_{eq}} = \frac{1}{15} + \frac{1}{10} + \frac{1}{10} = \frac{4}{15}\,\text{mH}^{-1}
\quad\Rightarrow\quad
L_{eq} = 3.75\,\text{mH}
$$

*Verificación.*
Con una corriente que entra por $T$ y crece a 1 A/s, la tensión entre $T$ y $B$ es $3.75\,\text{mV}$.
Cada reactor de 10 mH entre $T$ y $B$ toma $3.75/10 = 0.375\,\text{A/s}$; la rama de 15 mH, $0.25\,\text{A/s}$; la suma, $0.375 + 0.375 + 0.25 = 1\,\text{A/s}$.
El análisis nodal de la red (pesos $1/L$) da $v_M = 2.5\,\text{mV}$: el reactor de $M$ a $B$ toma $0.25\,\text{A/s}$, lo mismo que llega por los dos de $T$ a $M$, $2 \cdot (3.75 - 2.5)/10 = 0.25\,\text{A/s}$.
