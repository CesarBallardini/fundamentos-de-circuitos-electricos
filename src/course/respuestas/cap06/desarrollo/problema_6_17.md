*Planteo.*
Se pide la capacitancia equivalente, vista desde los terminales de la izquierda, de las tres redes de la figura 6.51.
En a), el capacitor de 4 F en serie llega a un nodo del que bajan el de 3 F, el de 6 F y el lazo de la derecha, que pone en serie el de 12 F y el de 4 F inferior.
En b), el de 5 F está entre los terminales, y el de 6 F en serie lleva a un nodo con el de 4 F y el de 2 F hacia la línea inferior.
En c), el de 2 F en serie, el grupo de 3 F en serie con 6 F, en paralelo con 4 F, y el de 3 F quedan todos en serie.

*Ecuaciones.*
Se reduce desde el extremo alejado de los terminales, con

$$
C_{serie} = \left(\sum_k \frac{1}{C_k}\right)^{-1}, \qquad C_{paralelo} = \sum_k C_k
$$

*Solución.*
a) El lazo de la derecha da $12 \cdot 4/16 = 3\,\text{F}$; con el de 3 F y el de 6 F en paralelo, $3 + 6 + 3 = 12\,\text{F}$; en serie con el de 4 F:

$$
C_{eq} = \frac{4 \cdot 12}{4 + 12} = 3\,\text{F}
$$

b) El de 4 F y el de 2 F en paralelo dan 6 F; en serie con el de 6 F, 3 F; en paralelo con el de 5 F:

$$
C_{eq} = 5 + 3 = 8\,\text{F}
$$

c) La rama de 3 F y 6 F en serie vale 2 F; con el de 4 F en paralelo, 6 F; en serie con los de 2 F y 3 F:

$$
\frac{1}{C_{eq}} = \frac{1}{2} + \frac{1}{6} + \frac{1}{3} = 1\,\text{F}^{-1}
\quad\Rightarrow\quad
C_{eq} = 1\,\text{F}
$$

*Verificación.*
Con 1 V en los terminales de a), la carga se conserva en el nodo interno: $4(1 - v_x) = 12\,v_x$ da $v_x = 0.25\,\text{V}$ y una carga de entrada de $4 \cdot 0.75 = 3\,\text{C}$, o sea 3 F.
En c), con 1 V la carga común es 1 C: 0.5 V sobre el de 2 F, $1/6\,\text{V}$ sobre el grupo de 6 F y $1/3\,\text{V}$ sobre el de 3 F, que suman 1 V.
