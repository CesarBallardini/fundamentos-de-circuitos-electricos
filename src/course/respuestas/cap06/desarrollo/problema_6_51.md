*Planteo.*
En la figura 6.73, el reactor de 10 mH une directamente los terminales $a$ y $b$.
En paralelo con él, el reactor de 25 mH va de $a$ a un nodo $p$, y de $p$ a $b$ hay tres reactores en paralelo: 60 mH, 20 mH y 30 mH.
Se pide $L_{eq}$ entre $a$ y $b$.

*Ecuaciones.*
Reglas de serie (suma) y de paralelo (inversa de la suma de inversas).

*Solución.*
El grupo de tres reactores en paralelo vale

$$
\frac{1}{L_p} = \frac{1}{60} + \frac{1}{20} + \frac{1}{30} = \frac{1 + 3 + 2}{60} = \frac{1}{10}\,\text{mH}^{-1}
\quad\Rightarrow\quad
L_p = 10\,\text{mH}
$$

En serie con 25 mH da 35 mH, en paralelo con 10 mH:

$$
L_{eq} = \frac{35 \cdot 10}{35 + 10} = \frac{350}{45} = 7.7778\,\text{mH}
$$

*Verificación.*
Con una corriente que entra por $a$ y crece a 1 A/s, $v_{ab} = 7.7778\,\text{mV}$: el reactor de 10 mH toma $0.77778\,\text{A/s}$ y la rama de 35 mH, $0.22222\,\text{A/s}$, que suman 1 A/s.
En esa rama, el nodo $p$ queda en $0.22222 \cdot 10 = 2.2222\,\text{mV}$ y el reactor de 25 mH tiene $25 \cdot 0.22222 = 5.5556\,\text{mV}$; $2.2222 + 5.5556 = 7.7778\,\text{mV}$.
