*Planteo.*
En la figura 10.56, la fuente de $120\angle -15^\circ\,\text{V}$ ($+$ arriba) llega al nodo $\mathbf{V}$ a través del resistor de 40 Ω y la reactancia de $j20\,\Omega$ en serie.
De ese nodo bajan a tierra la fuente de $6\angle 30^\circ\,\text{A}$ (flecha hacia abajo), la reactancia de $-j30\,\Omega$ y el resistor de 50 Ω.
Se pide $\mathbf{V}$ con el análisis nodal.

*Ecuaciones.*
La LCK en el nodo, con la corriente que llega por la rama serie igual a la suma de las que bajan:

$$
\frac{120\angle -15^\circ - \mathbf{V}}{40 + j20} = 6\angle 30^\circ + \frac{\mathbf{V}}{-j30} + \frac{\mathbf{V}}{50}
$$

*Solución.*
$1/(40 + j20) = 0.02 - j0.01\,\text{S}$, $120\angle -15^\circ/(40 + j20) = 2.00764 - j1.78028\,\text{A}$ y $6\angle 30^\circ = 5.19615 + j3\,\text{A}$.
La admitancia total del nodo es $0.02 - j0.01 + j0.0333333 + 0.02 = 0.04 + j0.0233333\,\text{S}$, así que

$$
\mathbf{V} = \frac{2.00764 - j1.78028 - 5.19615 - j3}{0.04 + j0.0233333} = -111.488 - j54.4721 = 124.084\angle -153.96^\circ\,\text{V}
$$

*Verificación.*
Transformación de fuentes: la fuente de tensión con su rama serie equivale a $2.00764 - j1.78028\,\text{A}$ en paralelo con $40 + j20\,\Omega$; la corriente neta que entra en el nodo, $-3.18851 - j4.78028\,\text{A}$, por la impedancia total $(40 + j20) \parallel (-j30) \parallel 50$ da el mismo $\mathbf{V}$.
Balance de potencia media: la corriente de la rama serie es $4.78212 - j1.80572\,\text{A}$; la fuente de tensión entrega $305.192\,\text{W}$ y la de corriente, que absorbe $\tfrac{1}{2}\mathbf{V}(6\angle 30^\circ)^* = -371.363 + j25.7096\,\text{VA}$, entrega 371.363 W.
Los resistores disipan $\tfrac{1}{2} \cdot 40 \cdot 5.11169^2 + \tfrac{1}{2} \cdot 124.084^2/50 = 676.555\,\text{W}$, la suma de las dos.
La netlist de la caja simula el circuito y da el mismo fasor.
