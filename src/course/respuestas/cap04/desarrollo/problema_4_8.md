*Planteo.*
Del nodo superior $V_o$ salen tres ramas hacia la línea inferior: a la izquierda, los resistores de 4 Ω y 5 Ω en serie (9 Ω); al centro, el resistor de 3 Ω y la fuente de 9 V con el $+$ arriba; a la derecha, el resistor de 1 Ω y la fuente de 3 V con el $+$ arriba.
Por superposición, $V_o$ es la suma de los aportes de cada fuente con la otra en cortocircuito.

*Ecuaciones.*
Con una sola fuente encendida, su rama y el paralelo de las otras dos forman un divisor de tensión:

$$
V_o' = 9 \cdot \frac{9 \parallel 1}{3 + 9 \parallel 1},
\qquad
V_o'' = 3 \cdot \frac{9 \parallel 3}{1 + 9 \parallel 3}
$$

*Solución.*
Fuente de 9 V sola: $9 \parallel 1 = 0.9\,\Omega$ y $V_o' = 9 \cdot 0.9/3.9 = 2.0769\,\text{V}$.
Fuente de 3 V sola: $9 \parallel 3 = 2.25\,\Omega$ y $V_o'' = 3 \cdot 2.25/3.25 = 2.0769\,\text{V}$.
Los dos aportes valen $27/13$ y la suma es

$$
V_o = V_o' + V_o'' = \frac{54}{13} = 4.1538\,\text{V}
$$

*Verificación.*
Por análisis nodal con las dos fuentes encendidas, la LCK en $V_o$ es

$$
\frac{V_o}{9} + \frac{V_o - 9}{3} + \frac{V_o - 3}{1} = 0
\quad\Rightarrow\quad
\frac{13}{9} V_o = 6,
\quad V_o = \frac{54}{13} = 4.1538\,\text{V}
$$
