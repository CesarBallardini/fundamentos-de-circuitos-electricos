*Planteo.*
En la figura 6.56, el terminal $a$ está al pie de la vertical izquierda y el $b$ al pie de la derecha; los lados oblicuos se leen como cables sin elementos.
El vértice izquierdo une así el terminal $a$ con la esquina superior izquierda, y el derecho une $b$ con la esquina superior derecha.
Se llama $M_L$ al nodo central de la vertical izquierda y $M_R$ al de la derecha.
Se pide la capacitancia equivalente en $a$-$b$.

*Ecuaciones.*
Con esa lectura, entre $a$ y $M_L$ quedan en paralelo el de 10 µF, el de 35 µF y el de 15 µF; entre $M_R$ y $b$, el de 10 µF, el de 5 µF y el de 15 µF; entre $M_L$ y $M_R$, el de 20 µF; y el de 40 µF une directamente $a$ con $b$:

$$
C_{eq} = 40 + \left(\frac{1}{C_{aL}} + \frac{1}{20} + \frac{1}{C_{Rb}}\right)^{-1}
$$

*Solución.*
$C_{aL} = 10 + 35 + 15 = 60\,\mu\text{F}$ y $C_{Rb} = 10 + 5 + 15 = 30\,\mu\text{F}$:

$$
\frac{1}{60} + \frac{1}{20} + \frac{1}{30} = \frac{1 + 3 + 2}{60} = \frac{1}{10}\,\mu\text{F}^{-1}
$$

$$
C_{eq} = 40 + 10 = 50\,\mu\text{F}
$$

*Verificación.*
Con 6 V en $a$-$b$, el camino central lleva una carga común de 60 µC: 1 V sobre el grupo de 60 µF, 3 V sobre el de 20 µF y 2 V sobre el de 30 µF, que suman 6 V; con los 240 µC del de 40 µF, la carga total es 300 µC, es decir 50 µF.
