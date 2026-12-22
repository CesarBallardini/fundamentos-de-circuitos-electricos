*Planteo.*
La red de la figura 6.60 es un puente entre el terminal superior $T$ y el inferior $B$: del nodo izquierdo $L$ suben el de 40 µF a $T$ y bajan el de 10 µF a $B$; del nodo derecho $R$, el de 50 µF a $T$ y el de 20 µF a $B$; el de 30 µF une $L$ con $R$.
Se pide la capacitancia equivalente entre $T$ y $B$.
El puente no está equilibrado ($40/10 \ne 50/20$), así que el de 30 µF lleva carga y la red no se reduce en serie-paralelo.

*Ecuaciones.*
Con 1 V en $T$ y $B$ como referencia, la carga neta de los nodos $L$ y $R$, inicialmente descargados, es nula (análisis nodal con las capacitancias como pesos):

$$
\begin{aligned}
(40 + 10 + 30)\,v_L - 30\,v_R &= 40 \\
-30\,v_L + (50 + 20 + 30)\,v_R &= 50
\end{aligned}
$$

*Solución.*
De la primera, $v_L = (40 + 30v_R)/80$; en la segunda, $88.75\,v_R = 65$:

$$
v_R = 0.732394\,\text{V}, \qquad v_L = 0.774648\,\text{V}
$$

La carga que entra por $T$ es la capacitancia buscada:

$$
C_{eq} = 40\,(1 - 0.774648) + 50\,(1 - 0.732394) = 9.01408 + 13.38028 = 22.394\,\mu\text{F}
$$

*Verificación.*
Transformación delta-estrella del triángulo $T$-$L$-$R$ (40, 30 y 50 µF): con la suma de productos $40 \cdot 30 + 30 \cdot 50 + 50 \cdot 40 = 4700$, cada rama de la estrella es esa suma dividida por la capacitancia opuesta: 156.667 µF hacia $T$, 94 µF hacia $L$ y 117.5 µF hacia $R$.
Entonces $94$ en serie con 10 da 9.03846, $117.5$ en serie con 20 da 17.0909; su paralelo, 26.1294, en serie con 156.667 da $C_{eq} = 22.394\,\mu\text{F}$.
